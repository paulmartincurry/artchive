import json,time,sys
from cnt import q
out={}
for t in ['paint','daw','lacquer','arts']:
    fr=0
    while True:
        for a in range(4):
            try: j=q(**{'f-db':'cobas','f-type':t,'f-contents':'thumb','size':100,'from':fr}); break
            except Exception as e: print('retry',t,fr,e,flush=True); time.sleep(8)
        else: break
        L=j['list']
        if not L: break
        for r in L:
            c=r['common']; out[r['id']]={'t':t,'title':c.get('title'),'en':c.get('titleEn'),'who':c.get('contributor'),'when':c.get('temporal'),'thumb':(c.get('thumbnailUrl') or [None])[0],'url':c.get('linkUrl'),'prov':c.get('provider'),'desc':bool(c.get('descriptionEn')),'x':{k:v for k,v in r.items() if k.startswith('cobas-') and k[6:].split('-')[0] in('2','4','7','8','11','12','13','31','34','37','38','39','40','41','44','45','46','47','48','9','10','14','15','35','36')}}
        fr+=100; print(t,fr,len(out),flush=True); time.sleep(0.7)
        if fr>=10000: break
json.dump(out,open('pool.json','w'),ensure_ascii=False)
print('DONE',len(out))
