# Rijksmuseum paintings round two, 5 Dec 2026: 111 paintings made by 1930 not yet on the site, from the museum's Linked Art data.
import json,re,sys
from PIL import Image
RD='/home/claude/r118'; exec(open(RD+'/ann3.py').read())
APPLY='--apply' in sys.argv
pk=json.load(open(f'{RD}/picks.json')); R={json.loads(l)['id']:json.loads(l) for l in open(f'{RD}/recs.jsonl')}; I=json.load(open(f'{RD}/imgs.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def datefix(x):
    x=x.strip(); x=re.sub(r'^na ','after ',x); x=re.sub(r'\bca\.\s*','c. ',x); x=re.sub(r'\s*-\s*','–',x)
    m=re.match(r'^(\d{4})–(\d\d)–(\d\d)$',x)
    if m: x=m.group(1)
    m=re.match(r'^c\. (\d{4})–c\. (\d{4})$',x)
    if m: x=f'c. {m.group(1)}–{m.group(2)}'
    return x
def yr(t): m=re.match(r'(-?\d{1,4})',t or ''); return int(m.group(1))
def maker(r):
    for p in r['prodrefs']:
        if re.search(r'[a-z]',p) and not re.search(r'\b(toegeschreven|vermeld|eigenhandig|werkplaats|navolger|omgeving|kring)\b',p):
            m=re.sub(r'\s*\((signed by artist|mentioned on object|dated by artist|monogrammed by artist)[^)]*\)','',p).strip()
            m=re.sub(r'^attributed to ','Attributed to ',m); m=re.sub(r'^workshop of ','Workshop of ',m); m=re.sub(r'^circle of ','Circle of ',m); m=re.sub(r'^follower of ','Follower of ',m)
            m=re.sub(r'^possibly ','Possibly ',m)
            m=re.sub(r'^anoniem.*$','Maker unknown',m); m=re.sub(r'^manier van ','Manner of ',m); m=re.sub(r'^atelier van ','Workshop of ',m); m=re.sub(r'^school of ','School of ',m)
            if 'rejected attrib' in m: m='Maker unknown'
            return m
    ms=[x for x in r['makers'] if x.lower()!='anonymous']
    return ms[0] if ms else 'Maker unknown'
def medium(m):
    m=[re.sub(r'\s*\((material|metal|alloy|plant material|mineral|textile|coating|hardwood|wood)\)','',x) for x in m]
    m=list(dict.fromkeys(m)); t=(m[0][0].upper()+', '.join(m)[1:]) if m else ''
    return {'Canvas, oil paint (paint)':'Oil on canvas','Panel, oil paint (paint)':'Oil on panel','Copper, oil paint (paint)':'Oil on copper','Canvas, panel, oil paint (paint)':'Oil on canvas on panel','Panel, wood, oil paint (paint)':'Oil on panel','Canvas, tempera':'Tempera on canvas'}.get(t,t)
def dims(r):
    for t,l in r['texts']:
        mm=re.search(r'height ([\d.]+) cm x width ([\d.]+) cm',t)
        if mm and 'buitenmaat' not in t and 'outer' not in t: return f'{mm.group(1)} × {mm.group(2)} cm'
def medtext(r):
    for t,l in r['texts']:
        if re.match(r'^(oil|tempera|watercolou?r|gouache)',t) and ' op ' not in t: return t[0].upper()+t[1:]
    return ''
MAC={'Ottoman Empire':'Near East & South Asia','Java':'East & Inner Asia'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];idmap={}
for k in sorted(A):
    i=pk[k]; r=R[i]; reg,subj,mood,see,tags=A[k]
    en=[n for n,l in r['names'] if 'aat/300388277' in str(l)]; nl=[n for n,l in r['names'] if 'aat/300388256' in str(l)]
    t=(en[0] if en else r['names'][0][0]).strip(); t=re.sub(r'^"|"$','',t)
    t={24:'Portraits of Giuliano and Francesco Giamberti da Sangallo',56:'The Tower Lane at Laren (De Torenlaan te Laren)',97:'Madonna (Mater Dolorosa)',100:'Engelbert II of Nassau',107:"The Building of the 'Argo'",41:'A Hermit in Prayer',11:"Office of the Notary (Intendant's Office)"}.get(k,t)
    mk=maker(r)
    dl=datefix(r['date']); y0,y1=yr(r['beg']),yr(r['end']); ym=(y0+y1)//2; assert y1<=1930,(k,dl)
    if key(t,mk) in have: t=f'{t}, {r["acc"]}'
    assert key(t,mk) not in have,(k,t); have.add(key(t,mk))
    n0+=1; vid=f'VAULT-{n0}'; idmap[i]=vid
    img=I[i]; acc=r['acc']; url=f'https://www.rijksmuseum.nl/en/collection/{acc}'
    med=medtext(r) or medium(r['mats'])
    mac=MAC.get(reg,'Europe')
    rec={'id':vid,'itemType':'art','title':t,'artist':mk,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Painting',
      'imageUrl':img.replace('/full/max/','/full/960,/'),'highResUrl':img,'sourceUrl':url,'museum':'Rijksmuseum, Amsterdam','note':'','noteSource':url,'noteRev':4,'iconicScore':225,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' '+mk.lower()+' rijksmuseum amsterdam')[:400],'isSeed':True,'audit':'verified','grow':'rijks4',
      'rights':'Public domain (Rijksmuseum). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if not en and nl: rec['titleOriginal']=nl[0]
    dm=dims(r)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Rijksmuseum paintings round two, 5 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the Rijksmuseum's own Linked Art record ({acc}, https://id.rijksmuseum.nl/{i}); the image is the museum's IIIF file, public domain. "
          f"Holder's titles: {' | '.join(n for n,l in r['names'])}. Holder's maker lines: {' | '.join(r['prodrefs']) or ', '.join(r['makers']) or 'none given'}. Holder's date: {r['date']}.")
    if not en: note+=" The English title is Claude's translation of the holder's Dutch title (kept in brackets and in titleOriginal), per Paul's call of 1 Dec 2026."
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is the middle of the holder's date range."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/m500/{i}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,k,t[:50],mk[:30],dl,med[:25],dm)); desc.append({'id':vid,'d':see})
    if APPLY: im.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
json.dump(idmap,open(f'{RD}/idmap.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/rijks4.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    print('APPLIED')
