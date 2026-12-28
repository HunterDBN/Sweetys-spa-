"""The clip records in clips/<Drive file id>.json. A clip with a record is taken: it is never picked up again."""
import datetime as dt
import json

from render import CFG, ROOT

CLIPS = ROOT / "clips"
RECENT = dt.timedelta(days=2)


def parse_time(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def load(path):
    item = json.loads(path.read_text())
    missing = [k for k in ("clip_id", "clip_name", "due_at") if not item.get(k)]
    if missing:
        raise SystemExit(f"{path.name}: missing {', '.join(missing)}")
    if path.stem != item["clip_id"]:
        raise SystemExit(f"{path.name}: the file name must be the clip_id")
    return item


def video_name(item):
    """A new cut gets a new name, because GitHub keeps serving an old file under the same name for a while."""
    end = item.get("clip_end")
    return item["clip_id"] + (f"-{round(end * 10)}" if end else "") + ".mp4"


def caption_problem(item):
    """Why a clip can't be posted yet, or None. The caption is written after watching the finished video."""
    caption, supplier = item.get("caption") or "", item.get("supplier") or ""
    if not caption or not supplier:
        return "no caption or supplier yet"
    if CFG["website"] not in caption.lower() or supplier.lower() not in caption.lower():
        return f"the caption must name the supplier and {CFG['website']}"
    if len(caption) > 2200:
        return "the caption is over 2,200 characters"
    return None


def recent():
    """Records due in the last two days or later. Older ones are finished."""
    oldest = dt.datetime.now(dt.timezone.utc) - RECENT
    items = [load(p) for p in CLIPS.glob("*.json")]
    return sorted((i for i in items if parse_time(i["due_at"]) > oldest), key=lambda i: i["due_at"])
