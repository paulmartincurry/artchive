import json,urllib.request,os,time
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('pool.json')); os.makedirs('th',exist_ok=True)
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def g(k):
    f=f'th/{k}.jpg'
    if os.path.exists(f) and os.path.getsize(f)>500: return
    for a in range(3):
        try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request('https://kokoelma.kansallisgalleria.fi'+P[k]['m']['jpg']['250'],headers=UA),timeout=60).read()); time.sleep(0.15); return
        except Exception as e: time.sleep(3)
with ThreadPoolExecutor(3) as ex: list(ex.map(g,list(P)))
print('DONE',len(os.listdir('th')))
