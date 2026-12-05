import json,os,time,urllib.request,sys
L=json.load(open('list.json')); r=json.load(open('rank.json'))
o=sorted(r,key=lambda k:-r[k])[:int(sys.argv[1])]
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
for k in o:
    f=f'det/{k}.html'
    if os.path.exists(f): continue
    v=L[k]
    for t in range(3):
        try:
            h=urllib.request.urlopen(urllib.request.Request(f"https://digitalarchive.npm.gov.tw/opendata/Pub/DetailEng/{v['cid']}?dep={v['dep']}&mode=full",headers=UA),timeout=60).read().decode('utf8','replace'); open(f,'w').write(h); break
        except Exception: time.sleep(5)
    time.sleep(0.5)
print('done')
