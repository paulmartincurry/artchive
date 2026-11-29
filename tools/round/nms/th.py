import json,subprocess,os,time,urllib.parse,hashlib
UA='ArtchiveBot/1.0 (https://www.paulmartincurry.com/artchive/; site maintenance, slow)'
C=json.load(open('cand.json')); bad=0
for i,f in enumerate(C):
    h=hashlib.md5(f.encode()).hexdigest()[:12]; p=f'th/{h}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>1500: continue
    name=f[5:]
    u='https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(name)+'?width=330'
    r=subprocess.run(['curl','-s','-L','-m','60','-A',UA,'-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if r!='200':
        bad+=1; os.remove(p) if os.path.exists(p) else None
        print(i,r,flush=True); time.sleep(30 if r=='429' else 3)
        if bad>60: print('too many, stopping'); break
    else: time.sleep(1.2)
print('done',flush=True)
