import json,re,collections
R=json.load(open('nmah.json'))
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
site=set()
for w in d:
  for f in ('sourceUrl','noteSource','auditNote'):
    v=w.get(f) or ''
    for m in re.findall(r'nmah_\d+|edanmdm[:%3A]+([a-z_0-9.\-]+)',v): site.add(m.lower())
    for m in re.findall(r'americanhistory\.si\.edu/collections/(?:search/object|nmah)_?/?(\w+)',v): site.add(m.lower())
EXC=re.compile(r'patent model|pharmac|prescription|geometric|clipping|bottle|jar|spoon|flatware|medal|pistol|revolver|sword|rifle|musket|model|stamp|coin|token|button|tool|instrument|label|newspaper|ticket|card, trade|trade card|certificate|letter|document|manuscript|book|pamphlet|sheet \(paper\)|envelope|negative|stereograph|lantern|daguerreotype case|frame',re.I)
BAD=re.compile(r'muhammad|prophet|skull|bone|human hair|scalp|lynch|minstrel|blackface|darkey|darkie|coon|sambo|pickaninny|mammy|savage|jap\b|nigger|chink|gollywog|golliwog|darktown',re.I)
why=collections.Counter();P=[]
for i,x in enumerate(R):
  c=x['content']; ft=c.get('freetext',{}); dn=c['descriptiveNonRepeating']
  types=' ; '.join(t['content'] for t in ft.get('objectType',[])).lower()
  if not types or EXC.search(types): why['type']+=1; continue
  mm=dn.get('online_media',{}).get('media',[])
  if not mm or mm[0].get('usage',{}).get('access')!='CC0': why['cc0']+=1; continue
  if dn.get('record_ID','').lower() in site: why['site']+=1; continue
  dl=' '.join(t['content'] for t in ft.get('date',[]))
  ys=[int(y) for y in re.findall(r'\b(1[0-9]{3})\b',dl)]
  if not ys: why['nodate']+=1; continue
  if max(ys)>1930: why['late']+=1; continue
  t=dn['title']['content']; notes=' '.join(n['content'] for n in ft.get('notes',[]))
  if BAD.search(t+' '+notes[:4000]): why['bad']+=1; continue
  sets=' ; '.join(n['content'] for n in ft.get('setName',[]))
  if re.search(r'advertis|trade catalog|campaign|political',sets+' '+t,re.I): why['ad']+=1; continue
  lab=' '.join(n['content'] for n in ft.get('notes',[]) if n['label']=='Description')
  P.append({'k':i,'id':dn.get('record_ID'),'t':t,'ty':types,'dl':dl,'img':mm[0]['content'],'lab':len(lab),
    'nm':' | '.join(n['label']+': '+n['content'] for n in ft.get('name',[]))[:140],'sets':sets[:120]})
print(why,len(P))
print(collections.Counter(p['ty'] for p in P).most_common(60))
json.dump(P,open('pool1.json','w'),ensure_ascii=False)
