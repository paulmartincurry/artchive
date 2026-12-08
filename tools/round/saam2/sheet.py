import json,numpy as np,os
from PIL import Image,ImageDraw
P=json.load(open('pool2.json')); sc=[]
for i,p in enumerate(P):
    f=f"th/{p['k']}.jpg"
    try:
        im=Image.open(f).convert('RGB'); im.thumbnail((96,96)); A=np.asarray(im).astype(float)
    except Exception: continue
    r,g,b=A[...,0],A[...,1],A[...,2]; rg=r-g; yb=0.5*(r+g)-b
    s=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)+0.5*A.mean(axis=2).std()-(30 if A.mean()<45 else 0)
    sc.append((s,i))
sc.sort(reverse=True); order=[i for s,i in sc]; json.dump(order,open('order.json','w'))
C,R,T=12,8,150
for n in range(0,len(order),C*R):
    W=Image.new('RGB',(C*T,R*(T+14)),(25,25,25)); d=ImageDraw.Draw(W)
    for j,i in enumerate(order[n:n+C*R]):
        im=Image.open(f"th/{P[i]['k']}.jpg").convert('RGB'); im.thumbnail((T-6,T-6)); x,y=(j%C)*T,(j//C)*(T+14)
        W.paste(im,(x+3,y+3)); d.text((x+3,y+T),str(n+j),fill=(255,255,0))
    W.save(f'sh_{n//(C*R):02d}.jpg',quality=82)
print(len(order))
