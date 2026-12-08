import json,re,sys
o=json.load(open('order.json')); c={str(x['id']):x for x in json.load(open('cand.json'))}
site=open('/home/claude/artchive/data/works.js').read()
used=set(re.findall(r'collections\.artsmia\.org/art/(\d+)',site))
seen=set(o[:int(sys.argv[1])])
for i in range(int(sys.argv[1]),int(sys.argv[2])):
  k=o[i]; x=c[k]
  if k in used or k in seen: seen.add(k); continue
  seen.add(k)
  print(i,k,'|',x['title'][:60],'|',(x['artist'] or '')[:40],'|',x['dated'],'|',len(x.get('text') or ''))
