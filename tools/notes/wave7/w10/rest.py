from lab import A
import json,os,sys,re
lo={w['id']:w for w in A if w['id'].startswith('VAULT') and not w.get('note')}
done=set(json.load(open('/home/claude/w8/done.json')))
cen='/home/claude/w8/cen/src'; rows=[]
for i,w in lo.items():
  mp=f'{cen}/{i}.m.txt'
  if i in done or not os.path.exists(mp) or os.path.getsize(mp)<=150: continue
  rows.append((w.get('taste',0),i,w))
rows.sort(reverse=True)
a,b=int(sys.argv[1]),int(sys.argv[2])
print(len(rows))
for t,i,w in rows[a:b]:
  h=re.search(r'//([^/]+)',w.get('sourceUrl','')); 
  print('\n###',i,'|',w['title'][:70],'|',w['artist'],'|',w.get('date'),'|',h.group(1) if h else '')
  print(open(f'{cen}/{i}.m.txt').read()[:800].replace('\n',' '))
