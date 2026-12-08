import json,re,collections
R=json.load(open('raw.json'))
s=open('/home/claude/artchive/data/works.js',encoding='utf8').read(); W=json.loads(s[s.index('['):s.rindex(']')+1])
blob=' '.join((w.get('sourceUrl','')+' '+w.get('auditNote','')) for w in W if w['itemType']=='art')
accs=set(re.findall(r'(\d{4}\.[\d.a-z]+)',blob)); accs|={x.rstrip('.') for x in accs}; accs|={m.group(0) for m in (re.match(r'\d{4}\.\d+',x) for x in list(accs)) if m}
cand=[]
for r in R:
    a=r['accession_number']; par=re.match(r'\d{4}\.\d+',a); par=par.group(0) if par else a
    if a in accs or par in accs: continue
    if (r.get('creation_date_latest') or 9999)>1930: continue
    d=(r.get('description') or '')+(r.get('did_you_know') or '')
    if len(re.sub('<[^>]+>','',d))<150: continue
    if not (r.get('images') or {}).get('web'): continue
    if re.search(r'coin|reliquar|skull|bone|mummy|human hair|coffin',(r['title']+' '+(r.get('technique') or '')).lower()) and r['type']!='Painting': continue
    cand.append(r)
print(len(cand)); print(collections.Counter(r['type'] for r in cand).most_common(40)); print(collections.Counter(r['department'] for r in cand).most_common())
json.dump(cand,open('cand.json','w'))
