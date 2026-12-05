import json,os,numpy as np
from PIL import Image
P=json.load(open('pool.json')); out={}
for p in P:
    fn=f"th/{p['id']}.jpg"
    if not os.path.exists(fn): continue
    a=np.asarray(Image.open(fn).convert('RGB').resize((64,64))).astype(float)/255
    mx,mn=a.max(2),a.min(2); sat=(mx-mn); L=a.mean(2)
    pale=((L>0.72)&(sat<0.12)).mean()
    sc=sat.mean()*2+L.std()*1.5-pale*0.8
    out.setdefault(p['type'],[]).append((sc,p['id']))
R={}
for t,v in out.items():
    v.sort(reverse=True); R[t]=[i for s,i in v]; print(t,len(v))
json.dump(R,open('rank.json','w'))
