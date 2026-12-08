import json,sys
from PIL import Image,ImageDraw
R=json.load(open('rank.json')); P={p['id']:p for p in json.load(open('pool.json'))}
# interleave types by rank score order: take top fraction of each type
order=[]
import itertools
L=sorted(R.items(),key=lambda kv:-len(kv[1]))
for i in range(max(len(v) for v in R.values())):
    for t,v in L:
        if i<len(v) and i< max(40,int(len(v)*0.45)): order.append(v[i])
json.dump(order,open('order.json','w')); print(len(order))
def sheet(a,b,fn):
    ids=order[a:b]; W,H=8,6; S=220
    im=Image.new('RGB',(W*S,H*S),(20,20,20)); d=ImageDraw.Draw(im)
    for k,i in enumerate(ids):
        t=Image.open(f'th/{i}.jpg'); t.thumbnail((S-6,S-20)); x,y=(k%W)*S,(k//W)*S
        im.paste(t,(x+3,y+18)); d.text((x+4,y+2),str(a+k),fill=(255,255,0))
    im.save(fn,quality=80)
for n in range(0,len(order),48): sheet(n,n+48,f's/s{n:04d}.jpg')
