import json,re
from PIL import Image,ImageDraw
import numpy as np
D=json.load(open('cand2.json')); rows=[]
for k,v in D.items():
    try: im=Image.open(f'th/{k}.jpg').convert('RGB')
    except Exception: continue
    a=np.asarray(im.resize((48,48)).convert('HSV'),dtype=float)/255
    sat=float((a[...,1]*a[...,2]).mean()); val=float(a[...,2].mean())
    rows.append((k,sat,val,v['title'],v['info']))
rows=[r for r in rows if r[2]>0.15]; rows.sort(key=lambda r:-r[1]); json.dump(rows,open('rank2.json','w')); print(len(rows))
for s in range(0,len(rows),70):
    sh=Image.new('RGB',(1800,1204),(60,0,60)); d=ImageDraw.Draw(sh)
    for j,r in enumerate(rows[s:s+70]):
        im=Image.open(f'th/{r[0]}.jpg').convert('RGB'); im.thumbnail((176,150)); x=(j%10)*180+2; y=(j//10)*172+2; sh.paste(im,(x+(176-im.width)//2,y))
        d.text((x+2,y+152),f'{r[0]} {r[3][:20]}',fill=(255,255,255))
    sh.save(f'p_{s:04d}.jpg',quality=75)
