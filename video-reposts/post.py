"""Schedule the finished videos on Instagram, Facebook and TikTok through Buffer.

Usage: python3 post.py [--draft]
Buffer auth is added by the project environment for api.buffer.com, as in the daily posts. Safe to run again:
a channel that already has a clip's post is skipped. Exit code 1 if any clip is not scheduled everywhere.
"""
import datetime as dt
import json
import sys
import urllib.error
import urllib.request

from records import caption_problem, parse_time, recent
from render import CFG

ORG, CHANNELS = CFG["buffer_organization"], CFG["channels"]
CREATE = """mutation($i: CreatePostInput!) { createPost(input: $i) { __typename
  ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }"""
POSTS = """query($o: OrganizationId!) { posts(first: 100, input: {organizationId: $o,
  filter: {status: [scheduled, sending, sent]}, sort: [{field: dueAt, direction: desc}]}) {
  edges { node { id dueAt channelId text } } } }"""


def gql(query, variables):
    req = urllib.request.Request(
        "https://api.buffer.com", json.dumps({"query": query, "variables": variables}).encode(),
        {"Content-Type": "application/json", "Authorization": "Bearer injected"})
    with urllib.request.urlopen(req, timeout=120) as res:
        data = json.load(res)
    if data.get("errors"):
        raise SystemExit(f"Buffer refused the request: {data['errors'][0]['message']}")
    return data["data"]


def is_live(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as res:
            return res.status == 200
    except urllib.error.HTTPError:
        return False


def metadata(service):
    if service == "instagram":
        return {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    if service == "facebook":
        return {"facebook": {"type": "reel"}}
    return {"tiktok": {}}


def main(draft):
    existing = {(e["node"]["channelId"], e["node"]["text"]) for e in gql(POSTS, {"o": ORG})["posts"]["edges"]}
    problems = []
    for item in recent():
        if item.get("do_not_post"):
            continue
        problem = caption_problem(item)
        if problem:
            problems.append(f"{item['clip_name']}: {problem}")
            continue
        waiting = [s for s, c in CHANNELS.items() if (c, item["caption"]) not in existing]
        if not waiting:
            print(f"{item['clip_name']}: already scheduled everywhere")
            continue
        url = CFG["video_url"].format(clip_id=item["clip_id"])
        if not is_live(url):
            problems.append(f"{item['clip_name']}: the finished video is not online yet")
            continue
        due = max(parse_time(item["due_at"]), dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10))
        for service in waiting:
            result = gql(CREATE, {"i": {
                "channelId": CHANNELS[service], "text": item["caption"], "dueAt": due.strftime("%Y-%m-%dT%H:%M:00Z"),
                "mode": "customScheduled", "schedulingType": "automatic", "needsApproval": False, "saveToDraft": draft,
                "assets": [{"video": {"url": url}}], "metadata": metadata(service)}})["createPost"]
            if result["__typename"] == "PostActionSuccess":
                print(f"{item['clip_name']}: {service} {result['post']['dueAt']} {result['post']['id']}")
            else:
                problems.append(f"{item['clip_name']}: {service}: {result.get('message', result['__typename'])}")
    if problems:
        raise SystemExit("\n".join(problems))


if __name__ == "__main__":
    main("--draft" in sys.argv)
