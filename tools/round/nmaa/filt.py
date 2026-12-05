import json,re
R=json.load(open('nmaa.json'))
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
site=set(); 
for w in d:
  for f in ('sourceUrl','noteSource','auditNote'):
    v=w.get(f) or ''
    for m in re.findall(r'(?:F|S|FSC|LTS|RLS)[\d.]{6,}[a-z0-9.\-]*',v): site.add(m.lower())
    for m in re.findall(r'edanmdm[:%3A]+([a-z_0-9.\-]+)',v): site.add(m.lower())
TY={'Painting','Print','Drawing','Costume and Textile','Calligraphy','Album','Manuscript','Sculpture','Vessel','Furniture and Furnishing','Mirror','Container','Collage','Book'}
DEAL=re.compile(r'kapoor|latchford|art of the past|nancy wiener|doris wiener|symes|becchina|hecht|aboutaam|phoenix ancient|tchacos|koh ker|repatriat|returned to|deaccession',re.I)
BAD=re.compile(r'muhammad|prophet|mi.raj|skull|bone|kapala|relic|thangka|mandala',re.I)
P=[];why={}
for i,x in enumerate(R):
  c=x['content']; ft=c.get('freetext',{}); dn=c['descriptiveNonRepeating']
  types={t['content'] for t in ft.get('objectType',[])}
  if not types&TY: why['type']=why.get('type',0)+1; continue
  mm=dn.get('online_media',{}).get('media',[])
  if not mm or mm[0].get('usage',{}).get('access')!='CC0': why['cc0']=why.get('cc0',0)+1; continue
  acc=' '.join(t['content'] for t in ft.get('identifier',[]) if 'umber' in t.get('label',''))
  if acc.lower() in site or dn.get('record_ID','').lower() in site: why['site']=why.get('site',0)+1; continue
  dl=' '.join(t['content'] for t in ft.get('date',[]) if t['label']=='Date')
  ys=[int(y) for y in re.findall(r'\b(\d{3,4})\b',dl)]
  if re.search(r'20th|21st|19th-20th|19th–20th|century',dl) and not ys: 
    if re.search(r'20th|21st',dl): why['20c']=why.get('20c',0)+1; continue
  if ys and max(ys)>1930: why['late']=why.get('late',0)+1; continue
  if not dl: why['nodate']=why.get('nodate',0)+1; continue
  t=dn['title']['content']; notes=' '.join(n['content'] for n in ft.get('notes',[]))
  if DEAL.search(notes): why['deal']=why.get('deal',0)+1; continue
  if BAD.search(t+' '+notes[:3000]): why['bad']=why.get('bad',0)+1; continue
  lab=' '.join(n['content'] for n in ft.get('notes',[]) if n['label'] not in ('Provenance','Object Status','Collection','Previous custodian or owner'))
  P.append({'k':i,'id':dn.get('record_ID'),'t':t,'ty':sorted(types&TY),'dl':dl,'acc':acc,'img':mm[0]['content'],'lab':len(lab),'cult':' '.join(t['content'] for t in ft.get('place',[]))[:60],
    'nm':' | '.join(n['content'] for n in ft.get('name',[]))[:120]})
print(why,len(P))
import collections; print(collections.Counter(p['ty'][0] for p in P)); print(sum(1 for p in P if p['lab']>150))
json.dump(P,open('pool1.json','w'),ensure_ascii=False)
