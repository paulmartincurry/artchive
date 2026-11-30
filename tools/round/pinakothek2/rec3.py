import json,re,html,os,urllib.request,concurrent.futures as cf,time
d=json.load(open('order.json'));P={p['id']:p for p in d['pool']}
ids=json.load(open('picks2.json'))
def g(i):
    f=f'pages/{i}.html'
    if os.path.exists(f) and os.path.getsize(f)>5000: return 1
    for t in range(3):
        try: open(f,'w').write(urllib.request.urlopen(P[i]['url'],timeout=60).read().decode()); time.sleep(0.5); return 1
        except Exception: time.sleep(3)
    return 0
with cf.ThreadPoolExecutor(3) as ex: print(sum(ex.map(g,ids)))
out=[]
for i in ids:
    t=open(f'pages/{i}.html').read()
    dl=re.search(r'download-url="([^"]+)"',t)
    t2=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    s=html.unescape(re.sub(r'<[^>]+>','|',t2));s=re.sub(r'\s*\|[\s|]*','|',s)
    seg=s[s.find('CC BY-SA 4.0|')+13:]
    parts=seg.split('|')
    def after(k):
        return parts[parts.index(k)+1] if k in parts else ''
    life=re.search(r'\((\d{4})\s*-\s*(\d{4})\)',seg[:300])
    head=seg[:seg.find('Material / Technik')] if 'Material / Technik' in seg else seg[:300]
    out.append(dict(id=i,lic='CC BY-SA 4.0|' in s,head=head,mat=after('Material / Technik / Bildträger'),dims=after('Maße des Objekts'),inv=after('Inventarnummer'),acq=after('Erwerb'),stock=after('Bestand'),born=life.group(1) if life else '',died=life.group(2) if life else '',dl=dl.group(1) if dl else '',url=P[i]['url'],t=P[i]['t'],m=P[i]['m'],att=P[i]['att'],date=P[i]['date']))
json.dump(out,open('recs3.json','w'),ensure_ascii=False)
print(sum(1 for o in out if o['dl']),sum(o['lic'] for o in out))
for o in out[:3]: print(o)
