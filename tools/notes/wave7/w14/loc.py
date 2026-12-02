import json,subprocess,time,os
L=json.load(open('lab.json'))
for vid,u,*_ in L:
    if 'loc.gov' not in u or os.path.exists(f'src/{vid}.m.txt'): continue
    r=subprocess.run(['curl','-s','-A','Artchive notes (paulmartincurry.com/artchive)',u.rstrip('/')+'/?fo=json'],capture_output=True,text=True).stdout
    try: d=json.loads(r)
    except: print('bad',vid,r[:80]); time.sleep(20); continue
    it=d.get('item',d)
    parts=[]
    for k in ('title','date','created_published','medium','summary','notes','creators','subjects','place','repository'):
        v=it.get(k)
        if not v: continue
        if isinstance(v,list): v=' | '.join(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False) for x in v)
        parts.append(f'[{k}] {v}')
    open(f'src/{vid}.m.txt','w').write('\n'.join(parts)); print('ok',vid,len('\n'.join(parts)))
    time.sleep(8)
