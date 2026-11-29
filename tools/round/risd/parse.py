import json,re
d=json.load(open('dlg.json'));p=json.load(open('pool.json'))
rec={}
for i,v in d.items():
    t=v['text']; pd='Public Domain' in t
    tb=(t.split('Tombstone',1)+[''])[1].split('select a file size')[0].strip().split('\n')
    tb=[x.strip() for x in tb if x.strip()]
    links={lab.strip():u for u,lab in v['links']}
    w=p[i]
    rec[i]=dict(pd=pd,tomb=tb,links=links,api=w)
json.dump(rec,open('rec.json','w'),ensure_ascii=False)
for i,r in rec.items():
    w=r['api'];print(i,'PD' if r['pd'] else 'NO', w.get('datingYearFrom'),w.get('datingYearTo'),'|'.join(r['tomb'][:2])[:120],'|',len(r['tomb']),list(r['links'])[:2])
