import json,os,numpy as np
from PIL import Image
R={json.loads(l)['id']:json.loads(l) for l in open('recs.jsonl')}
out={}
for f in os.listdir('th'):
    i=f[:-4]
    try: im=np.asarray(Image.open('th/'+f).convert('HSV').resize((100,100))).reshape(-1,3)/255.
    except Exception: continue
    s=im[:,1]*im[:,2]
    out[i]=float(np.sort(s)[-2000:].mean())
json.dump(out,open('rank.json','w'))
print(len(out))
