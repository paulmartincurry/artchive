import json,os,sys,time,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
K=open(os.path.expanduser('~/.config/artchive/si_key')).read().strip()
q='unit_code:CHNDM AND media_usage:CC0 AND online_media_type:Images'
os.makedirs('pg',exist_ok=True)
def get(start):
    fn=f'pg/{start}.json'
    if os.path.exists(fn): return 1
    u='https://api.si.edu/openaccess/api/v1.0/search?'+urllib.parse.urlencode({'q':q,'rows':100,'start':start,'api_key':K})
    for t in range(5):
        try: j=json.load(urllib.request.urlopen(u,timeout=120)); json.dump(j['response']['rows'],open(fn,'w')); return 1
        except Exception as e: time.sleep(10)
    return 0
with ThreadPoolExecutor(6) as ex: r=list(ex.map(get,range(0,54700,100)))
print('done',sum(r),len(r))
