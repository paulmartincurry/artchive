# Minneapolis round seven, 6 Dec 2026: sheets 17-23 of round two's pool (off-view objects with curator text).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r183'; exec(open(RD+'/ann13.py').read())
YM={"122107": 1450, "8610": 1630, "121131": 1500, "8568": 1600, "10339": 1770, "116531": 1250, "118075": 1810, "122124": 1660, "117158": 1480, "122111": 1550, "143595": 1600, "1212": 993, "2539": 1810, "31143": 1500, "120670": 1815, "17462": 952, "118480": 1650, "99414": 1650, "120161": 1885, "117178": 1800, "118432": 1785, "99399": 1525, "90490": 1835, "10603": 1570, "1602": 1570, "116849": 1875, "118219": 1835, "60017": 1450, "32419": 1770, "122100": 1500, "122101": 1500, "4456": 1100, "804": 750, "514": 100, "31222": 1050, "1483": -450, "163": 1200, "693": 1300, "89932": 1680, "700": 1450, "3914": 1150, "17258": 1250, "5371": 550, "82769": 1100, "82959": 1450, "4454": 1500, "513": 50, "120429": 1505, "106978": 1905, "1806": 1565, "146794": 1652, "142695": 1685, "1582": 1470, "1581": 1470, "1610": 1460, "157": 1300}
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/ids13.json')); C={v['id']:v for v in json.load(open(RD+'/cand.json'))}; ids=[i for i in ids if i in A]
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={"8610": "Attributed to Kano Naonobu", "117158": "Attributed to Kenkō Shōkei", "5475": "Zhang Fengyi, Chen Jiayan, Yuan Shangtong, Wu Ling and others", "99399": "Geiai", "122100": "Yōgetsu", "122101": "Yōgetsu", "704": "Antoine-Joseph Chappuis for the Sèvres Porcelain Manufactory", "40439": "Carl Frederick Liisberg for Royal Copenhagen", "82769": "Maker unknown", "4456": "Maker unknown"}
UNKNOWN=re.compile(r"(artist$|^(?:Germany|France|England|Norway|Israel|India|China|Japan|Persia|Italy|United States|Solomon Islands|Unidentified|Tibet|Roman|Syria|Costa Rica|Sudan|Khmer \(Cambodia\))\b)")
def maker(v):
    i=v['id']
    if i in MAKER: return MAKER[i]
    a=(v.get('artist') or '').strip()
    if UNKNOWN.search(a.split(';')[0].strip()): return 'Maker unknown'
    return re.sub(r'^(Sculptor|Painter|Artist|Calligrapher|Manufacturer): ','',a.split(';')[0]).strip()
def region(v):
    NP={'4456':('Thailand (Khmer)',S_),'1212':('Iran',S_),'1483':('Greece (Athens)',U),'693':('Peru (Chimú)',A_),'700':('Peru (Inca)',A_),'17258':('Peru (Nasca)',A_),'3914':('Ancestral Pueblo, North America',A_),'40439':('Denmark',U),'1733':('Italy (Rome)',U)}
    if v['id'] in NP: return NP[v['id']]
    c=v.get('country') or ''; i=v['id']; a0=(v.get('artist') or '').split(';')[0].strip()
    P={'1198':'Iran','606':'Iran (Ilkhanid)','448':'England (London)','4829':'India (Deccan)','4230':'India (Kangra)','5450':'India (Jain)','4227':'Tibet (Tashilhunpo)','12995':'Tibet','5176':'Korea','742':'Costa Rica','755':'Mexico (Nayarit)','4293':'Blackfoot (Pikuni), North America','4289':'Arapaho or Cheyenne, North America','129701':'Sudan (Mahdist)','12931':'Tibet','31188':'Tibet','1700':'Roman Empire','1701':'Egypt (Roman period)','1823':'Syria',32459:'Costa Rica (Guanacaste)',21954:'Guatemala or Mexico (Maya)',12983:'Guatemala or Mexico (Maya)',75996:'Mexico (Colima)',3332:'Costa Rica (Nicoya)',4558:'Peru (Inca)',
       118991:'Gabon (Lumbo)',3493:'Angola or Congo (Chokwe)',2894:'Cameroon (Bamum)',4042:'Solomon Islands (Santa Cruz)',128386:'Morocco (Amazigh)'}
    if i in P: return P[i],A_
    if c in ('United States','Canada') and a0.endswith('artist'): return a0[:-7]+', North America',A_
    if i in ('4829','4230','5450'): return P[i],S_
    if i in ('4227','12995','5176'): return P[i],E
    if c in ('China','Japan','Tibet','Korea'): return c,E
    if i in ('1701',): return P[i],A_
    if i in ('129701',): return P[i],A_
    if i in ('1700','1823'): return P[i],U if i=='1700' else S_
    if i in ('1198','606'): return P[i],S_
    if i=='448': return P[i],U
    if i==16995: return 'Herat, Afghanistan (Timurid)',S_
    if c in ('India','Iran','Israel'): return {'Iran':'Iran (Safavid)'}.get(c,c),S_
    if c in ('United States','Mexico'): return c,M_
    if c=='England, France': return 'France',U
    return c,U
