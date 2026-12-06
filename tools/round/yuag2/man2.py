import json,subprocess,os,time,re,sys
ids=open('picks.txt').read().split()
out={}
for k in ids:
    p=f'man/{k}.json'
    if not (os.path.exists(p) and os.path.getsize(p)>500):
        subprocess.run(['curl','-s','-m','40','-o',p,f'https://manifests.collections.yale.edu/yuag/obj/{k}']); time.sleep(0.5)
    try: m=json.load(open(p))
    except Exception: print('bad',k); continue
    md={}
    for x in m.get('metadata',[]):
        md[x['label']['en'][0]]=[re.sub(r'<[^>]+>','',v) for v in x['value'].get('en',x['value'].get('none',[]))]
    canv=m.get('items',[]); svc='';w=h=0
    if canv:
        b=canv[0]['items'][0]['items'][0]['body']; s=(b.get('service') or [{}])[0]; svc=s.get('@id') or s.get('id',''); w,h=canv[0].get('width'),canv[0].get('height')
    out[k]=dict(label=m['label']['en'][0],md=md,svc=svc,w=w,h=h,n=len(canv),rights=m.get('rights',''),req=m.get('requiredStatement'))
json.dump(out,open('meta.json','w'),ensure_ascii=False,indent=0)
print(len(out))
