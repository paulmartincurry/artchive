import json,re,html,time,urllib.request,os
L=json.load(open('list.json')); picks=json.load(open('picks.json'))
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode('utf8','replace')
        except Exception as e: time.sleep(6)
    return ''
D={}
for k in picks:
    v=L[k]; f=f'det/{k}.html'
    if not os.path.exists(f): open(f,'w').write(get(f"https://digitalarchive.npm.gov.tw/opendata/Pub/DetailEng/{v['cid']}?dep={v['dep']}&mode=full")); time.sleep(0.8)
    h=open(f).read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); t=re.sub(r'<[^>]+>',' | ',t); t=re.sub(r'(\s*\|\s*)+',' | ',html.unescape(t)); t=re.sub(r'\s+',' ',t)
    def fld(a,b):
        m=re.search(re.escape(a)+r' \| (.*?) \| '+b,t); return m.group(1).strip() if m else None
    imgs=re.findall(r'data-image-id="(\d+)" data-image-code="(\d+)" data-image-name="([^"]+)"',h)
    D[k]={'title':fld('Title','Category'),'author':fld('Author','Quantity'),'qty':fld('Quantity','Dimensions'),'time':fld('Time','(?:Dimensions|Description|Quantity)'),
          'dims':(re.search(r'Dimension\(cm\) \| (.*?) \| (?:Materials|題跋|Inscr|Seals|Subjects)',t) or [None,None])[1],
          'mat':(re.search(r'Materials Location \| Material \| (.*?) \| (?:題跋|Inscr|Seals|Subjects|Techniques|Refer)',t) or [None,None])[1],
          'objno':fld('Object Number','(?:Work number|Title)'),'imgs':imgs,'dimtxt':fld('Dimensions','(?:Description|Location|Materials)'),
          'credit':(re.search(r'Copy Marked Text \| (.*?) \|',t) or [None,None])[1]}
json.dump(D,open('det.json','w'),ensure_ascii=False)
for n,k in enumerate(picks):
    d=D[k]; print(n,'|',d['title'],'|',d['author'],'|',d['qty'],'|',d['time'],'|',d['dims'],'|',d['mat'],'|',len(d['imgs']),[i for i,(a,b,c) in enumerate(d['imgs']) if a==L[k]['im']])
