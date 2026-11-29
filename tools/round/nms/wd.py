import json,re,subprocess,os,time
UA='ArtchiveBot/1.0 (https://www.paulmartincurry.com/artchive/; site maintenance, slow)'
M=json.load(open('meta.json'))
for t,m in M.items():
    s=open(f"raw/{m['h']}.txt",encoding='utf8',errors='ignore').read()
    q=re.search(r'wikidata\s*=\s*(Q\d+)',s); m['q']=q.group(1) if q else ''
    if not q: print('noq',t); continue
    p=f"wd/{m['q']}.json"
    if os.path.exists(p) and os.path.getsize(p)>500: continue
    for a in range(3):
        r=subprocess.run(['curl','-s','-L','-m','60','-A',UA,'-o',p,'-w','%{http_code}',f"https://www.wikidata.org/wiki/Special:EntityData/{m['q']}.json"],capture_output=True,text=True).stdout
        if r=='200': time.sleep(2.5); break
        time.sleep(30)
    else: print('fail',t,flush=True)
json.dump(M,open('meta.json','w'),ensure_ascii=False,indent=0); print('done')
