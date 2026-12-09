import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
os.makedirs('th',exist_ok=True); T=[]
for f in os.listdir('obj'):
    o=json.load(open('obj/'+f))
    if o.get('isPublicDomain') and o.get('primaryImageSmall') and int(o.get('objectEndDate') or 9999)<=1930 and not os.path.exists(f"th/{o['objectID']}.jpg"): T.append((o['objectID'],o['primaryImageSmall']))
print(len(T),flush=True)
def g(t):
    fn=f'th/{t[0]}.jpg'; subprocess.run(['curl','-s','-m','60','-o',fn,t[1].replace(' ','%20')])
    if os.path.exists(fn) and os.path.getsize(fn)<3000: os.remove(fn)
with ThreadPoolExecutor(6) as ex: list(ex.map(g,T))
print('done',len(os.listdir('th')))
