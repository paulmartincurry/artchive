import json,re,os,glob
exec(open('dig.py').read().split("o=json.load")[0])
o=json.load(open('sl.json')); plan=json.load(open('plan2.json'))
M={x['id']:x for x in json.load(open('../manifest.json'))}
ann={}
for l in open('../ann.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|'); ann[int(p[0])]=p[4].split(' Feel:')[0]
srcmap={}
for k in sorted(o):
    full=[]; srcmap[k]=[]
    for (u,f) in plan[k]['work']+plan[k]['maker'][:1]:
        c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' '); full.append(c); srcmap[k].append([u,len(c)])
    open(f'w/src/{k}.txt','w',encoding='utf8').write('\n\n'.join(full))
json.dump(srcmap,open('srcmap.json','w'),ensure_ascii=False)
ids=sorted(o)
for f in glob.glob('dig/*'): os.remove(f)
STOP=set('the a an of in on at and with from to by for de la le du da do das dos em no na portrait self view study life still'.split())
def snip(c,title):
    ws=[w for w in re.findall(r"[A-Za-zÀ-ÿ']{4,}",re.sub(r'\(.*?\)','',title)) if w.lower() not in STOP]
    best=None
    for n in (3,2):
        for i in range(len(ws)-n+1):
            ph=' '.join(ws[i:i+n]); m=re.search(re.escape(ph),c,re.I)
            if m: best=m.start(); break
        if best is not None: break
    if best is None and ws:
        w=max(ws,key=len)
        if len(w)>=7:
            m=re.search(re.escape(w),c,re.I); best=m.start() if m else None
    if best is None or best<450: return ''
    return c[max(0,best-220):best+330].replace('\n',' ')
N=40; seen=set()
for b in range(0,len(ids),N):
    blk=[]
    for k in ids[b:b+N]:
        v=o[k]; p=plan[k]; d=[f"## {k[6:]} | {v['title']} | {v['artist']} | {v['date']} | {v['museum']}","PIC: "+ann.get(M[k]['idx'],'?')]
        for n,(u,f) in enumerate(p['work'][:1]):
            c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' ')
            d.append(f"W[{u.split('//')[1].split('.')[0]}]: "+c[:950].replace('\n',' '))
        for (u,f) in p['maker'][:1]:
            c=clean(open(f,encoding='utf8').read()).replace('&nbsp;',' ')
            if u not in seen:
                seen.add(u); d.append(f"M[{u.split('//')[1].split('.')[0]}]: "+c[:520].replace('\n',' '))
            if not p['work']:
                s=snip(c,v['title'])
                if s: d.append('T: …'+s+'…')
        blk.append('\n'.join(d))
    open(f'dig/d{b//N+1:02d}.txt','w',encoding='utf8').write('\n\n'.join(blk))
print(len(ids),[os.path.getsize(f) for f in sorted(glob.glob('dig/*'))])
