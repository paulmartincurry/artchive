import json,sys
ids=json.load(open('ids.json')); C={v['id']:v for v in json.load(open('/home/claude/r102/cand.json'))}
a,b=int(sys.argv[1]),int(sys.argv[2])
for k,i in enumerate(ids[a:b],a):
  v=C[i]; t=' '.join((v.get('text') or '').split())
  print(f"## {k} {i} | {v['title'][:70]} | {(v['artist'] or '')[:50]} | {v['dated']} | {v.get('medium','')[:50]} | {v.get('country')}")
  print(t[:650]); print()
