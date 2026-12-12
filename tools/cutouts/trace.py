import cv2, numpy as np, json, os, sys
D='/home/claude/cut2/'
out={}
if os.path.exists(D+'cuts_raw.json'): out=json.load(open(D+'cuts_raw.json'))
for f in sorted(os.listdir(D+'masks')):
    i=f[:-4]
    if i in out: continue
    m=cv2.imread(D+'masks/'+f,cv2.IMREAD_GRAYSCALE)
    if m is None: continue
    H,W=m.shape; tot=H*W
    b=(m>127).astype(np.uint8)
    fg=b.sum()/tot
    unc=((m>30)&(m<225)).sum()/max(1,b.sum())
    n,lab,st,_=cv2.connectedComponentsWithStats(b,8)
    areas=st[1:,4] if n>1 else np.array([0])
    big=areas.max()/max(1,b.sum())
    edge=np.concatenate([b[0],b[-1],b[:,0],b[:,-1]]).mean()
    sides=sum(x.mean()>0.15 for x in [b[0],b[-1],b[:,0],b[:,-1]])
    # keep components >= 3% of largest
    keep=np.zeros_like(b)
    for k in range(1,n):
        if st[k,4]>=0.03*areas.max(): keep[lab==k]=1
    keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    cs,hi=cv2.findContours(keep,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    polys=[]
    for c in cs:
        a=cv2.contourArea(c)
        if a<0.0015*tot: continue
        e=cv2.approxPolyDP(c,max(0.8,0.0016*(W+H)),True).reshape(-1,2)
        if len(e)<3: continue
        p=[]
        for x,y in e: p+= [int(round(x/W*1000)),int(round(y/H*1000))]
        polys.append(p)
    ys,xs=np.nonzero(keep)
    if len(xs)==0: out[i]={'ok':0,'why':'empty'}; continue
    bb=[int(xs.min()/W*1000),int(ys.min()/H*1000),int((xs.max()+1)/W*1000),int((ys.max()+1)/H*1000)]
    why=[]
    if fg<0.04: why.append('small')
    if fg>0.85: why.append('full')
    if unc>0.22: why.append('soft')
    if big<0.55: why.append('scattered')
    if sides>=3: why.append('edges')
    if (bb[2]-bb[0])*(bb[3]-bb[1])>0.96e6: why.append('box')
    rect=keep.sum()/max(1,(xs.max()-xs.min()+1)*(ys.max()-ys.min()+1))
    if rect>0.86: why.append('rect')
    if sum(len(p) for p in polys)>1400: why.append('busy')
    out[i]={'ok':0 if why else 1,'why':','.join(why),'fg':round(float(fg),3),'unc':round(float(unc),3),'big':round(float(big),3),'b':bb,'p':polys}
json.dump(out,open(D+'cuts_raw.json','w'),separators=(',',':'))
ok=sum(v['ok'] for v in out.values()); print(len(out),'traced',ok,'ok')
from collections import Counter; print(Counter(w for v in out.values() for w in v.get('why','').split(',') if w))
