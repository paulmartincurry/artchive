# Minneapolis round seven, 6 Dec 2026: sheets 17-23 of round two's pool (off-view objects with curator text).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r183'; exec(open(RD+'/ann12.py').read())
YM={'5178':1850,'164':950,'122129':1675,'46358':1050,'1752':810,'897':1100,'23172':1700,'818':1050,'9882':1050,'68565':1550,'26409':1750,'122384':1150,'4683':150,'6165':1615,'96073':1715,'154':1450,'17453':1100,'38358':1765,'13445':1615,'118214':1825,'109258':1700,'816':1050,'122083':1685,'1090':1150,'1305':1745,'14955':1755,'127128':1200,'4300':850,'3241':1729,'1110':1300,'797':1845,'28771':400,'127611':1450,'9392':1250,'1804':1750,'147176':1550,'123526':1785,'8436':1150,'1985':100,'10198':1807,'185':1150,'35547':1862,'8633':1784,'684':1850,'90695':800,'1593':1726,'756':250}
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/ids12.json')); C={v['id']:v for v in json.load(open(RD+'/cand.json'))}; ids=[i for i in ids if i in A]
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={'5178':'Maker unknown','1752':'Maker unknown','127611':'Maker unknown','1804':'Maker unknown','26409':'Doccia Porcelain Manufactory','10198':'Christophe-Ferdinand Caron for the Sèvres Porcelain Factory','147176':'Workshop of Paul Preuning','756':'Maker unknown','1110':'Maker unknown','1090':'Maker unknown'}
UNKNOWN=re.compile(r"(artist$|^(Germany|France|England|Norway|Israel|India|China|Japan|Persia|Italy|United States|Solomon Islands|Unidentified|Tibet|Roman|Syria|Costa Rica|Sudan))")
def maker(v):
    i=v['id']
    if i in MAKER: return MAKER[i]
    a=(v.get('artist') or '').strip()
    if UNKNOWN.search(a.split(';')[0].strip()): return 'Maker unknown'
    return re.sub(r'^(Sculptor|Painter|Artist|Calligrapher|Manufacturer): ','',a.split(';')[0]).strip()
def region(v):
    NP={'5178':('Korea',E),'1752':('Cambodia (Khmer)',S_),'127611':('Thailand (Lan Na)',S_),'1804':('Tibet or Nepal',E),'1090':('Iran (Seljuk)',S_),'1110':('Iran (Ilkhanid)',S_),'756':('Mexico (Nayarit)',A_),'23172':('Spain',U),'147176':('Germany (Nuremberg)',U),'26409':('Italy',U),'10198':('France',U)}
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
TITLE={'10602':'Tiger, left of the pair Dragon and Tiger','118223':'God of Wind Caught by a Hawk','772':'Saint-Séverin No. 2'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];mp={}
os.makedirs(f'{RD}/nw12/src',exist_ok=True)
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
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia12',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round ten, 8 Dec 2026 (overnight run toward 20,000 art: paintings with curator text from the paintings-only sheets). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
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
    open(f'{RD}/nw12/src/{vid}.txt','w').write(hdr+open(f'{RD}/t/{i}.txt').read())
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(mp,open(f'{RD}/nw12/map.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mia12.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
