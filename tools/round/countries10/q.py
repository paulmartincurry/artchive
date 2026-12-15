import json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def get(u):
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e:
            if getattr(e,'code',0)==404: return None
            time.sleep(10)
P=['Togo','Namibia','Libya','Montenegro','Guyana','Martinique','Oman','Malawi','Iceland','Paraguay','Bahamas','Central African Republic','Saudi Arabia','Senegal','Rwanda','Chad','Trinidad','Moldova','Macedonia','Bosnia','Barbados','Greenland','Kazakhstan','Samoa','El Salvador','Nicaragua','Zambia','Botswana','Lesotho','Eswatini','Swaziland','Mauritania','Gambia','Guinea-Bissau','Equatorial Guinea','Djibouti','Eritrea','Burundi','Mauritius','Suriname','Belize','Honduras','Brunei','Qatar','Bahrain','Kuwait','United Arab Emirates','Jordan','Tajikistan','Cyrenaica','Tripolitania']
S={}
for p in P:
    ids=[];off=0
    while True:
        d=get('https://collectionapi.metmuseum.org/public/collection/v1.1/search?'+urllib.parse.urlencode({'geoLocation':p,'hasImages':'true','q':'*','limit':100,'offset':off}))
        if not d or not d.get('objectIDs'): break
        ids+=d['objectIDs'];off+=100
        if off>=min(d['total'],400): break
        time.sleep(1)
    S[p]=ids;print(p,len(ids),flush=True);time.sleep(1)
json.dump(S,open('s.json','w'))
