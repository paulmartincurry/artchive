import json,re,collections
R=json.load(open('ch.json'))
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
site=set()
for w in d:
  for f in ('sourceUrl','noteSource','auditNote','imageUrl'):
    v=(w.get(f) or '').lower()
    site.update(re.findall(r'chndm[-_ ][a-z0-9_\-\.]+',v)); site.update(re.findall(r'collection\.cooperhewitt\.org/objects/(\d+)',v))
    site.update(re.findall(r'\b(\d{4}-\d+-\d+[a-z,\-]*)',v))
P=[];why=collections.Counter()
for i,x in enumerate(R):
  c=x['content']; ft=c.get('freetext',{}); dn=c['descriptiveNonRepeating']
  mm=dn.get('online_media',{}).get('media',[])
  if not mm or mm[0].get('usage',{}).get('access')!='CC0': why['cc0']+=1; continue
  acc=' '.join(t['content'] for t in ft.get('identifier',[]) if 'umber' in t.get('label','') or 'ID' in t.get('label',''))
  if acc.lower() in site or dn.get('record_ID','').lower() in site: why['site']+=1; continue
  dl=' '.join(t['content'] for t in ft.get('date',[]))
  ys=[int(y) for y in re.findall(r'(?<!\d)(1\d{3})(?!\d)',dl)]
  if not ys: why['nodate']+=1; continue
  if max(ys)>1930 or max(ys)-min(ys)>60: why['late']+=1; continue
  types=[t['content'] for t in ft.get('objectType',[])]
  t=dn['title']['content']
  desc=' '.join(n['content'] for n in ft.get('notes',[]) if n['label']=='Description')
  if re.search(r'advertis|trade card|catalog|label for|packag|calendar',t+' '+desc,re.I): why['ad']+=1; continue
  if re.search(r'skull|bone|human hair|mourning hair',t,re.I) : why['bad']+=1; continue
  P.append({'k':i,'id':dn.get('record_ID'),'t':t,'ty':types[:3],'dl':dl,'acc':acc,'img':mm[0]['content'],'lab':len(desc),'nm':' | '.join(n['content'] for n in ft.get('name',[]))[:120]})
print(why,len(P)); print(collections.Counter(p['ty'][0] if p['ty'] else '' for p in P).most_common(15)); print(sum(1 for p in P if p['lab']>300))
json.dump(P,open('pool1.json','w'),ensure_ascii=False)
