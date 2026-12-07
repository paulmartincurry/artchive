import json,re,sys,unicodedata
sys.path.insert(0,'/home/claude/r96'); from lib import *; exec(open('/home/claude/r178w/spec40.py').read())
def clean(x): return re.sub(r'\[\d+\]','',re.sub(r'\s*\[Pg \d+\]\s*',' ',x)).replace('_','').replace('--','—')
def cut_verse(c):
    t=load(c['id']); i=-1
    for _ in range(c.get('occ',1)): i=t.find(c['a'],i+1)
    assert i>=0,(c['title'],'start')
    j=t.find(c['b'],i); assert j>=0,(c['title'],'end'); j+=len(c['b'])
    seg=t[i:j]
    if c.get('wrap3'):
        L=[]
        for l in seg.split('\n'):
            ind=len(l)-len(l.lstrip())
            if ind==3 and L and L[-1].strip() and not L[-1].startswith(' '): L[-1]=L[-1].rstrip()+' '+l.strip()
            else: L.append(l)
        seg='\n'.join(L)
    if c.get('wrap4'):
        L=[]
        for l in seg.split('\n'):
            ind=len(l)-len(l.lstrip())
            if ind==4 and L and L[-1].strip(): L[-1]=L[-1].rstrip()+' '+l.strip()
            else: L.append(l)
        seg='\n'.join(L)
    if c.get('wrap6'):
        L=[]
        for l in seg.split('\n'):
            ind=len(l)-len(l.lstrip())
            if 6<=ind<30 and L and L[-1].strip(): L[-1]=L[-1].rstrip()+' '+l.strip()
            else: L.append(l)
        seg='\n'.join(L)
    if c.get('wrap'):
        L=[]
        for l in seg.split('\n'):
            ind=len(l)-len(l.lstrip())
            if 8<=ind<30 and L: L[-1]=L[-1].rstrip()+' '+l.strip()
            else: L.append(l)
        seg='\n'.join(L)
    lines=seg.split('\n')
    ind=min((len(l)-len(l.lstrip()) for l in lines[1:] if l.strip()),default=0)
    out=[lines[0].strip()]+[(l[ind:] if c.get('keepindent') else l.strip()) for l in lines[1:]]
    txt='\n'.join(out); txt=re.sub(r'\n{3,}','\n\n',txt).rstrip()
    if c.get('keepindent'):  # cummings: keep relative indent with no-break spaces
        txt='\n'.join(re.sub(r'^( +)',lambda m:'  '*(len(m.group(1))//2)+(' ' if len(m.group(1))%2 else ''),l) for l in txt.split('\n'))
    return clean(txt)
def cut_prose(c):
    P=paras(load(c['id'])); q=norm(c['a'])
    i=[k for k,p in enumerate(P) if q in norm(p)]; assert i,(c['title'],'start'); i=i[0]
    ps=[re.sub(r'\s+',' ',P[k]).strip() for k in range(i,i+c['n'])]
    if c.get('startin'):
        p=ps[0]; m=None; q2=norm(c.get('a2',c['a']))
        for st in range(len(p)):
            if norm(p[st:]).startswith(q2): m=st
        ps[0]=p[m:] if m is not None else p
        ps[0]=ps[0].lstrip('"“ ')
    if c.get('stop'):
        last=ps[-1]; k=last.find(c['stop']); assert k>=0,(c['title'],'stop'); ps[-1]=last[:k+len(c['stop'])]
    ps=[p for p in ps if not re.fullmatch(r'[*\s]+|\[Illustration[^\]]*\]',p)]
    return clean('\n\n'.join(ps))
def post(c,ft):
    if c.get('edda'):
        ft=re.sub(r'(?m)^\d+\. ','',ft); ft=re.sub(r' +\| +',' ',ft)
    if c.get('hes'):
        ft=re.sub(r'^\(ll\. [\d-]+\) ','',ft); ft=re.sub(r' (\d{3,4}) ',' ',ft)
    ft=re.sub(r' ?\{[0-9a-z]+\}','',ft)
    return ft
recs=[]; bad=0
for c in C:
    ft=cut_verse(c) if c['k']=='V' else cut_prose(c)
    ft=post(c,ft)
    if c.get('decap'):
        f,_,rest=ft.partition('\n')
        f=re.sub(r"\b[A-Z][A-Z’]+\b",lambda m:(m.group(0).capitalize() if m.start()==0 else m.group(0).lower()),f,count=2)
        ft=f+'\n'+rest
    h=clean(c['hook'])
    ok=norm(h) in norm(ft)
    if not ok: bad+=1; print('HOOK NOT IN TEXT:',c['title'])
    recs.append(dict(c=c,full=ft,hook=h))
    print(('ok ' if ok else 'XX ')+c['title'][:60],'|',len(ft.split()),'words')
json.dump([dict(r['c'],full=r['full'],hook=r['hook']) for r in recs],open('/home/claude/r178w/cut40.json','w'),ensure_ascii=False,indent=1)
print('bad',bad,'n',len(recs))
