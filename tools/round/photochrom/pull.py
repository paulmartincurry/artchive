import json,time,urllib.request,os
out=json.load(open('list.json')) if os.path.exists('list.json') else []
seen={r['id'] for r in out}
p=len(out)//150+1
while True:
  u=f'https://www.loc.gov/collections/photochrom-prints/?fo=json&c=150&sp={p}'
  for t in range(5):
    try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=90)); break
    except Exception as e: print('err',p,e); time.sleep(30)
  else: break
  for r in d['results']:
    if r['id'] not in seen: out.append({k:r.get(k) for k in ('id','title','date','image_url','location','subject','description','partof','original_format')}); seen.add(r['id'])
  json.dump(out,open('list.json','w')); print(p,len(out),flush=True)
  if not d['pagination'].get('next'): break
  p+=1; time.sleep(8)
