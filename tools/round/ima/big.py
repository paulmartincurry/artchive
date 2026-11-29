import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('det.json')); S=json.load(open('sel.json')); os.makedirs('l',exist_ok=True)
def g(k):
    f=f'l/{k}.jpg'
    if os.path.exists(f) and os.path.getsize(f)>3000: return 1
    u=D[k]['images'][0]['iiif_url']+'/full/%5E!600,600/0/default.jpg'
    return subprocess.run(['curl','-s','-m','60','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout=='200'
with ThreadPoolExecutor(3) as ex: print(sum(ex.map(g,S)),len(S))
