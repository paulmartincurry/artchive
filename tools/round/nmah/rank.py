import json,os,re,numpy as np
from PIL import Image
P=json.load(open('pool1.json'))
def g(t):
  if re.search(r'collotype|cyanotype|platinum|gum|photograph|albumen|zoopraxis',t): return 'ph'
  if re.search(r'lithograph|print|engraving|silhouette',t): return 'pr'
  if re.search(r'sketch|drawing|painting',t): return 'pt'
  if re.search(r'quilt|sampler|lace|jacquard|flag',t): return 'tx'
  return 'ob'
out={}
for p in P:
  fn=f"th/{p['k']}.jpg"
  if not os.path.exists(fn): continue
  try: a=np.asarray(Image.open(fn).convert('RGB').resize((64,64))).astype(float)/255
  except Exception: continue
  mx,mn=a.max(2),a.min(2); sat=mx-mn; L=a.mean(2)
  pale=((L>0.72)&(sat<0.12)).mean()
  sc=sat.mean()*2+L.std()*1.5-pale*0.8
  out.setdefault(g(p['ty']),[]).append((sc,p['k']))
for t,v in out.items():
  v.sort(reverse=True); print(t,len(v)); json.dump([i for s,i in v],open(f'o_{t}.json','w'))
