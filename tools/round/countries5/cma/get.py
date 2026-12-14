import json,urllib.request,urllib.parse,time,os
t=open('/home/user/artchive/data/works.js').read();W=json.loads(t[t.index('['):t.rindex(']')+1])
have={(w.get('sourceUrl') or '').split('/')[-1] for w in W if 'clevelandart' in (w.get('sourceUrl') or '')}
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
sel=[];seen=set()
for c in ['South Africa','Kenya','Tanzania','Uganda','Zimbabwe','Senegal','Burkina Faso','Gabon','Congo','Sierra Leone','Angola','Ghana','Sudan','Cameroon','Ivory Coast','Côte d\'Ivoire','Mali','Guinea','Liberia','Madagascar','Mozambique','Zambia','Tunisia','Algeria','Morocco','Lebanon','Israel','Palestine','Yemen','Jordan','Arabia','Nigeria']:
    skip=0
    while True:
        u='https://openaccess-api.clevelandart.org/api/artworks/?'+urllib.parse.urlencode({'cc0':1,'has_image':1,'limit':100,'skip':skip,'culture':c,'fields':'id,accession_number,title,creation_date,creation_date_earliest,creation_date_latest,culture,type,technique,images,creators,current_location,department'})
        j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read())
        for o in j['data']:
            if o['accession_number'] in have or o['id'] in seen: continue
            seen.add(o['id']); o['c']=c; sel.append(o)
        skip+=100
        if skip>=j['info']['total']: break
        time.sleep(1)
    print(c,sum(1 for o in sel if o['c']==c),flush=True)
json.dump(sel,open('sel.json','w'))
for i,o in enumerate(sel):
    p=f'img/{i:03d}.jpg'
    if os.path.exists(p): continue
    try: open(p,'wb').write(urllib.request.urlopen(urllib.request.Request(o['images']['web']['url'],headers=UA),timeout=60).read())
    except Exception as e: print('err',i,e,flush=True)
    time.sleep(0.3)
print('CDONE')
