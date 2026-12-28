# Usage: python3 plan_day.py YYYY-MM-DD <image prefix> <order e.g. e1,e2,s1,e3,s2,e4,e5,s3> <captions module with dict C> <out plan.json>
# Slots are the 8 holiday slots Dec 13-28 2026, the normal 5 slots on other days, in Vancouver time. Checks every image URL returns 200.
import json,sys,datetime as dt,importlib,urllib.request
from zoneinfo import ZoneInfo
PT=ZoneInfo('America/Vancouver')
SLOTS=[(7,30),(9,30),(11,30),(13,30),(15,30),(17,30),(19,30),(21,30)]
day=dt.date.fromisoformat(sys.argv[1])
if not dt.date(2026,12,13)<=day<=dt.date(2026,12,28): SLOTS=[(8,0),(10,30),(13,0),(16,0),(19,0)]  # normal 5-a-day mix
pre=sys.argv[2]; order=sys.argv[3].split(','); C=importlib.import_module(sys.argv[4]).C
import os
B='https://raw.githubusercontent.com/HunterDBN/Sweetys-spa-/'+os.environ.get('BRANCH','claude/project-thread-v4mr68')+'/social/images/'
plan=[]
for (h,m),k in zip(SLOTS,order):
    due=dt.datetime(day.year,day.month,day.day,h,m,tzinfo=PT).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
    p={'dueAt':due,'text':C[k]}
    if k.startswith('s'): p['img']=B+f'{pre}-{k}.png'
    else: p['imgs']=[B+f'{pre}-{k}-{i}.png' for i in range(1,6)]
    for u in p.get('imgs',[p.get('img')]):
        if urllib.request.urlopen(urllib.request.Request(u,method='HEAD')).status!=200: print('BAD',u)
    plan.append(p)
json.dump(plan,open(sys.argv[5],'w'),indent=1,ensure_ascii=False)
for p in plan: print(p['dueAt'], (p.get('img') or p['imgs'][0]).split('/')[-1])
