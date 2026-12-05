import json,os,numpy as np
from PIL import Image
P=json.load(open('pool1.json')); out={}
G={'Painting':'pt','Print':'pr','Drawing':'pt','Calligraphy':'pt','Album':'pt','Manuscript':'pt','Collage':'pt','Book':'pt','Costume and Textile':'tx'}
for p in P:
    fn=f"th/{p['k']}.jpg"
    if not os.path.exists(fn) or os.path.getsize(fn)<1500: continue
    try: a=np.asarray(Image.open(fn).convert('RGB').resize((64,64))).astype(float)/255
    except Exception: continue
    mx,mn=a.max(2),a.min(2); sat=(mx-mn); L=a.mean(2)
    pale=((L>0.72)&(sat<0.12)).mean()
    sc=sat.mean()*2+L.std()*1.5-pale*0.8
    out.setdefault(G.get(p['ty'][0],'ob'),[]).append((sc,p['k']))
R={}
for t,v in out.items():
    v.sort(reverse=True); R[t]=[i for s,i in v]; print(t,len(v))
json.dump(R,open('rank.json','w'))
