# Minneapolis round four, 5-6 Dec 2026: lower-ranked sheets of round two's pool (off-view objects with curator text).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r128'; exec(open(RD+'/ann.py').read())
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final.json')); C={v['id']:v for v in json.load(open('/home/claude/r102/cand.json'))}
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={1328:'Clemente Maioli (designer); Maria Maddalena della Riviera (weaver)',
 775:'Faubourg Saint-Marcel manufactory (Comans and La Planche)',783:'After a design by Antoine Caron',782:'After a design by Antoine Caron (Faubourg Saint-Marcel manufactory)',
 781:'After a design attributed to Antoine Caron (Faubourg Saint-Marcel manufactory)',3731:'J. & J. G. Low Art Tile Works',710:'Sèvres Porcelain Manufactory',
 122145:"Hon'ami Kōetsu (calligraphy); Tawaraya Sōtatsu (underpainting)",3108:"Minton's",13134:'J. M. W. Turner',4137:'Carleton Watkins',50137:'Auguste Lepère',
 81271:'Attributed to Torii Kiyomasu II',8179:'Torii Kiyomasu II',3347:'Frank Lloyd Wright (designer)',113778:'Attributed to Pellegrino Tibaldi',
 40312:'Attributed to Amédée de Caranza',3210:'Attributed to the Master of the Passion Diptych',3955:'Attributed to Louis-Jean-François Lagrenée',
 1741:'John Frederick Lewis',1686:'Simeon Solomon',118928:'Yamamura Kōka',119645:'Fritz Capelari',83749:'William Ney',124722:'Zhu Yunming',118724:'Ryū Kōbi',
 7805:'Alphonse Mucha',36695:'Jules Chéret',62289:'Itō Shinsui',6101:'Oskar Kokoschka',64229:'Utagawa Hiroshige II',8212:'Kitagawa Utamaro',8176:'Torii Kiyonobu I',
 64225:'Utagawa Hiroshige',45657:'Félix Vallotton',117798:'Kamisaka Sekka',66292:'Katsukawa Shunshō',8169:'Katsukawa Shunkō',109688:'George Bellows',2027:'William Henry Fox Talbot'}
UNKNOWN=re.compile(r'^(Designer: Flanders|Iran|Persia|India|China|Japan|Korea|France|Norway|Syria|United States|Zia Pueblo|Unidentified)')
def maker(v):
    i=v['id']
    if i in MAKER: return MAKER[i]
    a=(v['artist'] or '').strip()
    if UNKNOWN.search(a): return 'Maker unknown'
    return re.sub(r'^(Sculptor|Painter|Artist|Calligrapher|Manufacturer): ','',a.split(';')[0]).strip()
def region(v):
    c=v['country'] or ''; i=v['id']
    if i==4363: return 'Zia Pueblo, New Mexico',A_
    if i in (131397,131487): return 'India (Goa)',S_
    if c in ('China','Japan','Korea'): return c,E
    if c=='India': return 'India (Kashmir)' if i==15312 else 'India',S_
    if c=='Iran': return 'Iran (Persia)',S_
    if c=='Syria': return 'Syria (Damascus)',S_
    if c=='United States': return c,M_
    if c=='Czech Republic': return 'France',U
    return c,U
def macro(cl):
    if 'Textile' in cl or 'Clothing' in cl or 'Sculpture-Casts' in cl: return 'Diagram, Cyanotype & Textile'
    if 'Drawing' in cl or 'Print' in cl or 'Book' in cl or 'Manuscript' in cl or 'Calligraphy' in cl or 'Photograph' in cl or 'Works on Paper' in cl: return 'Scroll & Paper'
    return 'Sculpture & Metalwork'
def died(v):
    m=re.findall(r'(1[89]\d\d|20\d\d)',v.get('life_date') or '')
    return int(m[-1]) if len(m)>=2 else None
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artsmia' in w.get('sourceUrl','')}
TITLE={135744:'Le Rire, No. 235 (6 May 1899)',126922:'Wildflowers and a Grasshopper'}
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
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia4',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round four, 5-6 Dec 2026 (run to 20,000). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
          f"the museum marks the image Public Domain. Holder's maker line: {v['artist']}{' ('+v['life_date']+')' if v.get('life_date') else ''}.")
    if artist=='Maker unknown': note+=f" Holder's culture or place: {v.get('culture') or v['artist']}."
    if i in TITLE: note+=f" Holder's title: {v['title']}."
    dy=died(v)
    if dy and dy>1930: note+=f" The maker died in {dy}; the work is dated 1930 or earlier and the free tier rests on the museum's Public Domain mark and the date: take down at once if a rights holder asks."
    if i==2206: note+=" The museum's text says this version and the Wallace Collection's may be by Houdon's workshop."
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
    open('/home/claude/vis/desc/mia4.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
