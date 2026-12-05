import json,os,numpy as np
from PIL import Image
old=json.load(open('rank.json')) if os.path.exists('rank.json') else {}
for f in os.listdir('th'):
    i=f[:-4]
    if i in old: continue
    try: im=np.asarray(Image.open('th/'+f).convert('HSV').resize((80,80))).reshape(-1,3)/255.
    except Exception: continue
    s=im[:,1]*im[:,2]; old[i]=float(np.sort(s)[-1200:].mean())
json.dump(old,open('rank.json','w')); print(len(old))
