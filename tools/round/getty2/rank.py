import json,os,re,numpy as np,collections
from PIL import Image
P=json.load(open('pool1.json'));sc=[]
for f in os.listdir('th'):
  i=int(f[:-4])
  try: a=np.asarray(Image.open('th/'+f).convert('RGB').resize((64,64))).astype(float)/255
  except: continue
  mx,mn=a.max(2),a.min(2);sat=mx-mn;L=a.mean(2)
  pale=((L>0.72)&(sat<0.12)).mean(); white=((L>0.9)&(sat<0.06)).mean()
  sc.append((sat.mean()*2+L.std()*1.5-pale*0.8-white*0.3,i))
sc.sort(reverse=True); cnt=collections.Counter(); order=[]
for s,i in sc:
  m=re.search(r'Ms\.?\s*([^,(]+?)(?:\s*\(|,)',P[i]['lab']); k=m.group(1).strip() if m else P[i]['lab']
  if cnt[k]>=5: continue
  cnt[k]+=1; order.append(i)
  if len(order)>=1104: break
json.dump(order,open('order.json','w'));print(len(order),len(cnt))
