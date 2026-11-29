import json,time
from cnt import q
out=json.load(open('pool.json'))
def run(tag,**kw):
    fr=0
    while fr<2000:
        for a in range(4):
            try: j=q(**dict({'f-db':'cobas','f-contents':'thumb','size':100,'from':fr},**kw)); break
            except Exception as e: print('retry',tag,fr,e,flush=True); time.sleep(8)
        else: break
        L=j['list']
        if not L: break
        for r in L:
            c=r['common']; out[r['id']]={'t':kw.get('f-type','paint'),'title':c.get('title'),'en':c.get('titleEn'),'who':c.get('contributor'),'when':c.get('temporal'),'thumb':(c.get('thumbnailUrl') or [None])[0],'url':c.get('linkUrl'),'prov':c.get('provider'),'desc':bool(c.get('descriptionEn')),'x':{k:v for k,v in r.items() if k.startswith('cobas-') and k[6:].split('-')[0] in('2','4','7','8','11','12','13','31','34','37','38','39','40','41','44','45','46','47','48','9','10','14','15','35','36')}}
        fr+=100; time.sleep(0.6)
    print(tag,fr,len(out),flush=True)
for kw in ['絹本','紙本','油彩']: run(kw,**{'f-type':'paint','keyword':kw})
for t in ['edo','kamakura','meiji','muromachi','heian','aduchi','taisyo','nara','showa']: run('d-'+t,**{'f-type':'paint','f-contents':'description','f-tempo':t})
run('d-all',**{'f-type':'paint','f-contents':'description'})
for t in ['edo','meiji','aduchi','muromachi']: run('daw-'+t,**{'f-type':'daw','f-tempo':t})
json.dump(out,open('pool.json','w'),ensure_ascii=False); print('DONE',len(out))
