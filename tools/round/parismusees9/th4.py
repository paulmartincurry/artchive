import json,os,subprocess,time,re,sys
from concurrent.futures import ThreadPoolExecutor
s=open('/home/claude/artchive/data/works.js',encoding='utf8').read()
have=set(re.findall(r'parismuseescollections\.paris\.fr(/fr/[^"#?]+)',s))
os.makedirs('th',exist_ok=True)
PR={'gall_all':0,'gall_dess':1,'pp_all':2,'carn_aff':3,'cern':4,'carn_paint':5}
def year(x):
    ys=[int(y) for y in re.findall(r'\b(1[0-9]{3}|20[0-9]{2})\b',x or '')]; return max(ys) if ys else None
def get(a):
    u,fn=a
    subprocess.run(['curl','-s','--http1.1','-m','40',u,'-o',fn]); time.sleep(1.5)
idle=0
while idle<6:
    todo=[]
    for l in open('tiles.jsonl'):
        x=json.loads(l); fn=f'th/{x["node"]}.jpg'
        if x['url'] in have or not x['thumb'] or os.path.exists(fn): continue
        y=year(x['date'])
        if y and y>1930: continue
        todo.append((PR.get(x['target'],9),x['thumb'],fn))
    todo.sort(); todo=[(u,f) for _,u,f in todo[:240]]
    if not todo: idle+=1; time.sleep(30); continue
    idle=0
    with ThreadPoolExecutor(3) as ex: list(ex.map(get,todo))
