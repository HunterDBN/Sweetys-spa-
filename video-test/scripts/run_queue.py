"""Work through queue/*.json: download the clip, render it, upload the file to Buffer and schedule it.

Usage: python3 scripts/run_queue.py check     render only, nothing is sent to Buffer (pull requests)
       python3 scripts/run_queue.py publish   render, upload and schedule (main branch)

A queue file: {"clip_id": Drive file id, "clip_name": ..., "supplier": ..., "caption": ..., "due_at": UTC ISO time}
A finished clip gets done/<clip_id>.json and is never posted again.
"""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.request

from render import CFG, ROOT, render

QUEUE, DONE, WORK = ROOT / "queue", ROOT / "done", ROOT / "work"
ORG, CHANNELS = CFG["buffer_organization"], CFG["channels"]
CREATE = """mutation($i: CreatePostInput!) { createPost(input: $i) { __typename
  ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }"""
ASSET = """query($o: OrganizationId!, $ids: [AssetId!]!) { assets(first: 1, input: {organizationId: $o, ids: $ids}) {
  edges { node { id status } } } }"""
POSTS = """query($o: OrganizationId!, $after: String) { posts(first: 100, after: $after,
  input: {organizationId: $o, filter: {status: [scheduled, sending, sent]}, sort: [{field: dueAt, direction: desc}]}) {
  edges { node { id dueAt channelId text } } } }"""


def gql(query, variables):
    req = urllib.request.Request(
        "https://api.buffer.com", json.dumps({"query": query, "variables": variables}).encode(),
        {"Content-Type": "application/json", "Authorization": f"Bearer {os.environ['BUFFER_API_KEY']}"})
    with urllib.request.urlopen(req, timeout=60) as res:
        data = json.load(res)
    if data.get("errors"):
        raise SystemExit(f"Buffer refused the request: {data['errors'][0]['message']}")
    return data["data"]


def load(path):
    item = json.loads(path.read_text())
    missing = [k for k in ("clip_id", "clip_name", "supplier", "caption", "due_at") if not item.get(k)]
    if missing:
        raise SystemExit(f"{path.name}: missing {', '.join(missing)}")
    caption = item["caption"].lower()
    if CFG["website"] not in caption or item["supplier"].lower() not in caption:
        raise SystemExit(f"{path.name}: the caption must name the supplier and {CFG['website']}")
    if len(item["caption"]) > 2200:
        raise SystemExit(f"{path.name}: the caption is over 2,200 characters")
    parse_time(item["due_at"])
    return item


def parse_time(text):
    return dt.datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def download(file_id, target):
    """The Drive folder is shared as 'anyone with the link can view', so no Google key is needed."""
    url = f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t"
    subprocess.run(["curl", "-fsSL", "--retry", "3", "-o", str(target), url], check=True)
    if target.read_bytes()[:200].lstrip().lower().startswith((b"<!doctype", b"<html")):
        raise SystemExit(f"Drive did not give the file {file_id}. Is the folder still shared with 'anyone with the link'?")


def upload(path):
    out = subprocess.run(
        ["npx", "--yes", "@bufferapp/cli@3.1.0", "assets", "upload", str(path), "--organization-id", ORG,
         "--output", "json"], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(f"Buffer upload failed: {(out.stderr or out.stdout).strip()[-600:]}")
    asset = json.loads(out.stdout)[0]["id"]
    for _ in range(40):
        edges = gql(ASSET, {"o": ORG, "ids": [asset]})["assets"]["edges"]
        status = edges[0]["node"]["status"] if edges else "missing"
        if status == "ready":
            return asset
        if status == "failed":
            raise SystemExit("Buffer could not process the uploaded video")
        time.sleep(15)
    raise SystemExit("Buffer was still processing the video after 10 minutes")


def metadata(service):
    if service == "instagram":
        return {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    if service == "facebook":
        return {"facebook": {"type": "reel"}}
    return {"tiktok": {}}


def schedule(item, asset, existing):
    due = max(parse_time(item["due_at"]), dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10))
    posted, failed = {}, []
    for service, channel in CHANNELS.items():
        same = next((p for p in existing if p["channelId"] == channel and p["text"] == item["caption"]), None)
        if same:
            posted[service] = {"id": same["id"], "dueAt": same["dueAt"]}
            continue
        result = gql(CREATE, {"i": {
            "channelId": channel, "text": item["caption"], "dueAt": due.strftime("%Y-%m-%dT%H:%M:00Z"),
            "mode": "customScheduled", "schedulingType": "automatic", "needsApproval": False,
            "assets": [{"video": {"id": asset}}], "metadata": metadata(service)}})["createPost"]
        if result["__typename"] == "PostActionSuccess":
            posted[service] = result["post"]
        else:
            failed.append(f"{service}: {result.get('message', result['__typename'])}")
    return posted, failed


def main(mode):
    WORK.mkdir(exist_ok=True)
    todo = []
    for path in sorted(QUEUE.glob("*.json")):
        item = load(path)
        if (DONE / f"{item['clip_id']}.json").exists():
            print(f"{item['clip_name']}: already posted, skipping")
            if mode == "publish":
                path.unlink()
            continue
        todo.append((path, item))
    if not todo:
        print("Nothing in the queue")
        return
    outro = WORK / "outro.mp4"
    download(CFG["outro_file_id"], outro)
    problems = []
    for path, item in todo:
        raw, final = WORK / f"{item['clip_id']}.src", WORK / f"{path.stem}.mp4"
        download(item["clip_id"], raw)
        render(raw, outro, final)
        if mode != "publish":
            continue
        existing = [e["node"] for e in gql(POSTS, {"o": ORG, "after": None})["posts"]["edges"]]
        posted, failed = schedule(item, upload(final), existing)
        print(f"{item['clip_name']}: scheduled on {', '.join(posted) or 'nothing'}")
        if failed:
            # The queue file stays. Running the workflow again only fills in the channels that are missing.
            problems.append(f"{item['clip_name']}: " + "; ".join(failed))
            continue
        (DONE / f"{item['clip_id']}.json").write_text(json.dumps({**item, "posts": posted}, indent=2) + "\n")
        path.unlink()
    if problems:
        raise SystemExit("\n".join(problems))


if __name__ == "__main__":
    main(sys.argv[1])
