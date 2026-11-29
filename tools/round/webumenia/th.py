import json,subprocess,urllib.parse,os
from concurrent.futures import ThreadPoolExecutor
p=[x for x in json.load(open('pool.json')) if (x.get('date_latest') or 9999)<=1930 and x.get('images') and isinstance(x['images'][0],str)]
def get(x):
    fn='th/'+x['id'].replace(':','_')+'.jpg'
    if os.path.exists(fn) and os.path.getsize(fn)>2000: return
    u='https://img.webumenia.sk/preview/?path='+urllib.parse.quote(x['images'][0] if isinstance(x['images'][0],str) else str(list(x['images'][0].values())[0]),safe='')+'&size=400'
    subprocess.run(['curl','-s','-m','40','-o',fn,u])
with ThreadPoolExecutor(4) as e: list(e.map(get,p))
print(len(os.listdir('th')))
