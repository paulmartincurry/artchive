import json,os,urllib.request,concurrent.futures as cf,time
P=json.load(open('pool1.json'))
def f(p):
    fn=f"th/{p['k']}.jpg"
    if os.path.exists(fn): return
    u=p['img']+('&' if '?' in p['img'] else '?')+'max=220'
    for t in range(3):
        try: open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=40).read()); return
        except Exception: time.sleep(2)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(f,P))
print('done',len(os.listdir('th')))
