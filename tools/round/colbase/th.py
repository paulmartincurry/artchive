import json,urllib.request,os,time,sys
from concurrent.futures import ThreadPoolExecutor
p=json.load(open('pool.json')); sel=json.load(open('sel.json')); os.makedirs('th',exist_ok=True)
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def g(k):
    f=f'th/{k}.jpg'
    if os.path.exists(f) and os.path.getsize(f)>500: return
    for a in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(p[k]['thumb'],headers=UA),timeout=60).read(); open(f,'wb').write(b); time.sleep(0.25); return
        except Exception as e: time.sleep(4)
with ThreadPoolExecutor(3) as ex: list(ex.map(g,sel))
print('DONE',len(os.listdir('th')))
