"""Check the Buffer queue: every Pacific day must have 5 posts on each channel.
Usage: python3 check_queue.py [days_ahead=1]  (today + tomorrow must be complete)
Prints, per day and slot, which channels are missing a post (only future slots), recent errored posts,
free room per channel, and whether a full new day (5 slots) fits. Exit code 1 if any future slot is missing."""
import json, sys, datetime as dt
from zoneinfo import ZoneInfo
from schedule import gql, CH
ORG = '6af6bc361d62d3f5b4d4b97e'
PT = ZoneInfo('America/Vancouver')
# Mix from 2026-12-10 (Hunter 2026-12-07): 4 explainer carousels + 1 single. Dec 9 and earlier used carousel/regular/info/regular/carousel.
SLOTS = [(8, 0, 'carousel'), (10, 30, 'carousel'), (13, 0, 'carousel (how-to focus)'), (16, 0, 'single'), (19, 0, 'carousel')]
OLD_KINDS = ['carousel (2 products)', 'regular', 'info', 'regular', 'carousel (2 products)']  # days before NEW_MIX_FROM
NEW_MIX_FROM = dt.date(2026, 12, 10)
LIMIT = 10
def posts(status):
    q = 'query { posts(input:{organizationId:"%s", filter:{status:[%s]}}, first:100){ edges { node { id dueAt channelId text } } } }' % (ORG, status)
    return [e['node'] for e in gql(q)['data']['posts']['edges']]
def slot_utc(day, h, m):
    return dt.datetime(day.year, day.month, day.day, h, m, tzinfo=PT).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M')
if __name__ == '__main__':
    ahead = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    sched = posts('scheduled')
    have = {(p['dueAt'][:16], p['channelId']) for p in sched}
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M')
    today = dt.datetime.now(PT).date()
    missing = []
    for d in range(ahead + 1):
        day = today + dt.timedelta(days=d)
        for k, (h, m, kind) in enumerate(SLOTS):
            if day < NEW_MIX_FROM: kind = OLD_KINDS[k]
            u = slot_utc(day, h, m)
            if u <= now: continue
            gone = [n for n, c in CH.items() if (u, c) not in have]
            if gone: missing.append({'day': str(day), 'slot': f'{h}:{m:02d}', 'kind': kind, 'dueAt': u + ':00Z', 'channels': gone})
    count = {n: sum(1 for p in sched if p['channelId'] == c) for n, c in CH.items()}
    last = max((p['dueAt'] for p in sched), default=None)
    errs = [p for p in posts('error') if p['dueAt'] and p['dueAt'] > (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).isoformat()]
    out = {'now_utc': now, 'scheduled_per_channel': count, 'free_per_channel': {n: LIMIT - v for n, v in count.items()},
           'last_scheduled': last, 'full_day_fits': min(LIMIT - v for v in count.values()) >= 5,
           'missing_future_slots': missing, 'errored_last_2_days': [(p['dueAt'], p['channelId'], (p['text'] or '')[:60]) for p in errs]}
    print(json.dumps(out, indent=1))
    sys.exit(1 if missing else 0)
