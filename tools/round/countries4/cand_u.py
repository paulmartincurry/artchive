# works with no inception on Wikidata, by makers who died by 1930: date to be read from the Commons page
import json,re,urllib.parse,collections
import pool
EX={'Giovanni Battista Gaulli','Henrique Bernardelli','Francis Luis Mora','Fritz Melbye','Federico Beltrán Masses','Alexis Mossa','Federico del Campo'}
C=json.load(open('cand.json')); n0=len(C); seenq={d['q'] for d in C}
out=[]
for n in ['Chile','Colombia','Cuba','Venezuela','Uruguay','Ecuador','Bolivia','Philippines','Peru','Named','Argentina','El Salvador']:
    ws={}
    for r in json.load(open(f'q/{n}.json')):
        if 'inc' in r: continue
        k=r['w']['value'].split('/')[-1]; a=r['crLabel']['value']; de=r.get('death',{}).get('value','')[:4]
        if a in EX or not de.isdigit() or int(de)>1930 or k in seenq or k in pool.seen: continue
        img=urllib.parse.unquote(r['img']['value'].split('FilePath/')[-1]).replace(' ','_'); t=r.get('wLabel',{}).get('value','')
        if img in pool.havefile or pool.nk(t)+'|'+pool.nk(a) in pool.havekey or re.fullmatch(r'Q\d+',t) or not img.lower().endswith(('.jpg','.jpeg','.png','.tif','.tiff')): continue
        d=ws.setdefault(k,dict(q=k,c='Puerto Rico' if a=='José Campeche' else n,title=t,artist=a,death=de,sl=int(r['sl']['value']),img=img,coll=set(),inc=''))
        if 'collLabel' in r: d['coll'].add(r['collLabel']['value'])
    out+=list(ws.values())
per=collections.Counter();keep=[]
for d in sorted(out,key=lambda d:-d['sl']):
    if per[d['artist']]>=8: continue
    per[d['artist']]+=1; d['coll']=sorted(d['coll']); d['nodate']=1; keep.append(d); seenq.add(d['q'])
for i,d in enumerate(keep): d['k']=f'e{n0+i:03d}'
json.dump(C+keep,open('cand.json','w'),ensure_ascii=False,indent=0)
open('picks.txt','w').write(' '.join(d['k'] for d in C+keep))
print(len(keep),collections.Counter(d['c'] for d in keep),per.most_common(40))
