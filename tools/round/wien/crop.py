import json,numpy as np
from PIL import Image,ImageDraw
ids=json.load(open('picks.json'))
def edge(prof,frac):
    n=len(prof); m=max(6,int(n*frac)); best=0;pos=0
    for i in range(3,m-3):
        j=np.linalg.norm(prof[max(0,i-4):i].mean(0)-prof[i:i+4].mean(0))
        if j>best: best=j;pos=i
    return pos,best
def once(a,frac):
    H,W,_=a.shape
    L=a[int(H*.3):int(H*.7)].mean(0); T=a[:,int(W*.3):int(W*.7)].mean(1)
    l,lb=edge(L,frac); r,rb=edge(L[::-1],frac); t,tb=edge(T,frac); b,bb=edge(T[::-1],frac)
    th=30
    return [l+4 if lb>th else 0, t+4 if tb>th else 0, W-(r+4 if rb>th else 0), H-(b+4 if bb>th else 0)]
out={}
for i in ids:
    im=Image.open(f'big/{i}.jpg').convert('RGB'); im.thumbnail((900,900)); a=np.asarray(im).astype(float); H0,W0,_=a.shape
    x0,y0,x1,y1=0,0,W0,H0
    for p in range(3):
        sub=a[y0:y1,x0:x1]; b=once(sub,0.18)
        if b==[0,0,sub.shape[1],sub.shape[0]]: break
        x0,y0,x1,y1=x0+b[0],y0+b[1],x0+b[2],y0+b[3]
    if (x0,y0,x1,y1)!=(0,0,W0,H0): out[i]=[round(x0/W0,4),round(y0/H0,4),round(x1/W0,4),round(y1/H0,4)]
json.dump(out,open('crops.json','w'),indent=0); print(len(out))
keys=list(out); T_=200
for s in range(0,len(keys),16):
    sh=Image.new('RGB',(4*2*T_,4*(T_+14)),(60,60,60)); d=ImageDraw.Draw(sh)
    for k,n in enumerate(keys[s:s+16]):
        im=Image.open(f'big/{n}.jpg').convert('RGB'); im.thumbnail((900,900)); W,H=im.size; b=out[n]
        c=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
        X=(k%4)*2*T_; Y=(k//4)*(T_+14)
        o=im.copy(); o.thumbnail((T_-4,T_-4)); sh.paste(o,(X+2,Y+2)); c.thumbnail((T_-4,T_-4)); sh.paste(c,(X+T_+2,Y+2)); d.text((X+2,Y+T_),n,fill=(255,255,0))
    sh.save(f'cs_{s//16:02d}.jpg',quality=85)
