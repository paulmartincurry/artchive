import json,re,collections
P=json.load(open('pool.json'))
s=open('/home/claude/artchive/data/works.js').read();W=json.loads(s[s.index('['):s.rindex(']')+1])
have=set()
for w in W:
    u=w.get('sourceUrl') or ''
    m=re.search(r'artsmia\.org/art/(\d+)',u)
    if m: have.add(m.group(1))
    for k in ('imageUrl','highResUrl'):
        m=re.search(r'artsmia\.org/(?:\d+/|full/)?(\d+)\.jpg',w.get(k) or '')
        if m: have.add(m.group(1))
c=collections.Counter();out=[]
def year(d):
    ys=[int(y) for y in re.findall(r'(?<!\d)(1\d{3}|[5-9]\d{2})(?!\d)',d or '')]
    if re.search(r'(\d\d)(th|st|nd|rd) century',d or ''):
        cs=[int(x) for x in re.findall(r'(\d\d)(?:th|st|nd|rd) century',d)]; ys+= [c_*100 for c_ in cs]
    return max(ys) if ys else None
for k,r in P.items():
    if k in have: c['have']+=1; continue
    y=year(r.get('dated'))
    if not y or y>1930: c['date']+=1; continue
    a=r.get('artist') or ''
    if re.search(r'\b(after|follower|school of|circle of|imitator|copy|manner of)\b',a,re.I): c['qual']+=1; continue
    if len(re.sub(r'<[^>]+>','',r.get('text') or ''))<150: c['text']+=1; continue
    out.append(r)
print(c,len(out)); print(collections.Counter(r['classification'] for r in out).most_common(15)); print(collections.Counter(r['department'] for r in out).most_common(10))
json.dump(out,open('cand.json','w'))
