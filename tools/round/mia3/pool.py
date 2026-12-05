import json,urllib.request,urllib.parse,time,sys
def get(q,frm,size=500):
    u="https://search.artsmia.org/"+urllib.parse.quote(q)+f"?size={size}&from={frm}"
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}),timeout=60))
        except Exception as e: time.sleep(5)
    return None
out={}
qs=['rights_type:"Public Domain" AND image:valid AND classification:Paintings AND _exists_:text','rights_type:"Public Domain" AND image:valid AND room:G* AND NOT classification:Paintings AND _exists_:text']
for q in qs:
    frm=0
    while True:
        d=get(q,frm)
        if not d: print('fail',q,frm); break
        hs=d['hits']['hits']
        if not hs: break
        for h in hs:
            s=h['_source']
            out[str(s['id'])]={k:s.get(k) for k in ['id','title','medium','classification','dimension','object_name','continent','country','culture','nationality','dated','room','artist','life_date','department','rights_type','image_width','image_height','creditline','accession_number','provenance','text','style','dynasty','image','Rights_Image_Display','portfolio','description']}
        frm+=len(hs); print(q[:60],frm,d['hits']['total'],flush=True)
        if frm>=9500: break
        time.sleep(1)
json.dump(out,open('pool.json','w'))
print(len(out))
