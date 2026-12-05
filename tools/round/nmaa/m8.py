import json,os,urllib.request,concurrent.futures as cf,time
P={p['k']:p for p in json.load(open('pool1.json'))}; S=json.load(open('picks.json'))
def f(k):
    fn=f"m800/{k}.jpg"
    if os.path.exists(fn): return
    u=P[k]['img']+'&max=800'
    for t in range(3):
        try: open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=60).read()); return
        except Exception: time.sleep(3)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(f,S))
print(len(os.listdir('m800')))
