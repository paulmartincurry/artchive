import json,numpy as np
from PIL import Image,ImageDraw
exec(open('ann.py').read())
A.pop(140,None)
ids=json.load(open('picks.json'))
def edge(prof):
    # prof: (n,3) mean colours from the edge inward; find biggest jump in outer 14%
    n=len(prof); m=max(4,int(n*0.14))
    d=np.linalg.norm(np.diff(prof[:m],axis=0),axis=1)
    # smoothed jump between 3-px windows
    best=0;pos=0
    for i in range(2,m-3):
        j=np.linalg.norm(prof[max(0,i-3):i].mean(0)-prof[i:i+3].mean(0))
        if j>best: best=j;pos=i
    return pos,best
out={}
for n in sorted(A):
    i=ids[n]; im=Image.open(f'big/{i}.jpg').convert('RGB'); a=np.asarray(im).astype(float); H,W,_=a.shape
    mid=lambda x0,x1: slice(int(x0),int(x1))
    L=a[mid(H*.2,H*.8)].mean(0)          # columns
    T=a[:,mid(W*.2,W*.8)].mean(1)        # rows
    l,lb=edge(L); r,rb=edge(L[::-1]); t,tb=edge(T); b,bb=edge(T[::-1])
    box=[l if lb>28 else 0, t if tb>28 else 0, W-(r if rb>28 else 0), H-(b if bb>28 else 0)]
    if box!=[0,0,W,H]:
        pad=3; box=[box[0]+(pad if box[0] else 0),box[1]+(pad if box[1] else 0),box[2]-(pad if box[2]<W else 0),box[3]-(pad if box[3]<H else 0)]
        out[n]=[round(box[0]/W,4),round(box[1]/H,4),round(box[2]/W,4),round(box[3]/H,4)]
json.dump(out,open('crops.json','w'),indent=0); print(len(out),'cropped of',len(A))
# sheet: original | crop
keys=sorted(out); T_=230
for s in range(0,len(keys),12):
    sh=Image.new('RGB',(4*2*T_,3*(T_+14)),(60,60,60)); d=ImageDraw.Draw(sh)
    for k,n in enumerate(keys[s:s+12]):
        im=Image.open(f'big/{ids[n]}.jpg').convert('RGB'); W,H=im.size; b=out[n]
        c=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
        x0=(k%4)*2*T_; y0=(k//4)*(T_+14)
        o=im.copy(); o.thumbnail((T_-4,T_-4)); sh.paste(o,(x0+2,y0+2)); c.thumbnail((T_-4,T_-4)); sh.paste(c,(x0+T_+2,y0+2)); d.text((x0+2,y0+T_),str(n),fill=(255,255,0))
    sh.save(f'cs_{s//12:02d}.jpg',quality=85)
