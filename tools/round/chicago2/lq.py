import json,base64,io,collections
import numpy as np
from PIL import Image
P=json.load(open('pool.json'));sc={}
for p in P:
  t=p.get('thumbnail') or {}
  l=t.get('lqip')
  if not l: continue
  try:
    a=np.asarray(Image.open(io.BytesIO(base64.b64decode(l.split(',')[1]))).convert('RGB')).astype(float)/255
  except: continue
  mx,mn=a.max(2),a.min(2);sat=mx-mn;L=a.mean(2)
  pale=((L>0.72)&(sat<0.12)).mean()
  w=t.get('width') or 0;h=t.get('height') or 0
  sc[p['id']]=sat.mean()*2+L.std()*1.5-pale*0.8 - (0.3 if max(w,h)<700 else 0)
by=collections.defaultdict(list)
for p in P:
  if p['id'] in sc: by[p['artwork_type_title']].append((sc[p['id']],p['id']))
keep=[]
Q={'Drawing and Watercolor':1500,'Textile':1300,'Ceramics':500,'Glass':300,'Costume and Accessories':450,'Metalwork':250,'Sculpture':300,'Arms':100,'Furniture':80,'Decorative Arts':120,'Armor':90,'Book':241,'Miniature Painting':206,'Coverings and Hangings':40}
for t,v in by.items():
  v.sort(reverse=True);keep+= [i for s,i in v[:Q.get(t,100)]]
print(len(sc),len(keep));json.dump(keep,open('keep.json','w'))
