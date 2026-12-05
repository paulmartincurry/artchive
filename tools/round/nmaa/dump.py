import json,re
R=json.load(open('nmaa.json')); S=json.load(open('picks.json'))
for j,k in enumerate(S):
  c=R[k]['content']; ft=c['freetext']; dn=c['descriptiveNonRepeating']
  g=lambda f,l=None:' | '.join(x['content'] for x in ft.get(f,[]) if l is None or x['label']==l)
  nm=' | '.join(f"{x['label']}:{x['content']}" for x in ft.get('name',[]))
  print(j,k,'#',re.sub('<.*?>','',dn['title']['content'])[:70],'#',g('date'),'#',nm[:110],'#',g('place')[:50],'#',g('physicalDescription','Medium')[:50])
