import json,urllib.request,time,os,re
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
M=json.load(open('mia.json'))
def late(d):
    d=d or ''
    if re.search(r'third quarter|fourth quarter|late 20th|second half of 20th|2nd half|21st|contemporary',d,re.I): return True
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[5-9]\d\d|20\d\d)(?!\d)',d)]
    return bool(ys) and max(ys)>=1960
K=[s for s in M if s.get('country')!='Democratic Republic of the Congo' and not late(s.get('dated'))]
json.dump(K,open('cand.json','w'))
print(len(M),len(K))
os.makedirs('mth',exist_ok=True); ok=0
for s in K:
    p=f"mth/{s['id']}.jpg"
    if os.path.exists(p): ok+=1; continue
    for host in (s['id']%7,(s['id']+1)%7,(s['id']+2)%7):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f"https://{host}.api.artsmia.org/400/{s['id']}.jpg",headers=UA),timeout=40).read()
            if len(b)>1500: open(p,'wb').write(b); ok+=1; break
        except Exception as e: time.sleep(1)
    time.sleep(0.15)
print(len(K),ok)
