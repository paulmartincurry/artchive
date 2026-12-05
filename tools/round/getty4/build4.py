import json,re,sys,os,urllib.request
from PIL import Image
os.chdir('/home/claude/r124'); exec(open('ann4.py').read())
APPLY='--apply' in sys.argv
R=[dict(r,n=r['k']) for r in json.load(open('recs.json')) if r['k'] in A]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={(w.get('sourceUrl') or '') for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
CTRY=[('Ethiopia','Ethiopia'),('Armenia','Armenia'),('Persia','Iran'),('Iran','Iran'),('Turkey','Byzantine Empire'),('Constantinople','Byzantine Empire'),('Bolivia','Peru (Viceroyalty)'),('Belgium','Flanders'),('Flanders','Flanders'),('England','England'),('Switzerland','Switzerland'),('Austria','Austria'),('Germany','Germany'),('Bavaria','Germany'),('Spain','Spain'),('Italy','Italy'),('Tuscany','Italy'),('France','France')]
def country(pl):
    for k,v in CTRY:
        if k in pl: return v
    return 'Europe'
CUL={'Italian':'Italy','French':'France','Dutch':'Netherlands','Flemish':'Flanders','English':'England','German':'Germany','Belgian':'Belgium','Netherlandish':'Flanders','Greek':'Spain','Romano-Egyptian':'Egypt','Belgian':'Belgium','British':'England','Scottish':'Scotland','Swiss':'Switzerland','Spanish':'Spain'}
def macro(c):
    if c=='Egypt': return 'Africa, Oceania & Indigenous Americas'
    return {'Ethiopia':'Africa, Oceania & Indigenous Americas','Armenia':'Near East & South Asia','Iran':'Near East & South Asia','Byzantine Empire':'Near East & South Asia','Peru (Viceroyalty)':'Americas'}.get(c,'Europe')
def clean_name(x):
    x=re.sub(r'^and\s+','',x.strip()); x=re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)\s*$','',x).strip()
    x=re.sub(r'^Completed by','completed by',x); return x
NAMES={'Pisanello':'Pisanello'}
def maker(r):
    parts=[m['desc'] for m in r['makers'] if m['desc']] or ([r['producer']] if r['producer'] else [])
    if not parts or parts[0].startswith('Unknown'): return 'Maker unknown'
    ns=[]
    for p in parts:
        n=clean_name(p)
        if n not in ns: ns.append(n)
    if len(ns)==1: return ns[0]
    if ns[1].startswith('or '): return ns[0]+' '+ns[1]
    return ', '.join(ns[:-1])+' and '+ns[-1]
def year(dl):
    a=re.findall(r'A\.D\. (\d{2,3})(?:–(\d{2,3}))?',dl)
    if a: ys=[int(x) for x in a[0] if x]; return sum(ys)//len(ys)
    m=re.findall(r'(\d{4})',dl)
    if m: ys=[int(x) for x in m[:2]]; return sum(ys)//len(ys)
    c=re.search(r'(\d+)(st|nd|rd|th) century',dl); n=int(c.group(1))*100-50
    if 'late' in dl: n+=30
    if 'early' in dl or 'first quarter' in dl: n-=30
    if 'third quarter' in dl: n+=12
    return n
def med(m):
    m=re.split(r',? (?:on paper )?bound\b',m)[0]; m=re.sub(r',? on (?:paper|parchment)$',lambda x:x.group(0),m)
    return m.strip().rstrip(',')
def parentname(r):
    if not r['parent']: return ''
    return re.sub(r'\s*\((?:[^()]|\([^()]*\))*\)\s*$','',r['parent'][0]).strip()
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); out=[]; desc=[]
for r in R:
    if r['page'] in srcs: print('ALREADY',r['title']); continue
    subj,mood,see=A[r['n']]
    art=maker(r); art={'Titian (Tiziano Vecellio)':'Titian','Giulio Romano (Giulio Pippi)':'Giulio Romano','El Greco (Domenico Theotokopoulos)':'El Greco','Jean-Antoine Watteau':'Antoine Watteau','Francisco José de Goya y Lucientes (Francisco de Goya)':'Francisco de Goya','Sir David Wilkie, R.A.':'Sir David Wilkie'}.get(art,art); t=r['title'].split(' (recto)')[0].replace("['The Nightmare']","('The Nightmare')").strip(); pn=parentname(r)
    if key(t,art) in have and pn: t=f'{t}, from the {pn}' if not pn.lower().startswith(('leaf','cutting','two','six','fifteen','miniatures','historiated')) else f'{t}, {pn[0].lower()+pn[1:]}'
    if key(t,art) in have: t=f"{t}, {r['acc']}"
    assert key(t,art) not in have,(t,art); have.add(key(t,art))
    dl=r['date'].replace(' ?','?').replace('begun after 1234–completed before 1262','begun after 1234, completed before 1262'); y=year(r['date'])
    assert y<=1930
    import re as _re; _m=_re.search(r'\((?:Attributed to )?([A-Z][a-z]+)',(r['producer'] or '')); c=CUL.get(r['culture'] or (_m.group(1) if _m else ''),'Europe'); n0+=1; vid=f'VAULT-{n0}'
    base=r['img'].split('/full/')[0]
    rec={'id':vid,'itemType':'art','title':t,'artist':art,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':c,'medium':med(r['medium']),'subjectShort':subj,'emotionShort':mood,'macroRegion':macro(c),'macroMedium':'Drawing',
      'imageUrl':base+'/full/!1200,1200/0/default.jpg','highResUrl':base+'/full/max/0/default.jpg','sourceUrl':r['page'],'museum':'J. Paul Getty Museum, Los Angeles',
      'note':'','noteSource':r['page'],'noteRev':4,'iconicScore':225,
      'searchTags':('drawing getty '+art.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' '+pn.lower())[:400],'isSeed':True,'audit':'verified','grow':'getty4',
      'rights':'Public domain (Getty Open Content). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if r['dims']: rec['dimensions']=r['dims']
    if not rec['medium']: rec['mediumBlank']=True
    if ';' in r['place'] and ' or ' in r['place']: rec['region']=' or '.join(dict.fromkeys(country(x) for x in r['place'].split(';')))
    an=(f"Getty drawings round, 5 Dec 2026 (the run to 20,000): drawings, watercolours and pastels chosen by eye from the J. Paul Getty Museum's drawing records with images not yet on the site, colour and strong sheets first (the paper watchout). "
        f"Title, maker, date, place, medium and size from the Getty's own record ({r['disp'] or r['acc']}) via its Linked Art data; the record's rights statement is No Copyright (Open Content). "
        f"Holder's title: {r['title']}. Holder's maker line: {r['producer'] or '; '.join(m['desc'] or '' for m in r['makers'])}. Place: {r['place'] or 'not given'}.")
    if pn: an+=f" Part of: {r['parent'][0]}."
    if not re.search(r'\d{4}',r['date']) or '–' in r['date'] or 'century' in r['date']: an+=f" The year used for the timeline ({y}) is a rough placing within the holder's date."
    rec['auditNote']=an+" Image looked at on a contact sheet from the holder's IIIF file, then again larger."
    im=Image.open(f"big/{r['k']}.jpg"); rec['ar']=round(im.size[0]/im.size[1],3)
    out.append(rec); desc.append({'id':vid,'d':see})
    if APPLY: Image.open(f"big/{r['k']}.jpg").convert('RGB').save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
for x in out: print(x['id'],'|',x['title'][:60],'|',x['artist'][:50],'|',x['dateLabel'],'|',x['region'],'|',x['medium'][:40])
print(len(out))
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/getty4.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
