import json,re,os,urllib.request,concurrent.futures as cf,collections,numpy as np
from PIL import Image,ImageDraw
a=json.load(open('all.json'));P=[];import re as _r;SITE=set(_r.findall(r'staedelmuseum\.de/images/[0-9a-f]+/[0-9a-f]+/([0-9a-z]+)/',open('/home/claude/artchive/data/works.js').read()))
for o in a:
    ys=[int(y) for y in re.findall(r'1[2-9]\d\d',o['date'])]
    if not ys or max(ys)>1930 or max(ys)-min(ys)>40: continue
    if re.search(r'copy|after|imitator|follower',o['actor'],re.I): continue
    th=[u for u in o['imgs'] if 'thumb-xl' in u]
    if not th: continue
    if o['oid'] in SITE: continue
    o['th']=th[0]; o['m']=o['actor'].split(';')[0]; P.append(o)
os.makedirs('th',exist_ok=True)
def gg(o):
    f=f"th/{o['oid']}.jpg"
    if os.path.exists(f): return 1
    try: open(f,'wb').write(urllib.request.urlopen(o['th'].replace('thumb-xl','thumb-lg'),timeout=60).read()); return 1
    except Exception: return 0
with cf.ThreadPoolExecutor(6) as ex: ok=sum(ex.map(gg,P))
sc=[]
for o in P:
    try:
        im=Image.open(f"th/{o['oid']}.jpg").convert('RGB'); im.thumbnail((96,96)); A=np.asarray(im).astype(float)
        r,g,b=A[...,0],A[...,1],A[...,2]; rg=r-g; yb=0.5*(r+g)-b
        s=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)+0.5*A.mean(axis=2).std()-(30 if A.mean()<45 else 0)+0
    except Exception: continue
    sc.append((s,o['oid']))
sc.sort(reverse=True); order=[i for s,i in sc]
json.dump({'pool':P,'order':order},open('order.json','w'),ensure_ascii=False)
C,R,T=12,8,150
for n in range(0,len(order),C*R):
    sh=Image.new('RGB',(C*T,R*(T+14)),(30,30,30)); d=ImageDraw.Draw(sh)
    for j,i in enumerate(order[n:n+C*R]):
        im=Image.open(f'th/{i}.jpg').convert('RGB'); im.thumbnail((T-4,T-4))
        x0=(j%C)*T; y0=(j//C)*(T+14); sh.paste(im,(x0+2,y0+2)); d.text((x0+2,y0+T),str(n+j),fill=(255,255,0))
    sh.save(f'sh_{n//(C*R):02d}.jpg',quality=80)
print(len(P),ok,len(order))
