import json,subprocess,time
F='id,accession_number,title,creators,creation_date,creation_date_earliest,creation_date_latest,culture,technique,measurements,type,department,images,url,current_location,provenance,description,did_you_know,collection,share_license_status'
out=[];skip=0
while True:
    u=f'https://openaccess-api.clevelandart.org/api/artworks/?cc0=1&has_image=1&limit=1000&skip={skip}&fields={F}'
    for i in range(6):
        try: j=json.loads(subprocess.run(["curl","-s","-m","300",u],capture_output=True).stdout); break
        except Exception as e: print(e,flush=True); time.sleep(15)
    out+=j['data']; print(skip,len(j['data']),flush=True)
    if len(j['data'])<1000: break
    skip+=1000
json.dump(out,open('raw.json','w')); print(len(out))
