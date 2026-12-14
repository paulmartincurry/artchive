import json,urllib.request,urllib.parse,time
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
R={}
for c in ['South Africa','Kenya','Tanzania','Uganda','Zimbabwe','Senegal','Burkina Faso','Gabon','Republic of the Congo','Sierra Leone','Angola','Ghana','Sudan','Cameroon','Côte d\'Ivoire','Mali','Guinea','Liberia','Madagascar','Mozambique','Zambia','Namibia','Benin','Togo','Guinea-Bissau','Equatorial Guinea','Somalia','Rwanda','Burundi','Malawi','Botswana','Niger','Chad','Mauritania','Tunisia','Algeria','Morocco','Libya','Lebanon','Israel','Palestine','Yemen','Jordan','Saudi Arabia','Oman','Kuwait','Bahrain','United Arab Emirates','Democratic Republic of the Congo']:
    ids=[];off=0
    while True:
        u='https://collectionapi.metmuseum.org/public/collection/v1.1/search?'+urllib.parse.urlencode({'geoLocation':c,'hasImages':'true','isPublicDomain':'true','q':'*','limit':100,'offset':off})
        try: j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
        except Exception as e: print(c,'err',e); time.sleep(10); continue
        ids+=j.get('objectIDs') or []; off+=100
        if off>=j['total'] or off>=400: break
        time.sleep(1)
    R[c]=ids; print(c,j['total'],len(ids),flush=True); time.sleep(1)
json.dump(R,open('ids.json','w'))
