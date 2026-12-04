import json,os,numpy as np,collections
from PIL import Image
P={p['id']:p for p in json.load(open('pool.json'))};by=collections.defaultdict(list)
for f in os.listdir('th'):
  i=int(f[:-4]);a=np.asarray(Image.open('th/'+f).convert('RGB').resize((64,64))).astype(float)/255
  mx,mn=a.max(2),a.min(2);sat=mx-mn;L=a.mean(2)
  pale=((L>0.72)&(sat<0.12)).mean(); white=((L>0.9)&(sat<0.06)).mean()
  sc=sat.mean()*2+L.std()*1.5-pale*0.8-white*0.3
  by[P[i]['artwork_type_title']].append((sc,i))
order=[]
Q={'Drawing and Watercolor':260,'Textile':220,'Ceramics':80,'Glass':45,'Costume and Accessories':80,'Metalwork':40,'Sculpture':60,'Arms':20,'Furniture':15,'Decorative Arts':25,'Armor':20,'Book':60,'Miniature Painting':120,'Coverings and Hangings':20}
for t,v in by.items():
  v.sort(reverse=True);order+=[i for s,i in v[:Q[t]]]
json.dump(order,open('order.json','w'));print(len(order))
