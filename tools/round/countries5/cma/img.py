import json,urllib.request,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
sel=json.load(open('sel.json'))
for rnd in range(3):
    for i,o in enumerate(sel):
        p=f'img/{i:03d}.jpg'
        if os.path.exists(p): continue
        try:
            b=urllib.request.urlopen(urllib.request.Request(o['images']['web']['url'],headers=UA),timeout=25).read(); open(p,'wb').write(b)
        except Exception as e: print('err',i,e,flush=True)
        time.sleep(0.3)
print('CDONE',len(os.listdir('img')))
