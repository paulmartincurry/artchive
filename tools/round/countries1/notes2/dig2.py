import json,re,os,glob
exec(open('dig.py').read().split("o=json.load")[0])
o=json.load(open('sl.json')); plan=json.load(open('plan2.json'))
M={x['id']:x for x in json.load(open('../manifest.json'))}
ann={}
for l in open('../ann2.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|')
    if len(p)>4: ann[int(p[0])]=p[4].split(' Feel:')[0]
done={'VAULT-'+l.split('|')[0] for f in glob.glob('w/b*.txt') for l in open(f) if l.strip()}
srcmap={}
for k in sorted(o):
    full=[]; srcmap[k]=[]
    for (u,f) in plan[k]['work']+plan[k]['maker'][:1]:
        c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' '); full.append(c); srcmap[k].append([u,len(c)])
    open(f'w/src/{k}.txt','w',encoding='utf8').write('\n\n'.join(full))
json.dump(srcmap,open('srcmap.json','w'),ensure_ascii=False)
ids=[k for k in sorted(o) if k not in done]
for f in glob.glob('dig/*'): os.remove(f)
N=22
for b in range(0,len(ids),N):
    seen=set(); blk=[]
    for k in ids[b:b+N]:
        v=o[k]; p=plan[k]; d=[f"## {k[6:]} | {v['title']} | {v['artist']} | {v['date']} | {v['museum']} | {v['country']}","PIC: "+ann.get(M[k]['idx'],'?')]
        tot=0
        for n,(u,f) in enumerate(p['work']):
            c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' ')
            if n==0 or tot<500: d.append(f"W[{u.split('//')[1].split('.')[0]}]: "+c[:1100 if n==0 else 700].replace('\n',' ')); tot+=len(c)
        for (u,f) in p['maker'][:1]:
            if u in seen: d.append('M: see above'); continue
            seen.add(u); c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' ')
            d.append(f"M[{u.split('//')[1].split('.')[0]}]: "+c[:400 if tot>600 else 800].replace('\n',' '))
        blk.append('\n'.join(d))
    open(f'dig/d{b//N+1:02d}.txt','w',encoding='utf8').write('\n\n'.join(blk))
print(len(ids),[os.path.getsize(f) for f in sorted(glob.glob('dig/*'))])
