import json,os,numpy as np,collections
from PIL import Image,ImageDraw
P={x['id']:x for x in json.load(open('pool.json'))}
keep=json.load(open('keep0.json'))
sc=[];per=collections.Counter()
for i in keep:
    f=f'th/{i}.jpg'
    if not os.path.exists(f) or os.path.getsize(f)<2000: continue
    try:
        im=Image.open(f).convert('RGB'); im.thumbnail((96,96)); a=np.asarray(im).astype(float)
        r,g,b=a[...,0],a[...,1],a[...,2]; rg=r-g; yb=0.5*(r+g)-b
        col=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)
        s=col+0.5*a.mean(axis=2).std()-(30 if a.mean()<45 else 0)
    except Exception: continue
    sc.append((s,i))
sc.sort(reverse=True)
order=[]
for s,i in sc:   # cap any one maker at 25 on the sheets
    a=P[i]['authors'][0]['name']
    if per[a]>=20: continue
    per[a]+=1; order.append(i)
json.dump(order,open('order.json','w'))
C,R,T=10,8,150
for n in range(0,len(order),C*R):
    sh=Image.new('RGB',(C*T,R*(T+14)),(30,30,30)); d=ImageDraw.Draw(sh)
    for k,i in enumerate(order[n:n+C*R]):
        im=Image.open(f'th/{i}.jpg').convert('RGB'); im.thumbnail((T-4,T-4))
        x0=(k%C)*T; y0=(k//C)*(T+14); sh.paste(im,(x0+2,y0+2)); d.text((x0+2,y0+T),str(n+k),fill=(255,255,0))
    sh.save(f'sh_{n//80:02d}.jpg',quality=82)
print(len(order),len(sc))
