import json,collections,re,urllib.parse
seen={d['q'] for f in ('/home/claude/cr1/cand.json','/home/claude/cr2/cand.json','/home/claude/cr2/cand2.json') for d in json.load(open(f))}
t=open('/home/user/artchive/data/works.js').read();W=json.loads(t[t.index('['):t.rindex(']')+1])
def nk(s): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',s or '').lower())
havekey={nk(w['title'])+'|'+nk(w.get('artist')) for w in W}
havefile=set()
for w in W:
    for f in ('imageUrl','highResUrl','sourceUrl'):
        u=w.get(f) or ''
        m=re.search(r'/commons/(?:thumb/)?./../([^/]+)',u) or re.search(r'File:(.+)$',u)
        if m: havefile.add(urllib.parse.unquote(m.group(1)).replace(' ','_'))
def load(name):
    ws={}
    for r in json.load(open(f'/home/claude/cr1/q/{name}.json')):
        k=r['w']['value'].split('/')[-1]
        d=ws.setdefault(k,dict(q=k,c=name,title=r.get('wLabel',{}).get('value',''),artist=r['crLabel']['value'],death=r.get('death',{}).get('value','')[:4],sl=int(r['sl']['value']),img=urllib.parse.unquote(r['img']['value'].split('FilePath/')[-1]).replace(' ','_'),coll=set(),inc=(lambda v: v if v.isdigit() else '')(r.get('inc',{}).get('value','')[:4])))
        if 'collLabel' in r: d['coll'].add(r['collLabel']['value'])
    return [d for d in ws.values() if d['q'] not in seen and d['img'] not in havefile and nk(d['title'])+'|'+nk(d['artist']) not in havekey and not re.fullmatch(r'Q\d+',d['title']) and d['img'].lower().endswith(('.jpg','.jpeg','.png','.tif','.tiff')) and d['inc'].isdigit() and int(d['inc'])<=1930]
if __name__=='__main__':
    for n in ['Russia','Ireland','Ukraine','Portugal','Hungary','Czechia','Serbia','Croatia','Bulgaria','Slovenia','Romania','Lithuania','Latvia','Iceland','Estonia','Georgia','Armenia']:
        L=load(n); a=collections.Counter(d['artist'] for d in L)
        print(n,len(L),'sl>=1:',sum(1 for d in L if d['sl']>=1),'|',', '.join(f'{k} {v}' for k,v in a.most_common(28)))
