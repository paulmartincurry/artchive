import json,os
exec(open('/home/claude/r101/notes2.py').read())
F=json.load(open('final2.json'));R={}
for l in open('recs.jsonl'):
  r=json.loads(l);R[r['id']]=r
os.makedirs('src2',exist_ok=True); bad=0
for k,(n,ev) in N.items():
  r=R[F[k]]
  t='\n'.join(x for x,l in r['texts'])+'\nDate: '+r['date']+'\nMakers: '+', '.join(r['makers'])+'\nMaterials: '+', '.join(r['mats'])+'\n'
  open(f'src2/{k}.m.txt','w').write(t)
  for e in ev:
    if e not in t: print('MISS',k,e[:80]); bad+=1
print(len(N),'bad',bad)
