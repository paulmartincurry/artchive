import json,re
R=json.load(open('saam.json'))
W=open('/home/claude/artchive/data/works.js').read()
IDS=set(re.findall(r'SAAM-([^_&"]+)_',W)); RIDS=set(re.findall(r'americanart\.si\.edu/collections/search/artwork/\?id=(\d+)',W)); print(len(IDS),len(RIDS))
P=[]
for r in R:
    c=r['content']; f=c['freetext']; d=c['descriptiveNonRepeating']
    ty=' '.join(o['content'] for o in f.get('objectType',[]))
    if not re.search(r'Painting|Folk Art|Quilt|Fiber|Sculpture|Collage|Silhouette|Glass|Ceramic|Drawing|Print|Photo',ty): continue
    notes=' '.join(n['content'] for n in f.get('notes',[]))
    if len(notes)<150: continue
    date=' '.join(x['content'] for x in f.get('date',[]))
    ys=[int(y) for y in re.findall(r'1[5-9]\d\d',date)]
    if not ys or max(ys)>1930: continue
    num=f['identifier'][0]['content']
    if num in IDS: continue
    m=d.get('online_media',{}).get('media',[])
    if not m or m[0].get('usage',{}).get('access')!='CC0': pass
    if not m: continue
    P.append({'k':num,'rid':d['record_ID'],'title':d['title']['content'],'ty':ty,'date':date,'img':m[0]['content'],'ids':m[0].get('idsId'),'notes':len(notes),'link':d.get('record_link')})
json.dump(P,open('pool.json','w'));print(len(P))
import collections;print(collections.Counter(p['ty'].split()[0] for p in P).most_common())
