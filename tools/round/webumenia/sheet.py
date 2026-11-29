import json,os,sys,numpy as np
from PIL import Image,ImageDraw
p=[x for x in json.load(open('pool.json')) if os.path.exists('th/'+x['id'].replace(':','_')+'.jpg')]
sc=[]
for x in p:
    try:
        im=Image.open('th/'+x['id'].replace(':','_')+'.jpg').convert('RGB'); im.thumbnail((96,96)); a=np.asarray(im).astype(float)
        r,g,b=a[...,0],a[...,1],a[...,2]; rg=r-g; yb=0.5*(r+g)-b
        col=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)
        con=a.mean(axis=2).std(); lum=a.mean()
        s=col+0.5*con-(30 if lum<45 else 0)
    except Exception as e: s=-99
    sc.append((s,x['id']))
sc.sort(reverse=True); order=[i for _,i in sc]
json.dump(order,open('order.json','w'))
C,R,T=10,8,150
for n in range(0,len(order),C*R):
    sh=Image.new('RGB',(C*T,R*(T+14)),(30,30,30)); d=ImageDraw.Draw(sh)
    for k,i in enumerate(order[n:n+C*R]):
        im=Image.open('th/'+i.replace(':','_')+'.jpg').convert('RGB'); im.thumbnail((T-4,T-4))
        x0=(k%C)*T; y0=(k//C)*(T+14); sh.paste(im,(x0+2,y0+2)); d.text((x0+2,y0+T),str(n+k),fill=(255,255,0))
    sh.save(f'sh_{n//80:02d}.jpg',quality=82)
print(len(order))
