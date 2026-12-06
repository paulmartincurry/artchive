import json,sys,numpy as np
from PIL import Image,ImageDraw
sys.path.insert(0,'.'); from ann import A
B={}
for k in A:
    im=np.asarray(Image.open(f'l/{k}.jpg').convert('RGB'),dtype=float); h,w,_=im.shape
    c=np.concatenate([im[:6,:6].reshape(-1,3),im[:6,-6:].reshape(-1,3),im[-6:,:6].reshape(-1,3),im[-6:,-6:].reshape(-1,3)])
    bg=np.median(c,axis=0)
    if c.std(axis=0).max()>8: continue
    diff=np.abs(im-bg).max(axis=2)>28
    rows=np.where(diff.mean(axis=1)>0.04)[0]; cols=np.where(diff.mean(axis=0)>0.04)[0]
    if not len(rows) or not len(cols): continue
    y0,y1,x0,x1=rows[0],rows[-1],cols[0],cols[-1]
    if y0<4 and x0<4 and y1>h-5 and x1>w-5: continue
    pad=2; box=[max(0,x0-pad)/w,max(0,y0-pad)/h,min(w,x1+pad)/w,min(h,y1+pad)/h]
    if (box[2]-box[0])*(box[3]-box[1])<0.35: continue
    B[str(k)]=[round(x,4) for x in box]
json.dump(B,open('boxes.json','w'),indent=0); print(len(B))
ks=list(B); 
for s in range(0,len(ks),24):
    sh=Image.new('RGB',(6*310,4*330),(255,0,255)); d=ImageDraw.Draw(sh)
    for j,k in enumerate(ks[s:s+24]):
        im=Image.open(f'l/{k}.jpg').convert('RGB'); W,H=im.size; x0,y0,x1,y1=B[k]
        cr=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H))); cr.thumbnail((300,300)); x=(j%6)*310+5;y=(j//6)*330+5; sh.paste(cr,(x,y)); d.text((x,y+305),k,fill=(0,0,0))
    sh.save(f'cr_{s}.jpg')
