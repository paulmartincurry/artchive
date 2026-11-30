import json,urllib.request,os,concurrent.futures as cf,re
a=json.load(open('all.json'))
P=[]
for x in a:
    if 'Gemälde' not in x.get('dcTypeLangAware',{}).get('def',[]): continue
    m=re.search(r'dispatcher/(\d+)',x['edmIsShownBy'][0]); 
    P.append(dict(eid=x['id'],mid=m.group(1),t=x['title'][0],m=(x.get('dcCreator') or [''])[0],src=x['edmIsShownAt'][0],year=(x.get('year') or [''])[0]))
json.dump(P,open('pool.json','w'),ensure_ascii=False); os.makedirs('th',exist_ok=True)
def g(p):
    f=f"th/{p['mid']}.jpg"
    if os.path.exists(f): return 1
    try: open(f,'wb').write(urllib.request.urlopen(f"https://api.europeana.eu/thumbnail/v2/url.json?uri=https%3A%2F%2Fsammlung.belvedere.at%2Finternal%2Fmedia%2Fdispatcher%2F{p['mid']}%2Ffull&type=IMAGE&size=w200",timeout=60).read()); return 1
    except Exception: return 0
with cf.ThreadPoolExecutor(6) as ex: print(len(P),sum(ex.map(g,P)))
