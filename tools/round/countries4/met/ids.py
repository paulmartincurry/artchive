import json,urllib.request,urllib.parse,time
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
R={}
for c in ['Vietnam','Thailand','Sri Lanka','Philippines','Burma','Myanmar','Laos','Malaysia','Chile','Argentina','Ecuador','Bolivia','Venezuela','Cuba','Uruguay','Puerto Rico','Paraguay','Bangladesh','Mongolia','Taiwan']:
    ids=[];off=0
    while True:
        u='https://collectionapi.metmuseum.org/public/collection/v1.1/search?'+urllib.parse.urlencode({'geoLocation':c,'hasImages':'true','isPublicDomain':'true','q':'*','limit':100,'offset':off})
        try: j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
        except Exception as e: print(c,'err',e); time.sleep(10); continue
        ids+=j.get('objectIDs') or []; off+=100
        if off>=j['total'] or off>=600: break
        time.sleep(1)
    R[c]=ids; print(c,j['total'],len(ids),flush=True); time.sleep(1)
json.dump(R,open('ids.json','w'))
