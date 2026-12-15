import json,urllib.request,time
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)','Content-Type':'application/json'}
P=['Andorra','Antigua','Belize','Brunei','Burundi','Cape Verde','Central African Republic','Comoros','Djibouti','Dominica','Equatorial Guinea','Eritrea','Swaziland','Eswatini','Gambia','Grenada','Guinea-Bissau','Kuwait','Lesotho','Libya','Liechtenstein','Maldives','Marshall Islands','Mauritania','Mauritius','Namibia','Nauru','Palau','Qatar','Saint Kitts','Saint Lucia','Saint Vincent','San Marino','São Tomé','Seychelles','Singapore','East Timor','Timor','Togo','Tuvalu','United Arab Emirates','Bahamas','Botswana','Iceland','Kiribati','Malawi','Micronesia','Monaco','Montenegro','Oman','Rwanda','South Sudan','Tonga','Vanuatu','Chad','Madagascar','Mozambique','Nicaragua','Samoa']
out={}
for p in P:
    body={'query':{'bool':{'must':[{'match_phrase':{'place_of_origin':p}},{'term':{'is_public_domain':True}},{'exists':{'field':'image_id'}}]}},'limit':100,'fields':['id','title','place_of_origin','date_display','artist_display','medium_display','image_id','classification_title']}
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.artic.edu/api/v1/artworks/search',data=json.dumps(body).encode(),headers=UA),timeout=40))
        out[p]=r['data'];print(p,r['pagination']['total'],flush=True)
    except Exception as e: print(p,'ERR',e,flush=True)
    time.sleep(1)
json.dump(out,open('aic.json','w'))
