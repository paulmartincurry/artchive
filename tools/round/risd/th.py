import json,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('pages.json')); os.makedirs('th',exist_ok=True)
ks=json.load(open('k2.json'))
def g(k):
    f=f'th/{k}.jpg'
    if os.path.exists(f) and os.path.getsize(f)>1500: return 1
    r=subprocess.run(['curl','-s','-m','60','-L','-o',f,'-w','%{http_code}',D[k]['ims'][0]['prev']],capture_output=True,text=True).stdout
    time.sleep(0.2); return r=='200'
with ThreadPoolExecutor(4) as ex: print(sum(ex.map(g,ks)),len(ks))
