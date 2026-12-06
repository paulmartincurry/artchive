import json,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
c=json.load(open('cand.json'))
def g(k):
    p=f'th/{k}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>1000: return
    subprocess.run(['curl','-s','-L','-m','30','-o',p,f'https://media.collections.yale.edu/thumbnail/yuag/obj/{k}'])
with ThreadPoolExecutor(3) as ex: list(ex.map(g,c))
print(len(os.listdir('th')))
