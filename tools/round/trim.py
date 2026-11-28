import json,numpy as np
from PIL import Image
keep=json.load(open('keep.json')); T={}
for i in keep:
    im=Image.open(f'm800/{i}.jpg').convert('RGB'); a=np.asarray(im).astype(float); h,w,_=a.shape
    c=np.median(np.concatenate([a[:3].reshape(-1,3),a[-3:].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)]),axis=0)
    flat=(c.max()-c.min()<25) and (c.mean()<45 or c.mean()>225)
    box=[0,0,1,1]
    if flat:
        d=np.abs(a-c).max(axis=2)>38
        rows=np.where(d.mean(axis=1)>.04)[0]; cols=np.where(d.mean(axis=0)>.04)[0]
        if len(rows) and len(cols): box=[cols[0]/w,rows[0]/h,(cols[-1]+1)/w,(rows[-1]+1)/h]
    T[i]={'size':[w,h],'box':[round(x,4) for x in box],'bg':[int(x) for x in c]}
json.dump(T,open('trim.json','w'))
n=[i for i in keep if (T[i]['box'][2]-T[i]['box'][0])*(T[i]['box'][3]-T[i]['box'][1])<0.94]; print(len(n),n)
