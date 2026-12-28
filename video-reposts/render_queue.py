"""GitHub Actions step: render every recent clip that has no finished video yet.

Usage: python3 render_queue.py VIDEO_DIR     VIDEO_DIR is a checkout of the video-files branch
"""
import pathlib
import subprocess
import sys
import tempfile

from records import recent, video_name
from render import CFG, render


def download(file_id, target):
    """The Drive folder is shared as 'anyone with the link can view', so no Google key is needed."""
    url = f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t"
    subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", str(target), url], check=True)
    with open(target, "rb") as f:
        head = f.read(200).lstrip().lower()
    if head.startswith((b"<!doctype", b"<html")):
        raise SystemExit(f"Drive did not give the file {file_id}. Is the folder still shared with 'anyone with the link'?")


def main(video_dir):
    video_dir = pathlib.Path(video_dir)
    items = recent()
    keep = {video_name(i) for i in items}
    for old in video_dir.glob("*.mp4"):
        if old.name not in keep:
            old.unlink()  # posted more than two days ago
    with tempfile.TemporaryDirectory() as tmp:
        outro = pathlib.Path(tmp) / "outro.mp4"
        for item in items:
            final = video_dir / video_name(item)
            if final.exists():
                continue
            if not outro.exists():
                download(CFG["outro_file_id"], outro)
            raw = pathlib.Path(tmp) / item["clip_id"]
            download(item["clip_id"], raw)
            render(raw, outro, final, item.get("clip_end"))


if __name__ == "__main__":
    main(sys.argv[1])
