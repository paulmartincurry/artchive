import json,os,re
P=json.load(open('picks.json'))
def refs(x):
    out={}
    for r in x.get('referred_to_by',[]):
        labs=[c.get('_label') for c in r.get('classified_as',[])]
        for l in labs:
            if l not in ('Brief Text',): out.setdefault(l,[]).append(r.get('content'))
    return out
R=[]
for p in P:
    o=json.load(open('rec/'+p['o'].rsplit('/',1)[1]+'.json'))
    rf=refs(o)
    title=next((n['content'] for n in o.get('identified_by',[]) if 'Primary Title' in [c.get('_label') for c in n.get('classified_as',[])]),None)
    acc=next((n['content'] for n in o.get('identified_by',[]) if n.get('_label')=='Accession Number'),'')
    disp=next((n['content'] for n in o.get('identified_by',[]) if n.get('_label')=='Display Number'),'')
    pr=o.get('produced_by',{}); prf=refs(pr)
    date=None
    ts=pr.get('timespan',{})
    for n in ts.get('identified_by',[]): date=n.get('content')
    makers=[]
    for part in pr.get('part',[]) or []:
        pf=refs(part)
        makers.append(dict(desc=(pf.get('Producer Description') or [None])[0],name=(pf.get('Producer Name') or [None])[0],role=[c.get('_label') for c in part.get('classified_as',[])]))
    R.append(dict(k=p['k'],o=p['o'],page=p['page'],img=p['img'],lab=p['lab'],title=title,acc=acc,disp=disp,date=date,
      producer=(prf.get('Producer Description') or [None])[0], makers=makers,
      medium=(rf.get('Materials Description') or [''])[0], dims=(rf.get('Dimensions Description') or [''])[0],
      place=(rf.get('Creation Place Description') or [''])[0], culture=(rf.get('Culture') or [''])[0],
      rights=rf.get('Rights Statement'), desc=max(rf.get('Description') or [''],key=len), prov=rf.get('Provenance') ,parent=[x.get('_label') for x in o.get('part_of',[])]))
json.dump(R,open('recs.json','w'),ensure_ascii=False,indent=0)
import collections
print(collections.Counter(str(r['rights']) for r in R))
print(sum(bool(r['desc']) for r in R),'with desc')
for r in R[:6]: print(r['title'],'|',r['producer'],'|',[m['desc'] for m in r['makers']],'|',r['date'],'|',r['medium'],'|',r['place'],'|',len(r['desc']))
