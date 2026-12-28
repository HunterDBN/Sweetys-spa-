"""Add the outro to a supplier clip and make a 1080x1920 MP4 under the size limit.

Usage: python3 render.py CLIP OUTRO OUT.mp4

Clips that are not 9:16 are fitted whole over a blurred copy of themselves, so nothing is cropped away.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CFG = json.loads((ROOT / "config.json").read_text())
W, H, FPS, AUDIO_KBPS = 1080, 1920, 30, 160
FONT = "/usr/share/fonts/truetype/lato/Lato-Bold.ttf"
FALLBACK_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type:format=duration", "-of", "json", str(path)],
        check=True, capture_output=True, text=True).stdout
    data = json.loads(out)
    kinds = {s["codec_type"] for s in data["streams"]}
    if "video" not in kinds:
        raise SystemExit(f"{path} has no video in it")
    return float(data["format"]["duration"]), "audio" in kinds


def fit(index, label):
    """Fit a video into the 9:16 frame. A 9:16 source covers the blurred background completely."""
    return (
        f"[{index}:v]fps={FPS},split[{label}a][{label}b];"
        f"[{label}a]scale={W // 4}:{H // 4}:force_original_aspect_ratio=increase,crop={W // 4}:{H // 4},"
        f"gblur=sigma=12,scale={W}:{H}[{label}bg];"
        f"[{label}b]scale={W}:{H}:force_original_aspect_ratio=decrease:force_divisible_by=2[{label}fg];"
        f"[{label}bg][{label}fg]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p"
    )


def sound(index, has_audio, seconds, label):
    source = f"[{index}:a]" if has_audio else "anullsrc=r=48000:cl=stereo,"
    return (f"{source}aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"apad,atrim=0:{seconds:.3f},asetpts=PTS-STARTPTS[{label}]")


def render(clip, outro, out, clip_end=None):
    """clip_end: second at which to stop the clip, for clips that already end in another brand's outro."""
    clip_s, clip_audio = probe(clip)
    clip_s = min(clip_s, clip_end or clip_s)
    outro_s, outro_audio = probe(outro)
    o = CFG["website_overlay"]
    start = max(0, outro_s - o["last_seconds"])
    font = FONT if pathlib.Path(FONT).exists() else FALLBACK_FONT
    website = (f"drawtext=fontfile={font}:text='{CFG['website']}':fontsize={o['size']}:fontcolor={o['color']}:"
               f"x=(w-text_w)/2:y=h*{o['y']}:alpha='clip((t-{start:.3f})/0.4,0,1)'")
    graph = ";".join([
        fit(0, "c") + "[v0]",
        fit(1, "o") + f",{website}[v1]",
        sound(0, clip_audio, clip_s, "a0"),
        sound(1, outro_audio, outro_s, "a1"),
        "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]",
    ])
    # Bitrate that keeps the whole file under the limit, with 8 Mbit/s as the ceiling for short clips.
    room = CFG["max_mb"] * 8 * 1024 * 0.95 / (clip_s + outro_s) - AUDIO_KBPS
    if room < 800:
        raise SystemExit(f"{clip} is {clip_s:.0f} s long, too long to stay under {CFG['max_mb']} MB with good quality")
    rate = int(min(8000, room))
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-t", f"{clip_s:.3f}", "-i", str(clip), "-i", str(outro), "-filter_complex", graph,
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-maxrate", f"{rate}k", "-bufsize", f"{rate}k", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-g", str(FPS * 2), "-c:a", "aac", "-b:a", f"{AUDIO_KBPS}k", "-movflags", "+faststart",
        "-map_metadata", "-1", str(out)], check=True)
    size = pathlib.Path(out).stat().st_size
    if size > CFG["max_mb"] * 1024 * 1024:
        raise SystemExit(f"{out} is {size / 1048576:.0f} MB, over the {CFG['max_mb']} MB limit")
    print(f"{out}: {clip_s + outro_s:.1f} s, {size / 1048576:.1f} MB")


if __name__ == "__main__":
    render(*sys.argv[1:4])
