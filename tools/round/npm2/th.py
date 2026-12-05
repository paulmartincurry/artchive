import json,os,time,urllib.request,sys
from concurrent.futures import ThreadPoolExecutor
L=json.load(open('list.json')); os.makedirs('th',exist_ok=True)
ks=json.load(open('todo.json'))

UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def f(k):
    p=f'th/{k}.jpg'
    if os.path.exists(p): return
    v=L[k]
    for t in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f"https://digitalarchive.npm.gov.tw/opendata/Image/GetImage?imageId={v['im']}&randomCode={v['code']}",headers=UA),timeout=60).read()
            open(p,'wb').write(b); time.sleep(0.3); return
        except Exception: time.sleep(5)
with ThreadPoolExecutor(4) as ex: list(ex.map(f,ks))
print('done',len(ks))
