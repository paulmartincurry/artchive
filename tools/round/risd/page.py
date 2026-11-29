import json,subprocess,re,html,time,os,sys
from concurrent.futures import ThreadPoolExecutor
# Read each object page: per-object CC0 line, first carousel image (copyright flag, preview, zoom, download id).
P=json.load(open('pool.json')); ids=json.load(open(sys.argv[1])) if len(sys.argv)>1 else list(P)
OUT='pages.json'; D=json.load(open(OUT)) if os.path.exists(OUT) else {}
def one(k):
    if k in D: return
    u=P[k]['url']
    for t in range(3):
        s=subprocess.run(['curl','-s','-m','60','-L',u],capture_output=True).stdout.decode('utf8','replace')
        if 'carousel' in s or 'object' in s: break
        time.sleep(5)
    cc0='This object is in the <strong>Public Domain</strong> and available under a <a href="https://creativecommons.org/publicdomain/zero' in s
    items=re.findall(r'<div class="carousel-item[^"]*"([^>]*)>',s)
    ims=[]
    for a in items:
        g=lambda n: (re.search(n+r'="([^"]*)"',a) or [None,None])[1]
        ims.append({'copy':g('data-asset-copyright'),'prev':g('data-preview-url'),'zoom':g('data-zoom-url'),'dl':g('data-download-url')})
    D[k]={'cc0':cc0,'ims':ims}
    time.sleep(0.4)
with ThreadPoolExecutor(2) as ex: list(ex.map(one,ids))
json.dump(D,open(OUT,'w')); print(len(D),sum(1 for v in D.values() if v['cc0']))
