import json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
t=open('/home/claude/artchive/data/works.js').read();W=json.loads(t[t.index('['):t.rindex(']')+1])
have={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in W if 'artsmia' in (w.get('sourceUrl') or '')}
print('have',len(have))
out=[]
for c in ['Kenya','Senegal','Liberia','Madagascar','Mozambique','Laos','Haiti','Nicaragua','Guinea','Zimbabwe','Tanzania','Uganda','Burkina Faso','Gabon','Sudan','Yemen','Benin','Togo','Somalia','Zambia','Botswana','Rwanda','Niger','Chad','Mauritania','Bangladesh','Bolivia','Mongolia','Taiwan','Azerbaijan','Bulgaria','Cuba','Puerto Rico','Croatia','Serbia','Albania']:
    u='https://search.artsmia.org/'+urllib.parse.quote(f'country:"{c}" rights_type:"Public Domain" image:valid')+'?size=200'
    try: h=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())['hits']['hits']
    except Exception as e: print(c,'ERR',e); continue
    n=0
    for x in h:
        s=x['_source']
        if str(s['id']) in have or s.get('restricted') or min(s.get('image_width') or 0,s.get('image_height') or 0)<700: continue
        s['_c']=c; out.append(s); n+=1
    print(c,len(h),n,flush=True); time.sleep(0.6)
json.dump(out,open('mia.json','w'))
ok=0
os.makedirs('mth',exist_ok=True)
for s in out:
    p=f"mth/{s['id']}.jpg"
    if os.path.exists(p): ok+=1; continue
    for host in (s['id']%7,(s['id']+1)%7):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f"https://{host}.api.artsmia.org/400/{s['id']}.jpg",headers=UA),timeout=40).read()
            if len(b)>1500: open(p,'wb').write(b); ok+=1; break
        except Exception as e: time.sleep(1)
    time.sleep(0.2)
print(len(out),ok)
