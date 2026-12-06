# Minneapolis round seven, 6 Dec 2026: sheets 17-23 of round two's pool (off-view objects with curator text).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r133'; exec(open(RD+'/ann_h.py').read()); A={}
for _f in 'abcdef': exec(open(f'{RD}/ann_{_f}.py').read())
YM={131483:1700,31236:1250,60547:1650,27867:1850,124196:1880,114488:1850,62657:1450,4331:1250,122492:1750,5812:1650,3513:1710,118991:1880,42485:1870,4698:700,31228:1250,96510:1550,40661:1750,121538:1880,127616:1750,3723:1810,3332:1300,21954:1200,119337:1880,128386:1880,5094:975,1373:1350,118463:1275,2894:1880,81317:1610,125025:1650,12983:600,75996:800,32459:950,118451:1790,9896:1440,28469:1550,2617:1690,12130:1690,3343:1760,30631:1760,4558:1500,104837:1865,106550:1825,66455:1840,4570:1825}
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/ids.json')); C={v['id']:v for v in json.load(open('/home/claude/r102/cand.json'))}
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={16995:'Maker unknown',63113:'Charles Rennie Mackintosh and Margaret Macdonald Mackintosh',110065:"Iliazd (Il'ia Zdanevich)",5741:'William Day Gates',10028:'Frank Lloyd Wright',
 12830:'Julius Dessoir',10024:'Grant Wood and Kristoffer Haga',2802:'Christophe-Ferdinand Caron, Sèvres Porcelain Manufactory',91467:'Anna Pottery',4807:'Alexander Morton',42402:'Nakamura Nagaharu',
 54021:'Maker unknown',66987:'Maker unknown',42440:'Kagyo',37614:'Keisai Eisen',40883:'WMF (Württembergische Metallwaren Fabrik)',45802:'Martin Brothers Pottery'}
UNKNOWN=re.compile(r"(artist$|^(Germany|France|England|Norway|Israel|India|China|Japan|Persia|Italy|United States|Solomon Islands|Unidentified))")
def maker(v):
    i=v['id']
    if i in MAKER: return MAKER[i]
    a=(v['artist'] or '').strip()
    if UNKNOWN.search(a.split(';')[0].strip()): return 'Maker unknown'
    return re.sub(r'^(Sculptor|Painter|Artist|Calligrapher|Manufacturer): ','',a.split(';')[0]).strip()
def region(v):
    c=v['country'] or ''; i=v['id']; a0=(v['artist'] or '').split(';')[0].strip()
    P={32459:'Costa Rica (Guanacaste)',21954:'Guatemala or Mexico (Maya)',12983:'Guatemala or Mexico (Maya)',75996:'Mexico (Colima)',3332:'Costa Rica (Nicoya)',4558:'Peru (Inca)',
       118991:'Gabon (Lumbo)',3493:'Angola or Congo (Chokwe)',2894:'Cameroon (Bamum)',4042:'Solomon Islands (Santa Cruz)',128386:'Morocco (Amazigh)'}
    if i in P: return P[i],A_
    if c in ('United States','Canada') and a0.endswith('artist'): return a0[:-7]+', North America',A_
    if c in ('China','Japan'): return c,E
    if i==16995: return 'Herat, Afghanistan (Timurid)',S_
    if c in ('India','Iran','Israel'): return {'Iran':'Iran (Safavid)'}.get(c,c),S_
    if c in ('United States','Mexico'): return c,M_
    if c=='England, France': return 'France',U
    return c,U
def macro(cl):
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
TITLE={131973:'Sailboats on a Lake',42402:'Boating Party',110065:'Lidantiu as a Beacon (Ledentu as a Beacon)'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];mp={}
os.makedirs(f'{RD}/nw/src',exist_ok=True)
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
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia7',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round seven, 6 Dec 2026 (run to 20,000). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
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
    open(f'{RD}/nw/src/{vid}.txt','w').write(hdr+open(f'{RD}/t/{i}.txt').read())
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(mp,open(f'{RD}/nw/map.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mia7.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
