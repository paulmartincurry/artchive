import json,urllib.request,urllib.parse,time
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
L=json.load(open('picks2.json')); out={}
idx=[1,4,6,8,10,16,17,18,20,21,23,24,26,33,34,35]
for i in idx:
    t=L[i][1]
    for k in range(12):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',titles=t,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=960)),headers=UA),timeout=60))
            ii=list(r['query']['pages'].values())[0]['imageinfo'][0]
            em=ii.get('extmetadata',{})
            out[i]={'title':t,'url':ii['url'].split('?')[0],'thumb':ii['thumburl'].split('?')[0],'w':ii['width'],'h':ii['height'],'desc':ii['descriptionurl'],'lic':em.get('LicenseShortName',{}).get('value'),'artist':em.get('Artist',{}).get('value')}
            print(i,out[i]['w'],out[i]['h'],out[i]['lic'],flush=True); break
        except Exception as e: time.sleep(20+10*k)
    json.dump(out,open('ii2.json','w'),ensure_ascii=False,indent=1); time.sleep(5)
print('DONE',flush=True)
