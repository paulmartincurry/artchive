import json,re,collections
R=json.load(open('nmaahc.json'))
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
site={m.lower() for w in d for m in re.findall(r'nmaahc_[\w.]+',(w.get('auditNote') or '')+(w.get('sourceUrl') or ''))}
EXC=re.compile(r'financial|tax|bill|letter|document|envelope|money|currency|badge|pamphlet|newspaper|book|program|ticket|receipt|certificate|button|record|card, trade|shackle|manacle|whip|leg iron|token|check|deed|ledger|clipping|stereograph|insignia|medal|pin\b',re.I)
BAD=re.compile(r'lynch|minstrel|blackface|darkey|darkie|coon|sambo|pickaninny|mammy|nigger|golliwog|skull|bone|hair',re.I)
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
  if BAD.search(t+' '+notes[:3000]): why['bad']+=1; continue
  lab=' '.join(n['content'] for n in ft.get('notes',[]) if n['label'] in ('Description','Summary'))
  P.append({'k':i,'id':dn.get('record_ID'),'t':t,'ty':types,'dl':dl,'img':mm[0]['content'],'lab':len(lab),
    'nm':' | '.join(n['label']+': '+n['content'] for n in ft.get('name',[]))[:140]})
print(why,len(P)); print(collections.Counter(p['ty'][:40] for p in P).most_common(30))
json.dump(P,open('pool1.json','w'),ensure_ascii=False)