def macro(cl):
    if cl.startswith('Paintings'): return 'Painting'
    if 'Textile' in cl or 'Clothing' in cl: return 'Diagram, Cyanotype & Textile'
    if 'Drawing' in cl or 'Print' in cl or 'Book' in cl or 'Manuscript' in cl or 'Calligraphy' in cl or 'Photograph' in cl or 'Works on Paper' in cl: return 'Scroll & Paper'
    return 'Sculpture & Metalwork'
def died(v):
    m=re.findall(r'(1[89]\d\d|20\d\d)',v.get('life_date') or '')
    return int(m[-1]) if len(m)>=2 else None
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artsmia' in w.get('sourceUrl','')}
TITLE={'118075':'Dragon in Tempest, right of the pair Dragon and Tiger in Tempest','118480':'Scenes from the Tale of Genji, left screen of a pair','143595':'Sail boats on Yodo River in Fushimi'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];mp={}
os.makedirs(f'{RD}/nw13/src',exist_ok=True)
for i in ids:
    v=C[i]; subj,mood,see,tags,score=A[i]; assert str(i) not in srcs,i
    t=TITLE.get(i) or re.sub(r'\s+',' ',re.sub(r'<.*?>','',v['title'])).strip(); artist=maker(v)
    if key(t,artist) in have: t=f"{t}, {v['accession_number'].split(',')[0].split(' ')[0]}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    dl=clean_date(v['dated']); dd2=re.sub(r'(\d\d)(\d\d)\s*[–-]\s*(\d\d)\b(?!\d)',lambda m:m.group(1)+m.group(2)+'–'+m.group(1)+m.group(3),v['dated'] or ''); ym=YM.get(i) or year(dd2); assert ym and ym<=1930,(i,dl)
    reg,mac=region(v); mm=macro(v['classification'] or '')
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://collections.artsmia.org/art/{i}'; mp[vid]=i
    med=re.sub(r'<.*?>','',v['medium'] or '').replace('\r\n','; ').replace('\n','; ').strip(); med=med[0].upper()+med[1:] if med else ''
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if mm.startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':f'https://1.api.artsmia.org/800/{i}.jpg','highResUrl':f'https://1.api.artsmia.org/full/{i}.jpg','sourceUrl':url,'museum':'Minneapolis Institute of Art','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia13',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round thirteen, 8 Dec 2026 (overnight run toward 20,000 art: the last general sheets of round eight\'s pull, s1056 to s1344). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
          f"the museum marks the image Public Domain. Holder's maker line: {v['artist']}{' ('+v['life_date']+')' if v.get('life_date') else ''}.")
    if artist=='Maker unknown': note+=f" Holder's culture or place: {v.get('culture') or v['artist']}."
    if i in TITLE: note+=f" Holder's title: {v['title']}."
    dy=died(v)
    if dy and dy>1930: note+=f" The maker died in {dy}; the work is dated 1930 or earlier and the free tier rests on the museum's Public Domain mark and the date: take down at once if a rights holder asks."
    if i in YM and not re.search(r'\d{4}',v['dated'] or ''): note+=" The holder dates it by century or period; yearNum is a rough placing for the timeline."
    im=Image.open(f'{RD}/m800/{i}.jpg').convert('RGB')
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."; rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:28],dl,ym,reg[:18],mm[:6])); desc.append({'id':vid,'d':see})
    hdr=f"Title: {v['title']}\nMaker: {v['artist']}\nDate: {v['dated']}\nMedium: {v['medium']}\n\n"
    open(f'{RD}/nw13/src/{vid}.txt','w').write(hdr+open(f'{RD}/t/{i}.txt').read())
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(mp,open(f'{RD}/nw13/map.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mia13.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
