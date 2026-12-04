import json,re,collections
R=json.load(open('raw.json'))
s=open('/home/claude/artchive/data/works.js').read(); W=json.loads(s[s.index('['):s.rindex(']')+1])
have={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in W if 'clevelandart' in (w.get('sourceUrl') or '')}
have|={w.get('sourceUrl','') for w in W}
P=[];c=collections.Counter()
for r in R:
    if r['accession_number'] in have or r['url'] in have: c['have']+=1; continue
    if (r.get('creation_date_latest') or 9999)>1930: c['late']+=1; continue
    cr=' '.join(x.get('description','') for x in r['creators'] or [])
    if re.search(r'\b(after|follower|school of|circle of|imitator|copy)\b',cr,re.I): c['qual']+=1; continue
    im=(r.get('images') or {}); w=(im.get('web') or {}).get('url')
    if not w: c['noimg']+=1; continue
    P.append(dict(id=r['id'],acc=r['accession_number'],title=r['title'],type=r['type'],dept=r['department'],culture=' '.join(r.get('culture') or []),date=r['creation_date'],y0=r['creation_date_earliest'],y1=r['creation_date_latest'],
      tech=r.get('technique') or '',meas=r.get('measurements') or '',web=w,print=(im.get('print') or {}).get('url'),url=r['url'],loc=r.get('current_location'),prov=r.get('provenance') or [],creators=r['creators'] or [],
      desc=r.get('description') or '',dyk=r.get('did_you_know') or '',W=int((im.get('web') or {}).get('width') or 0),H=int((im.get('web') or {}).get('height') or 0)))
print(c,len(P)); print(collections.Counter(p['type'] for p in P)); print(collections.Counter(p['dept'] for p in P).most_common(15))
json.dump(P,open('pool.json','w'))
