import json,re,sys
sys.path.insert(0,'/home/claude/cut2')
src=open('build_cuts.py').read()
TH=eval(src[src.index('TH=['):src.index(']\nnames')+1][3:])
want={'Ships':6,'Statues':4,'Dancers':5,'Insects':4,'Masks':4,'Music':4,'Sea creatures':4,'Horses':3,'Dogs':3,'Armour':3,'Skulls':3}
rx={n:re.compile(r,re.I) for n,r in TH}
pool=json.load(open('pool.json'))
cuts=json.load(open('/home/user/artchive/data/cuts.json'))['w']; rej=set(json.load(open('reject.json')))
see=json.load(open('/home/user/artchive/data/see.json'))
import subprocess
titles=json.loads(subprocess.check_output(['node','-e',"const W=require('./load.js');const o={};for(const w of W)o[w.id]=(w.title||'')+' | '+(w.medGroup||'');console.log(JSON.stringify(o))"]))
out=[];from collections import Counter;c=Counter()
for p in pool:
  if p['id'] in cuts or p['id'] in rej: continue
  t=titles.get(p['id'],''); txt=t+' '+see.get(p['id'],'').split('Feel:')[0]
  b=0;hit=[]
  for n,w in want.items():
    if rx[n].search(t): b+=w*10;hit.append(n)
    elif rx[n].search(txt): b+=w*4;hit.append(n)
  if 'Statues' in hit and 'Sculpture' in t: b+=20
  if b: out.append((b+p['score']/10,p,hit))
out.sort(key=lambda x:-x[0])
from collections import defaultdict
bucket=defaultdict(list)
for o in out: bucket[max(o[2],key=lambda n:want[n])].append(o)
rr=[];i=0
while any(bucket.values()):
  for n in list(want):
    if bucket[n]: rr.append(bucket[n].pop(0))
out=rr
for _,_,h in out[:1500]:
  for x in h:c[x]+=1
print(len(out),c)
json.dump([p for _,p,_ in out],open('pool.json','w'))
