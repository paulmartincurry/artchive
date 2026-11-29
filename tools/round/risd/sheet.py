import json,re,sys,os
from PIL import Image, ImageDraw
import numpy as np
P=json.load(open('pool.json')); K=json.load(open('k2.json'))
rows=[]
for k in K:
    f=f'th/{k}.jpg'
    if not os.path.exists(f) or os.path.getsize(f)<1500: continue
    try: im=Image.open(f).convert('RGB')
    except Exception: continue
    a=np.asarray(im.resize((48,48)).convert('HSV'),dtype=float)/255
    sat=float((a[...,1]*a[...,2]).mean()); val=float(a[...,2].mean())
    x=P[k]; cr=x.get('primaryMaker') or (x.get('culture') or '')
    rows.append((k,sat,val,x['title'],cr,(x.get('culture') or ''),'/'.join(x['type'] or [])))
rows.sort(key=lambda r:-r[1])
json.dump(rows,open('rank.json','w')); print(len(rows))
start=int(sys.argv[1]) if len(sys.argv)>1 else 0
for s in range(start,len(rows),70):
    sh=Image.new('RGB',(10*180,7*172),(70,0,70)); d=ImageDraw.Draw(sh)
    for j,r in enumerate(rows[s:s+70]):
        im=Image.open(f'th/{r[0]}.jpg').convert('RGB'); im.thumbnail((176,150)); x=(j%10)*180+2; y=(j//10)*172+2; sh.paste(im,(x+(176-im.width)//2,y))
        d.text((x+2,y+152),f'{r[0]} {re.sub(r"[^ -~]","",r[4])[:17]}',fill=(255,255,255))
    sh.save(f's_{s:04d}.jpg',quality=78)
