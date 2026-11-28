import json,os,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
p=json.load(open('pool.json'))
def f(i):
    fn=f'th/{i}.jpg'
    if os.path.exists(fn) and os.path.getsize(fn)>500: return 1
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://1.api.artsmia.org/{i}.jpg',headers={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}),timeout=30).read()
            if len(b)>500: open(fn,'wb').write(b); return 1
        except Exception as e: time.sleep(3)
    return 0
with ThreadPoolExecutor(3) as ex: r=list(ex.map(f,list(p)))
print(sum(r),len(r))
