import json,os,time,urllib.request
P=[p for p in json.load(open('picks.json')) if p['k']!=151]
os.makedirs('rec',exist_ok=True)
for p in P:
  fn='rec/%s.json'%p['id'].rstrip('/').rsplit('/',1)[1]
  if os.path.exists(fn): continue
  for t in range(4):
    try: d=urllib.request.urlopen(urllib.request.Request(p['id']+'?fo=json',headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=60).read(); open(fn,'wb').write(d); break
    except Exception as e: print('err',e); time.sleep(30)
  time.sleep(6)
print('ok')
