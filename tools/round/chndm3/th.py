import json,os,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
P=json.load(open('poolA.json'))+json.load(open('poolD.json'))
def f(p):
    fn=f"th/{p['k']}.jpg"
    if os.path.exists(fn) and os.path.getsize(fn)>500: return 1
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(p['img']+'&max=200',headers={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}),timeout=40).read()
            if len(b)>500: open(fn,'wb').write(b); return 1
        except Exception as e: time.sleep(3)
    return 0
with ThreadPoolExecutor(10) as ex: r=list(ex.map(f,P))
print('done',sum(r),len(r))
