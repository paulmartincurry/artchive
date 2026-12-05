import json,os,urllib.request,concurrent.futures as cf
P=json.load(open('pool1.json'))
def f(i):
    p=P[i]; fn=f'th/{i}.jpg'
    if os.path.exists(fn): return
    u=p['img'].replace('full/full','full/!200,200')
    for t in range(3):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=30).read(); open(fn,'wb').write(d); return
        except Exception as e: pass
with cf.ThreadPoolExecutor(6) as ex: list(ex.map(f,range(len(P))))
print('done',len(os.listdir('th')))
