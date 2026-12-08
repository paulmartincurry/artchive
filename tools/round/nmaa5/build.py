# NMAA round five, 8 Dec 2026. Reads /home/claude/r185 (fresh NMAA pull).
import json,re,sys,unicodedata
from PIL import Image
RD='/home/claude/r185'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
DROP={289}
F=[k for k in json.load(open(f'{RD}/picks.json')) if k not in DROP]; C={p['k']:p for p in json.load(open(f'{RD}/pool1.json'))}
RR=json.load(open(f'{RD}/nmaa.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def fold(x): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower())
SITE={}
for w in d:
    if w['itemType']=='art': SITE.setdefault(fold(w['artist']),w['artist'])
CJK=re.compile(r'[　-ヿ㐀-鿿＀-￯（）]+')
YM={1543:20,4434:100,4370:-250,4360:-1325,2584:-550}
DLFIX={}
TITLEFIX={}
REGFIX={3415:'England (London)',3018:'England (London)',2115:'Italy (Venice)',4026:'Netherlands (Amsterdam)',597:'England',385:'England',2522:'England',1041:'England (London)',3790:'England (London)',1222:'England (London)',85:'England (London)',3117:'England (Southend)',3798:'Syria (Raqqa)'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def cy(n,part=None):
    b=(int(n)-1)*100
    return {'early':b+20,'late':b+80,'mid':b+50,'first half':b+25,'second half':b+75,'2nd half':b+75}.get(part,b+50)
def year(t):
    t=t.lower()
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[0-9]{3}|[3-9][0-9]{2})(?!\d)',t)]
    if ys: return (min(ys)+max(ys))//2
    cs=[cy(n,p.strip() or None) for p,n in re.findall(r'(early|late|mid|first half|second half|2nd half)?\s*-?\s*(\d{1,2})(?:st|nd|rd|th)',t)]
    return (min(cs)+max(cs))//2 if cs else None
def macro(ty,t):
    if 'Print' in ty: return 'Print & Woodcut'
    if 'Costume and Textile' in ty: return 'Diagram, Cyanotype & Textile'
    if 'Sculpture' in ty or re.search(r'Head|shrine',t): return 'Sculpture & Metalwork'
    if ty & {'Painting','Drawing','Calligraphy','Album','Manuscript'}: return 'Painting'
    return 'Craft & Object'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=RR[k]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    raw_t=re.sub(r'<.*?>','',dn['title']['content'])
    t=TITLEFIX.get(k) or re.sub(r'\s+',' ',CJK.sub('',raw_t)).strip()
    names=[(x['label'],x['content']) for x in ft.get('name',[])]
    arts=[c for l,c in names if l=='Artist']
    rawn=' | '.join(f'{l}: {c}' for l,c in names)
    if not arts or re.match(r'(Formerly|Traditionally) attributed',arts[0]): artist='Maker unknown'
    else:
        nm=re.sub(r'\s*\([^)]*\)\s*$','',CJK.sub('',arts[0])).strip(); nm=re.sub(r'\s+',' ',nm).replace('Attributed here to','Attributed to')
        m=re.match(r'(Attributed to|Probably by|Signature of) (.*)',nm)
        base=m.group(2) if m else nm; base=SITE.get(fold(base),base)
        artist=(m.group(1)+' '+base) if m else base
    acc=p['acc']
    if key(t,artist) in have: t=f"{t}, {acc}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    dates=[x['content'] for x in ft.get('date',[]) if x['label']=='Date']; per=[x['content'] for x in ft.get('date',[]) if x['label']=='Period']
    dl=dates[0].strip(); ys=[int(y) for y in re.findall(r'(?<!\d)\d{3,4}(?!\d)',dl)]
    if ys and max(ys)-min(ys)>60 and per: dl=f"{per[0].split(',')[0]} ({dl.replace('-','–')})"
    dl=DLFIX.get(k) or re.sub(r'\s*[–-]\s*','–',re.sub(r'\bca\.\s*','c. ',dl)).replace('early19th','early 19th'); dl=dl if dl.startswith('c. ') else dl[0].upper()+dl[1:]
    ym=YM.get(k) or year(dates[0]); assert ym is not None and ym<=1930,(k,dl)
    place=' '.join(x['content'] for x in ft.get('place',[]))
    reg=REGFIX.get(k) or next((c for c in ('India','Japan','China','Iran','Korea') if c in place),place)
    mac='Africa, Oceania & Indigenous Americas' if reg=='Egypt' else 'Europe' if reg.split(' (')[0] in ('England','Italy','Netherlands') else 'Americas' if reg.startswith('United States') else 'East & Inner Asia' if reg in ('Japan','China','Korea') else 'Near East & South Asia'
    med=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x['label']=='Medium').strip(); med=med[0].upper()+med[1:] if med else ''
    dims=[x['content'] for x in ft.get('physicalDescription',[]) if x['label']!='Medium']
    ty={x['content'] for x in ft.get('objectType',[])}
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://asia.si.edu/object/{acc}/'
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':macro(ty,t),
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'National Museum of Asian Art, Smithsonian Institution, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' freer national museum of asian art smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'nmaa5',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if dims:
        m=re.search(r'([\d.]+\s*[×x]\s*[\d.]+(?:\s*[×x]\s*[\d.]+)?)\s*cm',dims[0])
        if m: rec['dimensions']=re.sub(r'\s*[×x]\s*',' × ',m.group(1))+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"NMAA round five, 8 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the National Museum of Asian Art's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. Holder's title: {raw_t}. Holder's names: {rawn or 'none'}. Holder's date: {' | '.join(x['content'] for x in ft.get('date',[]))}.")
    if artist=='Maker unknown' and arts: note+=" The holder gives the old attribution only as former or traditional, so the label says Maker unknown."
    if len(dims)>1 or (dims and 'overall' not in dims[0] and '(' in dims[0].split(':')[0]): note+=f" Size given is the holder's first measurement ({dims[0].split(':')[0]})."
    if not re.search(r'\d{3,4}',dl) or (ys and max(ys)-min(ys)>60): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site found no repeat (nearest NEAREST)."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:28],dl,ym,reg,rec.get('dimensions',''))); desc.append({'id':vid,'d':see})
    srcs[vid]='\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('notes',[]) if x['label'] in ('Description','Label','Provenance','Inscriptions','Exhibition Label','Gallery Label','School/Tradition'))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/nmaa5.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); print('APPLIED')
