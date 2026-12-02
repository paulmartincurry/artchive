import json,re,time,urllib.request,urllib.parse,unicodedata,sys
s=open('/home/claude/artchive/data/works.js',encoding='utf-8').read();W=json.loads(s[s.index('['):s.rindex(']')+1])
done=set(__import__('json').load(open('/home/claude/w8/done.json')))
pp=[x for x in W if x.get('itemType')=='art' and not (x.get('note') or '').strip() and x.get('medGroup') in ('Print','Photograph','Poster & Graphic')]
print(len(pp),flush=True)
UA={'User-Agent':'ArtchiveNotes/1.0 (https://paulmartincurry.github.io/artchive/)'}
def get(u):
    for t in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e: time.sleep(5)
def norm(t):
    t=unicodedata.normalize('NFKD',t or '').encode('ascii','ignore').decode().lower()
    t=re.sub(r'\([^)]*\)','',t); t=re.sub(r'[^a-z0-9 ]',' ',t); return ' '.join(t.split())
def sur(a):
    a=re.sub(r'\(.*?\)','',a or '');a=re.sub(r'^(after|attributed to|workshop of)\s+','',a,flags=re.I)
    p=[x for x in norm(a).split() if len(x)>2]; return p[-1] if p else ''
STOP=set('the and with from for after plate series from no of in on at a an to his her its by one two three four five'.split())
def toks(t): return {w for w in norm(t).split() if len(w)>2 and w not in STOP and not w.isdigit()}
def tmatch(a,b):
    A,B=toks(a),toks(b)
    if not A or not B: return False
    i=len(A&B); return i>=2 and i/min(len(A),len(B))>=0.75 or (A==B and len(A)>=1)
def strip(h): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h or '')).strip()
res={}
for x in pp:
    a=x.get('artist') or ''
    if a.startswith('Maker unknown') or 'Margolies' in a: continue
    su=sur(a); ti=' '.join(sorted(toks(x['title']),key=lambda w:-len(w))[:4])
    hits=[]
    q=urllib.parse.quote(f'{ti} {su}')
    if 'Art Institute' not in (x.get('museum') or ''):
        r=get(f'https://api.artic.edu/api/v1/artworks/search?q={q}&fields=id,title,artist_title,description,date_display&limit=8')
        for o in (r or {}).get('data',[]):
            if o.get('description') and su in norm(o.get('artist_title')) and tmatch(o['title'],x['title']):
                hits.append(('chicago',f"https://www.artic.edu/artworks/{o['id']}",o['title'],o.get('date_display'),strip(o['description'])))
        time.sleep(0.4)
    if 'Cleveland' not in (x.get('museum') or ''):
        r=get(f'https://openaccess-api.clevelandart.org/api/artworks/?q={q}&limit=8')
        for o in (r or {}).get('data',[]):
            arts=' '.join(c.get('description','') for c in o.get('creators',[]))
            txt=' '.join(filter(None,[o.get('description'),o.get('did_you_know'),o.get('wall_description')]))
            if txt and su in norm(arts) and tmatch(o['title'],x['title']):
                hits.append(('cleveland',o.get('url'),o['title'],o.get('creation_date'),strip(txt)))
        time.sleep(0.4)
    r=get(f'https://search.artsmia.org/{q}?size=8')
    for h in ((r or {}).get('hits') or {}).get('hits',[]):
        o=h['_source']; txt=o.get('text') or o.get('description') or ''
        if txt and len(txt)>60 and su in norm(o.get('artist')) and tmatch(o.get('title',''),x['title']):
            hits.append(('mia',f"https://collections.artsmia.org/art/{o.get('id')}",o.get('title'),o.get('dated'),strip(txt)))
    time.sleep(0.4)
    if hits:
        res[x['id']]={'title':x['title'],'artist':a,'date':x.get('dateLabel'),'museum':x.get('museum'),'hits':hits}
        print(x['id'],x['title'][:40],[(h[0],len(h[4])) for h in hits],flush=True)
json.dump(res,open('/home/claude/w6b/imp2.json','w'),ensure_ascii=False,indent=1)
print('done',len(res))
