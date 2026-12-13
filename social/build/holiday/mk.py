# Generate a holiday spec from a compact day definition.
import json,sys
import os
PH=os.environ.get('PH','/tmp/h/ph/')  # folder with the downloaded real store photos
def car(pre,bg,ph,kicker,headline,name,price,was,save,what,how,why):
    base=dict(layout='explain',bg=bg,theme='xmas',of=5,name=name,price=price)
    if was: base['was']=was
    if save: base['save']=save
    out=[dict(base,layout='slide',out=f'{pre}-1.png',idx=1,photo=PH+ph[0][0],pos=ph[0][1],kicker=kicker,headline=headline)]
    for i,(k,d) in enumerate([("What it does",what),("How to use",how),("Why it's worth it",why)]):
        s=dict(base,out=f'{pre}-{i+2}.png',idx=i+2,photo=PH+ph[i+1][0],pos=ph[i+1][1],kicker=d.pop('kicker',k)); s.pop('save',None); s.update(d); out.append(s)
    out.append(dict(layout='end',bg=bg,theme='xmas',out=f'{pre}-5.png',idx=5,of=5,headline='Happy Holidays · Your Everyday Escaped. Delivered.'))
    return out
def single(out,bg,photo,pos,kicker,headline,name,price,was=None,save=None):
    s=dict(layout='card',theme='xmas',out=out,bg=bg,photo=PH+photo,pos=pos,kicker=kicker,headline=headline,name=name,price=price)
    if was: s['was']=was
    if save: s['save']=save
    return [s]
