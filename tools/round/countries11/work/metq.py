import json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def get(u):
    for t in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e: time.sleep(3)
    return {}
T=['Cyrene','Leptis Magna','Libya','Tripoli','Andorra','Antigua','Belize','British Honduras','Brunei','Burundi','Cape Verde','Ubangi','Comoros','Djibouti','Dominica','Fernando Po','Eritrea','Swazi','Gambia','Grenada','Bissagos','Bidjogo','Kuwait','Failaka','Lesotho','Basuto','Liechtenstein','Maldives','Marshall Islands','Mauritania','Mauritius','Namibia','Herero','Nauru','Palau','Qatar','Saint Kitts','St. Kitts','Saint Lucia','St. Lucia','St. Vincent','San Marino','Seychelles','Singapore','Timor','Togo','Tuvalu','Ellice','Sharjah','Abu Dhabi','Iceland','Monaco','Oman','Bahamas','Tonga','Vanuatu','New Hebrides','Malawi','Rwanda','Botswana']
os.makedirs('mo',exist_ok=True);res={}
for t in T:
    r=get('https://collectionapi.metmuseum.org/public/collection/v1.1/search?'+urllib.parse.urlencode({'q':t,'hasImages':'true','limit':60}))
    ids=r.get('objectIDs') or [];keep=[]
    for i in ids[:60]:
        f='mo/%s.json'%i
        if not os.path.exists(f):
            d=get('https://collectionapi.metmuseum.org/public/collection/v1/objects/%s'%i);json.dump(d,open(f,'w'));time.sleep(.15)
        d=json.load(open(f))
        if d.get('isPublicDomain') and d.get('primaryImageSmall'): keep.append(i)
    res[t]=keep;print(t,r.get('total'),len(keep),flush=True)
json.dump(res,open('metq.json','w'))
print('DONE')
