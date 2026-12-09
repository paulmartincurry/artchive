import json,subprocess,sys,time
dep=sys.argv[1]; extra=sys.argv[2] if len(sys.argv)>2 else ''
ids=[];off=0
while True:
    u=f"https://collectionapi.metmuseum.org/public/collection/v1.1/search?departmentId={dep}&hasImages=true&isPublicDomain=true&q=*&limit=500&offset={off}{extra}"
    r=subprocess.run(['curl','-s','-m','60',u],capture_output=True,text=True).stdout
    try: j=json.loads(r)
    except Exception: print('bad',r[:200]); time.sleep(5); continue
    got=j.get('objectIDs') or []
    ids+=got; print(dep,off,len(got),j.get('total'),flush=True)
    if len(got)<500: break
    off+=500; time.sleep(.5)
json.dump(sorted(set(ids)),open(f'ids_{dep}{"_hl" if "Highlight" in extra else ""}.json','w')); print(len(set(ids)))
