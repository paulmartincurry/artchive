import json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
t=open('/home/claude/artchive/data/works.js').read();W=json.loads(t[t.index('['):t.rindex(']')+1])
have={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in W if 'artsmia' in (w.get('sourceUrl') or '')}
print('have',len(have))
out=[];seen=set()
C=['Haiti','Jamaica','Cuba','Dominican Republic','Puerto Rico','Trinidad and Tobago','Trinidad','Bahamas','Barbados','Martinique','Guadeloupe','Suriname','Guyana','French Guiana',
'Kazakhstan','Uzbekistan','Kyrgyzstan','Tajikistan','Turkmenistan','Afghanistan',
'Fiji','Samoa','Tonga','Vanuatu','Solomon Islands','New Caledonia','Cook Islands','Micronesia','Palau','Kiribati','Marshall Islands','Marquesas Islands','French Polynesia','Tahiti','Easter Island','Hawaii','New Zealand','Admiralty Islands','New Ireland','New Britain','Caroline Islands','Austral Islands',
'Iceland','Belarus','Georgia','Croatia','Serbia','Lithuania','Slovenia','Latvia','Estonia','North Macedonia','Macedonia','Bosnia and Herzegovina','Bosnia','Montenegro','Moldova','Armenia','Malta','Cyprus','Luxembourg','Yugoslavia','Romania','Slovakia','Finland','Norway',
'Saudi Arabia','Oman','Jordan','Libya','Kuwait','Qatar','United Arab Emirates','Bahrain','Lebanon','Israel','Palestine',
'Zambia','Rwanda','Chad','Nicaragua','Malawi','Honduras','El Salvador','Paraguay','Bhutan','Malaysia','Namibia','Botswana','Togo','Guinea-Bissau','Equatorial Guinea','Central African Republic','Republic of the Congo','Congo','Burundi','Eritrea','Djibouti','Lesotho','Swaziland','Eswatini','Gambia','Brunei','East Timor','Timor','Singapore','Belize','Guatemala','Costa Rica','Panama','Ecuador','Venezuela','Uruguay','Chile','Dominica','Greenland']
for c in C:
    u='https://search.artsmia.org/'+urllib.parse.quote(f'country:"{c}" rights_type:"Public Domain" image:valid')+'?size=200'
    try: h=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())['hits']['hits']
    except Exception as e: print(c,'ERR',e); continue
    n=0
    for x in h:
        s=x['_source']
        if s['id'] in seen or str(s['id']) in have or s.get('restricted') or min(s.get('image_width') or 0,s.get('image_height') or 0)<700: continue
        seen.add(s['id']); s['_c']=c; out.append(s); n+=1
    print(c,len(h),n,flush=True); time.sleep(0.6)
json.dump(out,open('mia.json','w'))
