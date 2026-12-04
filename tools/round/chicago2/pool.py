import json,subprocess,time,os
F="id,title,artist_display,artist_title,date_display,date_start,date_end,medium_display,dimensions,place_of_origin,classification_title,department_title,artwork_type_title,image_id,thumbnail,description,provenance_text,exhibition_history,inscriptions,credit_line,main_reference_number,is_public_domain,is_on_view,is_boosted,style_title".split(',')
T=['Textile','Drawing and Watercolor','Miniature Painting','Book','Costume and Accessories','Armor','Arms','Ceramics','Glass','Metalwork','Decorative Arts','Sculpture','Furniture','Coverings and Hangings']
def call(q):
  for i in range(8):
    r=subprocess.run(["curl","-s","-m","120","-X","POST","-H","Content-Type: application/json","-H","AIC-User-Agent: artchive-curation (paulmartincurry.com)","-d",json.dumps(q),"https://api.artic.edu/api/v1/artworks/search"],capture_output=True).stdout
    try:
      j=json.loads(r)
      if 'data' in j: time.sleep(1.1); return j
      print('nodata',str(j)[:150],flush=True)
    except Exception as e: print('err',e,flush=True)
    time.sleep(20)
  raise SystemExit('fail')
def base(t,a,b): return [{"term":{"is_public_domain":True}},{"term":{"artwork_type_title.keyword":t}},{"exists":{"field":"image_id"}},{"range":{"date_end":{"lte":1930}}},{"range":{"date_start":{"gte":a,"lt":b}}}]
out={}
if os.path.exists('raw_part.json'): out=json.load(open('raw_part.json'))
def grab(t,a,b):
  j=call({"query":{"bool":{"must":base(t,a,b)}},"limit":0})
  n=j['pagination']['total']
  if n==0: return
  if n>1000 and b-a>1:
    m=(a+b)//2; grab(t,a,m); grab(t,m,b); return
  for p in range(1,min(10,(n+99)//100)+1):
    j=call({"query":{"bool":{"must":base(t,a,b)}},"limit":100,"page":p,"fields":F})
    for d in j['data']: out[str(d['id'])]=d
  print(t,a,b,n,len(out),flush=True)
for t in T:
  grab(t,-8000,1931); json.dump(out,open('raw_part.json','w'))
json.dump(list(out.values()),open('raw.json','w'));print('done',len(out))
