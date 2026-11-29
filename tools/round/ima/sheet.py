import json,re,sys
from PIL import Image, ImageDraw
import numpy as np
P=json.load(open('pool.json')); rows=[]
for x in P:
    k=x['artwork_id']
    try: im=Image.open(f'th/{k}.jpg').convert('RGB')
    except Exception: continue
    a=np.asarray(im.resize((48,48)).convert('HSV'),dtype=float)/255
    sat=float((a[...,1]*a[...,2]).mean()); val=float(a[...,2].mean())
    b=np.asarray(im.resize((48,48)),dtype=int); e=np.concatenate([b[0],b[-1],b[:,0],b[:,-1]]); pale=float((e.min(axis=1)>205).mean())
    y=x['date_created_latest'] or 0
    cr=', '.join(c['party']['full_name'] for c in x['creators']) or (x['cultures'] and str(x['cultures'][0])) or ''
    rows.append((k,sat,val,pale,y,x['title'],cr))
json.dump(rows,open('meas.json','w'))
rows=[r for r in rows if r[1]>0.10 and r[3]<0.5 and r[2]>0.15 and r[4]<=1930]
rows.sort(key=lambda r:-r[1]); json.dump(rows,open('rank.json','w')); print(len(rows))
for s in range(0,len(rows),70):
    sh=Image.new('RGB',(10*180,7*172),(70,0,70)); d=ImageDraw.Draw(sh)
    for j,r in enumerate(rows[s:s+70]):
        im=Image.open(f'th/{r[0]}.jpg').convert('RGB'); im.thumbnail((176,150)); x=(j%10)*180+2; y=(j//10)*172+2; sh.paste(im,(x+(176-im.width)//2,y))
        d.text((x+2,y+152),f'{r[0]} {re.sub(r"[^ -~]","",r[6])[:16]}',fill=(255,255,255))
    sh.save(f's_{s:04d}.jpg',quality=78)
