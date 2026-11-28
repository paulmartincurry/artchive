import json,os,re
import numpy as np
from PIL import Image
p=json.load(open('pool.json')); M={}
for i in p:
    fn=f'th/{i}.jpg'
    if not os.path.exists(fn): continue
    try: im=Image.open(fn).convert('RGB'); im.thumbnail((96,96)); a=np.asarray(im.convert('HSV')).reshape(-1,3)/255.
    except Exception: continue
    s,v=a[:,1],a[:,2]
    M[i]={'sat':float((s*v).mean()),'pale':float(((v>.75)&(s<.18)).mean()),'dark':float((v<.2).mean()),'w':im.size[0],'h':im.size[1]}
json.dump(M,open('meas.json','w')); print(len(M))
