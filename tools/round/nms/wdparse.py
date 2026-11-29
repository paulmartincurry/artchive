import json,os,re
M=json.load(open('meta.json'))
labels={}
def lab(q): return labels.get(q,q)
for t,m in M.items():
    p=f"wd/{m.get('q','')}.json"
    if not m.get('q') or not os.path.exists(p): m['wd']={}; continue
    e=json.load(open(p))['entities']; e=list(e.values())[0]; c=e.get('claims',{}); w={}
    w['label']=e.get('labels',{}).get('en',{}).get('value',''); w['label_sv']=e.get('labels',{}).get('sv',{}).get('value','')
    def vals(pid):
        out=[]
        for s in c.get(pid,[]):
            dv=s['mainsnak'].get('datavalue',{}).get('value'); refs=json.dumps(s.get('references',[]))
            quals=s.get('qualifiers',{})
            out.append((dv,'nationalmuseum' in refs.lower() or 'Q842858' in refs, quals))
        return out
    inc=vals('P571'); w['inc']=[]
    for dv,ref,q in inc:
        if dv:
            d={'time':dv['time'],'prec':dv['precision'],'ref':ref}
            for k,n in (('P1319','earliest'),('P1326','latest'),('P1480','circ')):
                if k in q:
                    x=q[k][0].get('datavalue',{}).get('value'); d[n]=x['time'] if isinstance(x,dict) and 'time' in x else (x.get('id') if isinstance(x,dict) else x)
            w['inc'].append(d)
    w['creator']=[dv['id'] for dv,_,_ in vals('P170') if dv]
    w['mat']=[dv['id'] for dv,_,_ in vals('P186') if dv]
    w['inv']=[dv for dv,_,_ in vals('P217') if dv]
    w['coll']=[dv['id'] for dv,_,_ in vals('P195') if dv]
    hh=[dv for dv,_,_ in vals('P2048') if dv]; ww=[dv for dv,_,_ in vals('P2049') if dv]
    w['h']=hh[0]['amount'].lstrip('+') if hh else ''; w['w']=ww[0]['amount'].lstrip('+') if ww else ''
    m['wd']=w
json.dump(M,open('meta.json','w'),ensure_ascii=False,indent=0)
n=0
for t,m in M.items():
    unk=(not m['date']) or 'unknown' in m['date']
    if unk or not m['artist'] or not m['title']:
        n+=1; w=m['wd']; print(t,'|',m['artist'] or w.get('creator'),'|',m['title'] or w.get('label'),'|',m['date'][:25],'| INC',[(d['time'][:5],d['prec'],d.get('earliest','')[:5],d.get('latest','')[:5],'c' if 'circ' in d else '',d['ref']) for d in w.get('inc',[])],'|',w.get('inv'))
print(n)
