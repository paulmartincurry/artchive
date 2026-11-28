import json,re,collections
p=json.load(open('pool.json')); M=json.load(open('meas.json'))
s=open('/home/claude/artchive/data/works.js').read(); site=json.loads(s[s.index('['):s.rindex(']')+1])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t or '').lower())
havet=collections.defaultdict(set)
for w in site: havet[key(w['title'],'')].add((w.get('artist') or '').lower())
def year(d):
    d=d or ''
    m=re.search(r'(\d+)(?:st|nd|rd|th)(?:[–-]\d+(?:st|nd|rd|th))? century( BCE)?',d)
    if m: y=(int(m.group(1))-1)*100+50; return -y if m.group(2) else y
    m=re.search(r'(\d{3,4})',d)
    if m:
        y=int(m.group(1)); return -y if 'BCE' in d or 'B.C' in d else y
    m=re.search(r'(\d{1,2})\s*BCE',d)
    return None
def acc(a):
    a=a or ''
    m=re.match(r'^(?:P\.)?(\d{4})\.',a)
    if m: return int(m.group(1))
    m=re.match(r'^(?:P\.)?(\d{2})\.',a)
    if m: y=int(m.group(1)); return 1900+y if y>=14 else 2000+y
    return None
out=[]
for i,v in p.items():
    if i not in M: continue
    if (v['accession_number'] or '').startswith('L'): continue
    v['y']=year(v['dated']); v['acc']=acc(v['accession_number']); m=M[i]
    cl=v['classification'] or ''
    twoD=bool(re.search(r'Painting|Print|Drawing|Textile|Photograph|Calligraphy|Book',cl))
    v['old_obj']=(not twoD) and (v['y'] is None or v['y']<1600)
    if v['old_obj'] and not ((v['acc'] and v['acc']<1970) or v.get('provenance')): continue
    if cl in ('Judaica','Ceremonial Objects') or 'Ceremonial' in cl: continue
    t=key(v['title'],''); a=(v['artist'] or '').lower()
    if t in havet and any((x.split()[-1] if x.split() else 'zz') in a or 'unknown' in x for x in havet[t]): continue
    v['onview']=(v['room'] or '').startswith('G')
    v['score']=m['sat']*(1-m['pale'])*(1-0.5*max(0,m['dark']-.5))*(1.25 if v['onview'] else 1)
    out.append(v)
print(len(out)); c=collections.Counter((v['continent'],bool(v['onview'])) for v in out); print(c.most_common(12))
json.dump({str(v['id']):v for v in out},open('cand.json','w'))
def grp(f,n,name):
    L=sorted([v for v in out if f(v)],key=lambda v:-v['score'])[:n]; json.dump([str(v['id']) for v in L],open(name,'w')); print(name,len(L))
E=lambda v:v['continent'] in('Europe',)
A=lambda v:'Asia' in (v['continent'] or '')
grp(lambda v:not E(v) and not A(v) and v['continent']!='Americas',200,'g_afr.json')
grp(lambda v:v['continent']=='Americas',192,'g_am.json')
grp(lambda v:A(v) and re.search(r'Painting|Textile|Print|Clothing',v['classification'] or ''),432,'g_asia2d.json')
grp(lambda v:A(v) and not re.search(r'Painting|Textile|Print|Clothing',v['classification'] or '') and v['onview'],240,'g_asia3d.json')
grp(E,288,'g_eu.json')
