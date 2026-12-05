# Minneapolis round two, 5 Dec 2026. Off-view public-domain objects with curator text. Reads /home/claude/r102.
import json,re,sys
from PIL import Image
RD='/home/claude/r102'; exec(open(RD+'/ann.py').read())
exec(open('/home/claude/artchive/tools/round/mia_prov/build.py').read().split('n0=max(')[0].split("A_='Africa")[0].replace("RD='/home/claude/r84'; exec(open(RD+'/ann.py').read())","").replace("ids=json.load(open(f'{RD}/final.json')); C={str(v['id']):v for v in json.load(open(f'{RD}/cand.json'))}",""))
src=open('/home/claude/artchive/tools/round/mia_prov/build.py').read()
for fn in ('def year(','def clean_date(','def dims(','def era('):
    a=src.index(fn); b=src.index('\ndef ',a+5); exec(src[a:b])
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final.json')); C={v['id']:v for v in json.load(open(f'{RD}/cand.json'))}
A_='Africa, Oceania & Indigenous Americas'; E='East & Inner Asia'; S_='Near East & South Asia'; U='Europe'; M_='Americas'
MAKER={5166:'Prelle (designer); Gillow & Co.',3052:'Florence Barton Loring',2796:'Catherine McDonald McMurtrie and Jennie McMurtrie Moore',4646:'Estelle Stuart',
 8887:'After a design by Charles Le Brun',3511:'Kate Harris (designer); William Hutton & Sons',3286:'Wenzel Friedrich',3878:'Della Robbia Pottery, Birkenhead',
 7936:'Alphonse Mucha',61741:'Utagawa Hiroshige',125289:'Rosaura Munoscano, Emiliana Alcazar and Soledad Santaella',45385:'Itō Shinsui',7290:'Henri de Toulouse-Lautrec',
 144593:'Phoebe Anna Traquair',717:'After a design by François Boucher (Beauvais manufactory)',109680:'Alfred Jarry',8001:'May Morris (designer); Morris & Co.',
 21144:'James & Ralph Clews',4731:'Attributed to Carl Krenek',3732:'John Henry Dearle (designer); Morris & Co.',
 784:'After a design by Antoine Caron (Faubourg Saint-Marcel manufactory)',4047:'William Gray Purcell and George Grant Elmslie (designers)',
 778:'Faubourg Saint-Marcel manufactory (Comans and La Planche)',777:'After a design attributed to Henri Lerambert (Faubourg Saint-Marcel manufactory)',
 779:'Faubourg Saint-Marcel manufactory (Comans and La Planche)',8718:'Hosoda Eishi',8220:'Katsushika Hokusai',63197:'Utagawa Hiroshige',
 119894:'Ernst Stöhr',5431:'Alexander Eugène Prignot (designer); Jackson & Graham',2234:'Bonaventura da Montepulciano',1276:'Jens Juel',143313:'Ernest-André Andreas'}
NAMED={18505:'Thomas Gainsborough',4238:'Aloys Wach',106292:'William Murray',117383:'Kameda Bōsai',90883:'Theodore Roussel',103311:'Hippolyte Dominique Berteaux',
 107049:'Edgar Degas',1591:'Robert Henri',111127:'Émile Schuffenecker',128308:'Agnes Harrison Lincoln',37618:'Yashima Gakutei',1640:'Ernst Ludwig Kirchner',124782:'Félix Del Marle'}
LATE={4238:'Wach died in 1940',111127:'Schuffenecker died in 1934',144593:'Traquair died in 1936',8001:'May Morris died in 1938',128308:'Lincoln died in 1954',
 4731:'Krenek died in 1952',3732:'Dearle died in 1932',4047:'Purcell died in 1965 and Elmslie in 1952',45385:'Shinsui died in 1972',7936:'Mucha died in 1939',
 1640:'Kirchner died in 1938',124782:'Del Marle died in 1952'}
