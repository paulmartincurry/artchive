# Minneapolis round five, 6 Dec 2026: lower-ranked sheets of round two's pool (off-view objects with curator text).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r130'; exec(open(RD+'/ann.py').read())
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final.json')); C={v['id']:v for v in json.load(open('/home/claude/r102/cand.json'))}
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={66479:'Tōshūsai Sharaku',68511:'Keisai Eisen',127871:'Tsukioka Yoshitoshi',64024:'Utagawa Hiroshige',62187:'Utagawa Hiroshige',61216:'Utagawa Hiroshige',
 76030:'Hendrik Hondius',4881:'Tung Wen',780:'After a design attributed to Laurent Guyot (Faubourg Saint-Marcel manufactory)',776:'After a design by Antoine Caron (Faubourg Saint-Marcel manufactory)',
 1947:'Édouard Vuillard',79203:'Torii Kiyomitsu',118450:'Attributed to Yamamoto Shunshō VI',119132:'Shōka',60509:'Owen Jones (designer); Jackson & Graham',
 81267:'Utagawa Toyokuni',1322:'Attributed to the Painter of Vatican 359',45522:'Wang Shihong',117851:'Kamisaka Sekka and Itō Tōzan II',8206:'Torii Kiyonaga',
 8720:'Kitagawa Utamaro',62424:'Yamakawa Shūhō',106620:'Cushing & White',67844:'Katsukawa Shunchō',42443:'Kōno Bairei',22526:"Katsukawa Shun'ei",
 125395:'James Tissot',104139:'Francisco de Goya',110043:'Georges Paul Leroux',25890:'Jeremiah Gurney',5579:'Samuel Bourne',13134:'J. M. W. Turner'}
UNKNOWN=re.compile(r"^(Germany|France|Flanders|England|Russia|Tibet|Sweden|Egypt|Uzbekistan|India|China|Japan|Maya artist|Woodlands artist|Kalabari|Guro|Tuareg|Yup'ik|A'aninin|Apsáalooke|Unidentified)")
def maker(v):
    i=v['id']
    if i in MAKER: return MAKER[i]
    a=(v['artist'] or '').strip()
    if UNKNOWN.search(a): return 'Maker unknown'
    return re.sub(r'^(Sculptor|Painter|Artist|Calligrapher|Manufacturer): ','',a.split(';')[0]).strip()
def region(v):
    c=v['country'] or ''; i=v['id']
    NAT={2866:"Yup'ik, Alaska",111380:'Great Lakes or Woodlands, North America',46388:"A'aninin (Gros Ventre), North America",90963:'Apsáalooke (Crow), North America'}
    if i in NAT: return NAT[i],A_
    if i==759: return 'Mexico (Maya)',A_
    if i==98827: return 'Guatemala (San Pedro Sacatepéquez)',A_
    if c in ('Nigeria',"Côte d'Ivoire",'Algeria','Sudan'): return {'Algeria':'Sahara (Tuareg)'}.get(c,c),A_
    if i==131401: return 'India (Goa)',S_
    if i==613: return 'Flanders (Tournai)',U
    if i==2032: return 'Nigeria (Kalabari)',A_
    if c in ('China','Japan','Tibet'): return c,E
    if c=='Uzbekistan': return c,E
    if c=='India': return 'India (Kashmir)' if i==538 else 'India',S_
    if c=='Egypt': return 'Egypt (Mamluk)',S_
    if c=='England' and i==5579: return 'India (Tiruchirappalli)',S_
    if c=='United States': return c,M_
    if c=='Belgium, France': return 'Flanders or France',U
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
TITLE={135749:'Le Rire, New Series No. 166 (7 April 1906)',42443:'Sparrow on a Wisteria Branch',117851:'Brazier with hydrangea design',104139:'Al toro y al aire darles calle (Make Way for Bulls in the Air)'}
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
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia5',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round five, 6 Dec 2026 (run to 20,000). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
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
    open('/home/claude/vis/desc/mia5.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
