import json,hashlib,os,re,colorsys
from PIL import Image, ImageDraw
import numpy as np
C=json.load(open('cand.json')); rows=[]
for f in C:
    h=hashlib.md5(f.encode()).hexdigest()[:12]; p=f'th/{h}.jpg'
    if not os.path.exists(p): continue
    try: im=Image.open(p).convert('RGB')
    except Exception: continue
    a=np.asarray(im.resize((48,48)).convert('HSV'),dtype=float)/255
    sat=float((a[...,1]*a[...,2]).mean()); val=float(a[...,2].mean())
    b=np.asarray(im.resize((48,48)),dtype=float); edge=np.concatenate([b[0],b[-1],b[:,0],b[:,-1]]); pale=float((edge.min(axis=1)>200).mean())
    rows.append((f,h,sat,val,pale,im.width/im.height))
rows=[r for r in rows if r[2]>0.10 and r[4]<0.5 and r[3]>0.16]
rows.sort(key=lambda r:-r[2]); json.dump(rows,open('rank.json','w')); print(len(rows))
for s in range(0,len(rows),70):
    sh=Image.new('RGB',(10*180,7*172),(70,0,70)); d=ImageDraw.Draw(sh)
    for j,r in enumerate(rows[s:s+70]):
        im=Image.open(f'th/{r[1]}.jpg').convert('RGB'); im.thumbnail((176,150))
        x=(j%10)*180+2; y=(j//10)*172+2; sh.paste(im,(x+(176-im.width)//2,y))
        m=re.search(r'\(([^()]+)\) - Nationalmuseum',r[0].replace('_',' ')); d.text((x+2,y+152),f'{s+j} '+(m.group(1)[:22] if m else ''),fill=(255,255,255))
    sh.save(f's_{s:04d}.jpg',quality=78)
