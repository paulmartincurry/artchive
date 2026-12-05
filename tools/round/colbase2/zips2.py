import json,urllib.request,os,time,re,zipfile,io
p=json.load(open('pool.json')); fin=json.load(open('fin.json')); fin=[fin[i] for i in json.load(open('pk.json'))]; os.makedirs('full',exist_ok=True)
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
for k in fin:
    f=f'full/{k}.jpg'
    if os.path.exists(f): continue
    m=re.search(r'/media/([^/]+)/([^/]+)/image/slideshow_s/(.+)$',p[k]['thumb']); inst,ref,fn=m.groups()
    u=f'https://colbase.nich.go.jp/media/{inst}/{ref}/zip/{inst}_{ref}.zip'
    for a in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read(); z=zipfile.ZipFile(io.BytesIO(b))
            names=[n for n in z.namelist() if n.lower().endswith(('.jpg','.jpeg','.png','.tif'))]
            pick=fn if fn in names else names[0]
            open(f,'wb').write(z.read(pick)); print(k,len(b)//1024,len(names),pick==fn,flush=True); break
        except Exception as e: print('ERR',k,e,flush=True); time.sleep(6)
    time.sleep(1.0)
print('DONE',len(os.listdir('full')))
