import json,sys,time,urllib.request,concurrent.futures as cf,os
sys.path.insert(0,'/home/claude/artchive/tools')
import sources as S
ids=json.load(open('ids.json'))
done={}
if os.path.exists('recs.jsonl'):
    for l in open('recs.jsonl'): done[json.loads(l)['id']]=1
def get(u):
    for i in range(4):
        try:
            r=urllib.request.Request(u,headers={'Accept':'application/ld+json'})
            return json.load(urllib.request.urlopen(r,timeout=60))
        except Exception: time.sleep(4)
def one(i):
    j=get('https://id.rijksmuseum.nl/'+i)
    if not j: return None
    prod=j.get('produced_by') or {}
    parts=prod.get('part') or [prod]
    makers=[];quals=[]
    for p in parts:
        for c in p.get('carried_out_by',[]):
            n=[x['@value'] for x in S._notes(c) if x.get('@language')=='en'] or [x['@value'] for x in S._notes(c)]
            if n: makers.append(n[0])
        for a in p.get('assigned_by',[]) or []:
            quals.append(json.dumps(a)[:300])
    refs=[]
    for r in prod.get('referred_to_by',[]):
        if r.get('content'): refs.append(r['content'])
    ts=prod.get('timespan') or {}
    if isinstance(ts,list): ts=ts[0] if ts else {}
    date=''
    for x in ts.get('identified_by',[]): date=x.get('content','') or date
    end=ts.get('end_of_the_end') or ''
    beg=ts.get('begin_of_the_begin') or ''
    mats=[]
    for m in j.get('made_of',[]):
        en=[x['@value'] for x in S._notes(m) if x.get('@language')=='en']
        if en: mats.append(en[0])
    texts=[(r.get('content',''),[l.get('id') for l in r.get('language',[])]) for r in j.get('referred_to_by',[]) if r.get('content')]
    acc=next((n.get('content') for n in j.get('identified_by',[]) if n.get('type')=='Identifier'),'')
    try: title=S._la_name(j)
    except Exception: title=''
    names=[(n.get('content'),[l.get('id') for l in n.get('language',[])]) for n in j.get('identified_by',[]) if n.get('type')=='Name']
    dims=[]
    for d in j.get('dimension',[]):
        lab=[x['@value'] for x in S._notes((d.get('classified_as') or [{}])[0]) if x.get('@language')=='en']
        dims.append(f"{lab[0] if lab else ''} {d.get('value')} {((d.get('unit') or {}).get('_label') or '')}")
    return dict(id=i,t=ids[i],title=title,names=names,makers=makers,quals=quals,prodrefs=refs,date=date,beg=beg,end=end,mats=mats,texts=texts,acc=acc,dims=dims,shows=[v['id'] for v in j.get('shows',[])])
todo=[i for i in ids if i not in done]
with open('recs.jsonl','a') as f, cf.ThreadPoolExecutor(6) as ex:
    for k,r in enumerate(ex.map(one,todo)):
        if r: f.write(json.dumps(r,ensure_ascii=False)+'\n')
        if k%500==0: print(k,flush=True)
