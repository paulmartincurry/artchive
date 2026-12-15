import json,urllib.request,urllib.parse,time
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
cs=['Bulgaria','Lithuania','Hawaii','Serbia','Belarus','Albania','Fiji','Iceland','Malta','Croatia','Slovenia','Georgia','Latvia','Estonia','Bosnia','Macedonia','Montenegro','Moldova','Luxembourg','Haiti','Cuba','Jamaica','Trinidad','Samoa','Rwanda','Malawi','Nicaragua','Paraguay','El Salvador','Honduras','Namibia','Libya','Oman','Arabia','Senegal','Togo','Chad','Kazakhstan','Puerto Rico','Dominican','Barbados','Bahamas','Cyprus','Yemen','Jordan','Lebanon','Zambia','Mozambique','Angola','Uganda','Sudan','Tonga','Slovakia','Tunisia','Armenia','Azerbaijan']
out={}
for c in cs:
    u='https://openaccess-api.clevelandart.org/api/artworks/?'+urllib.parse.urlencode({'cc0':1,'has_image':1,'culture':c,'limit':200})
    try: d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read())
    except Exception as e: print(c,'ERR',e); continue
    out[c]=d['data']; print(c,d['info']['total'],flush=True); time.sleep(.4)
json.dump(out,open('cma.json','w'))
