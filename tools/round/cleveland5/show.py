import json,sys,re
PP={p['id']:p for p in json.load(open('/home/claude/r103/pool.json'))}
ids=json.load(open('pickids.json'))
for k,i in enumerate(ids[int(sys.argv[1]):int(sys.argv[2])],int(sys.argv[1])):
  p=PP[i]; t=lambda s:' '.join(re.sub(r'<.*?>','',s or '').split())
  print(f"## {k} {i} {p['acc']} | {p['title'][:70]} | {p['culture'][:45]} | {p['date']} | {(p['tech'] or '')[:50]} | {p['type']}")
  print('D:',t(p['desc'])[:600]); 
  if p.get('dyk'): print('K:',t(p['dyk'])[:250])
  print()
