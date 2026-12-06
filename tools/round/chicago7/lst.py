import json,re,sys
r=json.load(open('rank.json')); P={x['id']:x for x in json.load(open('cand.json'))}
s=open('/home/claude/artchive/data/works.js',encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; D=json.loads(s[a0:b0])
def nw(t): return set(w for w in re.findall(r'[a-z]{4,}',t.lower()) if w not in {'with','from','series','plate','portrait','after','about','their','this'})
idx=[(nw(w['title']),(w.get('artist') or '').lower()) for w in D if w['itemType']=='art']
def on(x):
  m=x.get('main_reference_number','')
  if 'artic.edu/artworks/%d'%x['id'] in s or (m and re.search(r'[" (]'+re.escape(m)+r'[")]',s)): return 'ON'
  sn=(x.get('artist_title') or '').split()[-1:] ; sn=sn[0].lower() if sn else ''
  T=nw(x.get('title',''))
  if sn and len(sn)>3 and T:
    for tw,ar in idx:
      if sn in ar and len(T&tw)>=max(1,min(2,len(T))): return 'T?'
  return '  '
a,b=int(sys.argv[1]),int(sys.argv[2])
for k in range(a,b):
  x=P[r[k]]; print(k,x['id'],on(x),x.get('title','')[:58],'|',(x.get('artist_title') or '')[:26],'|',(x.get('date_display') or '')[:24])
