"""Schedule posts to Buffer (Instagram, Facebook, TikTok).
Usage: python3 schedule.py plan.json   plan: [{dueAt (UTC ISO), img (public URL) or imgs (list of 5 URLs, carousel), text}]
Auth is injected by the environment's proxy for api.buffer.com."""
import json, sys, urllib.request
CH = {'instagram': '6af6bcdd62b70b94b016f971', 'facebook': '6af6bd2362b70b94b016fb65', 'tiktok': '6af6bdaf62b70b94b016ff3a'}
MUT = """mutation($i: CreatePostInput!) { createPost(input: $i) { __typename ... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }"""
def gql(q, v=None):
    r = urllib.request.Request('https://api.buffer.com', json.dumps({'query': q, 'variables': v or {}}).encode(),
                               {'Content-Type': 'application/json', 'Authorization': 'Bearer injected'})
    return json.load(urllib.request.urlopen(r))
def meta(net, n=1):
    if net == 'instagram': return {'instagram': {'type': 'post', 'shouldShareToFeed': True}}
    if net == 'facebook': return {'facebook': {'type': 'post'}}
    return {'tiktok': {}}
if __name__ == '__main__':
    plan = json.load(open(sys.argv[1]))
    only = sys.argv[2].split(',') if len(sys.argv) > 2 else list(CH)
    for p in plan:
        imgs = p.get('imgs') or [p['img']]
        for net in only:
            i = {'channelId': CH[net], 'text': p['text'], 'dueAt': p['dueAt'], 'mode': 'customScheduled',
                 'schedulingType': 'automatic', 'needsApproval': False,
                 'assets': [{'image': {'url': u, 'thumbnailUrl': u}} for u in imgs], 'metadata': meta(net, len(imgs))}
            print(p['dueAt'], net, json.dumps(gql(MUT, {'i': i}))[:300])
