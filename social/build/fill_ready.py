"""Schedule already-built posts from ready plan files as Buffer room allows.
Usage: python3 fill_ready.py [plan files...]   (default: every ready/plan-*.json)
Each plan post (dueAt, img|imgs, text) is scheduled on every channel where that dueAt is still in the future and
not already scheduled, oldest first, never going over the 10-posts-per-channel Buffer limit. Safe to re-run."""
import json, sys, glob, datetime as dt
from schedule import gql, CH, MUT, meta
from check_queue import posts, LIMIT
files = sys.argv[1:] or sorted(glob.glob('ready/plan-*.json'))
plan = sorted((p for f in files for p in json.load(open(f))), key=lambda p: p['dueAt'])
sched = posts('scheduled')
have = {(p['dueAt'][:16], p['channelId']) for p in sched}
count = {c: sum(1 for p in sched if p['channelId'] == c) for c in CH.values()}
now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M')
done = 0
for p in plan:
    if p['dueAt'][:16] <= now: continue
    imgs = p.get('imgs') or [p['img']]
    for net, c in CH.items():
        if (p['dueAt'][:16], c) in have or count[c] >= LIMIT: continue
        i = {'channelId': c, 'text': p['text'], 'dueAt': p['dueAt'], 'mode': 'customScheduled', 'schedulingType': 'automatic',
             'needsApproval': False, 'assets': [{'image': {'url': u, 'thumbnailUrl': u}} for u in imgs], 'metadata': meta(net, len(imgs))}
        r = gql(MUT, {'i': i})
        ok = r.get('data', {}).get('createPost', {}).get('__typename') == 'PostActionSuccess'
        print(p['dueAt'], net, 'ok' if ok else json.dumps(r)[:300])
        if ok: count[c] += 1; have.add((p['dueAt'][:16], c)); done += 1
left = [p['dueAt'] for p in plan if p['dueAt'][:16] > now and any((p['dueAt'][:16], c) not in have for c in CH.values())]
print(json.dumps({'scheduled_now': done, 'still_waiting_for_room': left}))
