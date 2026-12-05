import json,os,time,urllib.request,concurrent.futures as cf
L=json.load(open('list.json')); os.makedirs('th',exist_ok=True)
def f(i):
    fn=f'th/{i}.jpg'
    if os.path.exists(fn): return
    u=[x for x in L[i]['image_url'] if '_150px' in x]
    if not u: return
    u=u[0].split('#')[0]
    for t in range(4):
        try: d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=30).read(); open(fn,'wb').write(d); time.sleep(0.3); return
        except Exception as e:
            time.sleep(10*(t+1))
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(f,range(len(L))))
print('done',len(os.listdir('th')))
