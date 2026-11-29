import json,os,re,sys
from PIL import Image, ImageDraw
import numpy as np
def rank(name,pre,minsat):
    D=json.load(open(name+'.json')); rows=[]
    for k,v in D.items():
        p=f'th/{k}.jpg'
        try: im=Image.open(p).convert('RGB')
        except Exception: continue
        a=np.asarray(im.resize((48,48)).convert('HSV'),dtype=float)/255
        sat=float((a[...,1]*a[...,2]).mean()); val=float(a[...,2].mean())
        b=np.asarray(im.resize((48,48)),dtype=int); e=np.concatenate([b[0],b[-1],b[:,0],b[:,-1]]); pale=float((e.min(axis=1)>205).mean()); dark=float((e.max(axis=1)<28).mean())
        rows.append((k,sat,val,pale,dark,v['title'],v['info']))
    print(name,len(rows))
    rows=[r for r in rows if r[1]>minsat and r[3]<0.45 and r[2]>0.15]; rows.sort(key=lambda r:-r[1]); json.dump(rows,open(f'rank_{name}.json','w')); print(len(rows))
    for s in range(0,len(rows),70):
        sh=Image.new('RGB',(10*180,7*172),(70,0,70)); d=ImageDraw.Draw(sh)
        for j,r in enumerate(rows[s:s+70]):
            im=Image.open(f'th/{r[0]}.jpg').convert('RGB'); im.thumbnail((176,150)); x=(j%10)*180+2; y=(j//10)*172+2; sh.paste(im,(x+(176-im.width)//2,y))
            a=re.sub(r'^(Artist|Maker): ','',r[6])[:16]; d.text((x+2,y+152),f'{r[0]} {a}',fill=(255,255,255))
        sh.save(f'{pre}_{s:04d}.jpg',quality=78)
rank('paint','sp',0.13); rank('indotex','si',0.10); rank('asiantex','sa',0.10)
