import json,urllib.request,os,time,re,collections
O=json.load(open('obj.json'))
skip=re.compile(r'Jewelry|Jade|Drawings|Prints|Posters|Photographs|Textiles|dress|Accessory|Aerophone|Knives|Implements|Beadwork|Basketry|Glass|Krisses|Daggers|Shafted|Musical Instruments|Idiophone|Ornaments|Chess',re.I)
S=[o for o in O.values() if o.get('isPublicDomain') and o.get('primaryImageSmall') and (o.get('isHighlight') or not skip.search(o.get('classification') or ''))]
print(len(S),collections.Counter(o['c'] for o in S))
json.dump(S,open('sel.json','w'))
os.makedirs('img',exist_ok=True)
for o in S:
    p=f"img/{o['objectID']}.jpg"
    if os.path.exists(p): continue
    for a in range(2):
        try:
            b=urllib.request.urlopen(urllib.request.Request(o['primaryImageSmall'].replace(' ','%20'),headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=40).read(); open(p,'wb').write(b); break
        except Exception as e: print('err',o['objectID'],e,flush=True); time.sleep(3)
    time.sleep(0.15)
print('IDONE')
