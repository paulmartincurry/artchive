import json,subprocess,os,time
from concurrent.futures import ThreadPoolExecutor
p=json.load(open('pool.json'))
def g(x):
    f=f"th/{x['artwork_id']}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>800: return 1
    u=x['images'][0]['iiif_url']+'/full/%5E!300,300/0/default.jpg'
    for k in range(3):
        r=subprocess.run(['curl','-s','-m','40','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if r=='200': return 1
        if r in('429','503'): time.sleep(20)
        else: time.sleep(2)
    return 0
with ThreadPoolExecutor(3) as ex: res=list(ex.map(g,p))
print(sum(res),len(res))
