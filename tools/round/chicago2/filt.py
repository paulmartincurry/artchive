import json,re,collections
R=json.load(open('raw.json'))
s=open('/home/claude/artchive/data/works.js').read(); W=json.loads(s[s.index('['):s.rindex(']')+1])
have=set()
for w in W:
  u=w.get('sourceUrl') or ''
  m=re.search(r'artic\.edu/artworks/(\d+)',u)
  if m: have.add(m.group(1))
  for k in ('imageUrl','highResUrl'):
    m=re.search(r'artic\.edu/iiif/2/([0-9a-f-]{36})',w.get(k) or '')
    if m: have.add(m.group(1))
rem=json.load(open('/home/claude/artchive/data/removed.json'))
for w in rem:
  m=re.search(r'artic\.edu/artworks/(\d+)',w.get('sourceUrl') or '')
  if m: have.add(m.group(1))
c=collections.Counter();P=[]
BAD=r'\b(after|follower|school of|circle of|imitator|copy|manner of|style of)\b'
for r in R:
  if str(r['id']) in have or r['image_id'] in have: c['have']+=1;continue
  if re.search(BAD,(r.get('artist_display') or '').split('\n')[0],re.I): c['qual']+=1;continue
  if (r.get('date_end') or 9999)>1930: c['late']+=1;continue
  P.append(r)
print(c,len(P)); print(collections.Counter(p['artwork_type_title'] for p in P)); print(collections.Counter(p['department_title'] for p in P))
json.dump(P,open('pool.json','w'))
