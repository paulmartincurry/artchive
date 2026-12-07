import json,re,sys
exec(open('/home/claude/mvt/q.py').read())
R=json.load(open(sys.argv[1])); T=json.load(open('/home/claude/mvt/tags.json'))
tot=[];
for q,pat in Q:
    r=R[q]
    if pat is None:
        if '-v' in sys.argv: print(' EYE',q,'|',' ; '.join(f'{t[:25]} ({a[:15]})' for _,t,a in r[:8]))
        continue
    ok=sum(1 for i,_,_ in r if re.search(pat,T.get(i,'')))
    tot.append(ok/max(1,len(r)))
    print(f'{ok:2d}/{len(r):2d} {q}')
print('mean precision@24',round(sum(tot)/len(tot),3))