def region(v):
    c=v['country'] or ''; cu=v.get('culture'); a=v['artist'] or ''
    if re.search(r'Diné|Lakȟóta|Tsistsistas|Ka.igwu|Dakhóta|Apsáalooke',a): return a.replace(' artist','')+', North America',A_
    if c=='Peru': return 'Peru (Wari)',A_
    if c=='Bolivia': return 'Bolivia (Aymara)',A_
    if c.startswith('Guatemala'): return 'Guatemala or Mexico (Maya)',A_
    if v['id']==1875: return 'Mesoamerica (Maya)',A_
    if c=='Mexico': return 'Mexico',M_
    if c=='United States': return 'United States',M_
    if c in ('China','Japan','Korea','Tibet'): return c,E
    if c in ('India','Iran'): return {'India':'India (Deccan)','Iran':'Iran (Persia)'}[c],S_
    if c=='Tunisia': return 'Tunisia','Africa, Oceania & Indigenous Americas'
    return c.replace('Flanders, France','France or Flanders').replace('Czech Republic','Czech lands'),U
def maker(v):
    i=v['id']
    return MAKER.get(i) or NAMED.get(i) or 'Maker unknown'
def macro(cl):
    if 'Textile' in cl or 'Clothing' in cl or 'Beadwork' in cl or 'Quillwork' in cl: return 'Diagram, Cyanotype & Textile'
    if 'Drawing' in cl or 'Print' in cl or 'Book' in cl or 'Manuscript' in cl or 'Calligraphy' in cl or 'Judaica' in cl: return 'Scroll & Paper'
    return 'Sculpture & Metalwork'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artsmia' in w.get('sourceUrl','')}
TITLE={2228:'Eye-Dazzler Blanket',119894:'Klinger, Beethoven: Fourteenth Exhibition of the Vienna Secession (catalogue)',17031:'Short Coat',5300:'Tunic (Wari)',94707:'Whig Rose Variations Quilt'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in ids:
    v=C[i]; subj,mood,see,tags,score=A[i]; assert str(i) not in srcs,i
    t=TITLE.get(i) or re.sub(r'\s+',' ',re.sub(r'<.*?>','',v['title'])).strip(); artist=maker(v)
    if key(t,artist) in have: t=f"{t}, {v['accession_number'].split(',')[0].split(' ')[0]}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    dl=clean_date(v['dated']); 
    dd2=re.sub(r'(\d\d)(\d\d)\s*[–-]\s*(\d\d)\b(?!\d)',lambda m:m.group(1)+m.group(2)+'–'+m.group(1)+m.group(3),v['dated'] or '')
    ym={16872:1740,11651:1800,4214:1880,7325:1500,143313:1895,4528:1870}.get(i) or year(dd2); assert ym<=1930,(i,dl)
    reg,mac=region(v); mm=macro(v['classification'] or '')
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://collections.artsmia.org/art/{i}'
    med=re.sub(r'<.*?>','',v['medium'] or '').replace('\r\n','; ').replace('\n','; ').strip(); med=med[0].upper()+med[1:] if med else ''
    tags=tags.replace('constantine tapestry rubens','artemisia tapestry paris').replace('constantine tapestry','artemisia tapestry paris')
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if mm.startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':f'https://1.api.artsmia.org/800/{i}.jpg','highResUrl':f'https://1.api.artsmia.org/full/{i}.jpg','sourceUrl':url,'museum':'Minneapolis Institute of Art','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' minneapolis institute of art')[:400],'isSeed':True,'audit':'verified','grow':'mia2',
      'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    dm=dims(v)
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Minneapolis round two, 5 Dec 2026 (run to 20,000). Title, date, medium and size from the Minneapolis Institute of Art's own record ({v['accession_number']}; {v.get('creditline') or ''}); "
          f"the museum marks the image Public Domain. Holder's maker line: {v['artist']}. Holder's culture: {v.get('culture') or 'not given'}; country: {v.get('country') or 'not given'}.")
    if i in TITLE: note+=f" Holder's title: {v['title']}."
    if i==119894: note+=" The image is the catalogue page with Ernst Stöhr's original woodcut (the page says so), so the label gives Stöhr; the holder lists every contributor."
    if i in LATE: note+=f" {LATE[i]}; the work is dated 1930 or earlier and the free tier rests on the museum's Public Domain mark and the date: take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."
    im=Image.open(f'{RD}/m800/{i}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:25],dl,ym,reg[:25])); desc.append({'id':vid,'d':see})
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mia2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
