import json,os,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def get(u,p,tries=6):
    if os.path.exists(p) and os.path.getsize(p)>3000: return True
    for i in range(tries):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
            if len(d)>3000: open(p,'wb').write(d); return True
        except Exception as e:
            print('ERR',p,str(e)[:80],flush=True); time.sleep(15+10*i)
    return False
rc=json.load(open('rkcrop.json'));ri=json.load(open('rkinfo.json'))
for k,c in rc.items():
    size='1000,' if ri[k]['cw']>1000 else 'max'
    get(f"{ri[k]['base']}/pct:{','.join(str(x) for x in c)}/{size}/0/default.jpg",f'im/rk_{k}.jpg')
for a in ['2010.202','2010.203','2010.208','2022.340']:
    get(f'https://openaccess-cdn.clevelandart.org/{a}/{a}_web.jpg',f'im/cma_{a}.jpg')
get('https://www.artic.edu/iiif/2/0ae41fa4-8cd7-257e-fad5-40b013c5db28/full/843,/0/default.jpg','im/aic_271708.jpg')
get('https://images.metmuseum.org/CRDImages/mi/web-large/midp89.4.807.jpg','im/met_501419.jpg')
p=json.load(open('picks.json'))
for i,t in enumerate(p):
    f=t[5:]
    ok=get('https://commons.wikimedia.org/w/thumb.php?f='+urllib.parse.quote(f)+'&w=1000',f'im/c_{i:02d}.jpg')
    print(i,ok,flush=True); time.sleep(2)
print('DONE',flush=True)
