import json,sys,re
r=json.load(open('rank.json')); P={x['id']:x for x in json.load(open('cand.json'))}
for a in sys.argv[1:]:
  x=P[r[int(a)]]
  print(a,x['id'],x['main_reference_number'],'|',x['title'][:60],'|',x['date_display'],'|',(x['artist_display'] or '').replace('\n',' ')[:60],'|',x['artwork_type_title'][:10],'| d',len(x['description'] or ''))
