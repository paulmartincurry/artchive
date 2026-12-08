import json,re,sys,os,html
from PIL import Image
os.chdir('/home/claude/r181'); A={}; N={}
for _f in ['ann1.py','ann2.py','ann3.py','ann4.py','ann5.py','ann6.py']: exec(open(_f).read())
APPLY='--apply' in sys.argv
CC={c['id']:c for c in json.load(open('cand.json'))}
def conv(c):
    im=c.get('images') or {}
    return dict(id=c['id'],acc=c['accession_number'],title=c['title'],creators=c.get('creators') or [],date=c['creation_date'],y0=c['creation_date_earliest'],y1=c['creation_date_latest'],
      tech=c.get('technique') or '',culture=(c.get('culture') or [''])[0] or '',meas=c.get('measurements') or '',type=c['type'],web=im['web']['url'],print=(im.get('print') or {}).get('url'),
      url=c['url'],prov=c.get('provenance') or [],desc=c.get('description') or '',dyk=c.get('did_you_know') or '')
S=[conv(CC[k]) for k in json.load(open('pickids4.json')) if k not in DROPID]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
MAC=[(r'Turkmenistan','Near East & South Asia'),(r'California|Pomo|Shoshone|Great Basin|Plains|Northwest Coast|Tlingit','Africa, Oceania & Indigenous Americas'),(r'Morocco|Algeria|North Africa','Africa, Oceania & Indigenous Americas'),(r'Caucasus|Kazakh','Near East & South Asia'),(r'Nepal','East & Inner Asia'),(r'Myanmar|Burma|Thailand|Cambodia|Java','Near East & South Asia'),(r'Egypt','Africa, Oceania & Indigenous Americas'),(r'Argentina|Honduras|Wari|United States','Americas'),(r'Pakistan|Gandhara','Near East & South Asia'),(r'Mesoamerica|Mexico|Guatemala|Costa Rica|Panama|Colombia|Isthmian|Native North America|Northeast Woodlands','Africa, Oceania & Indigenous Americas'),(r'Philippines','East & Inner Asia'),(r'Tibet|Nepal|Central Asia|Tajikistan','East & Inner Asia'),(r'Byzantium|Greece|Greco|Russia|Algeria|Morocco','Europe'),(r'Native North American|America|Ohio|New York','Americas'),(r'Peru|Andes|Inka|Chimu','Americas'),(r'Côte d|Africa|Ethiopia','Africa, Oceania & Indigenous Americas'),
 (r'Egypt','Africa, Oceania & Indigenous Americas'),(r'China|Japan|Korea|Indonesia|Uzbekistan','East & Inner Asia'),
 (r'Iran|Iraq|India|Turkey|Azerbaijan|Afghanistan|Timurid|Syria','Near East & South Asia'),(r'.','Europe')]
def macro(c):
    for rx,m in MAC:
        if re.search(rx,c): return m
def region(c):
    c=re.sub(r'\s*\(\d.*?\)','',c); c=re.sub(r',\s*(\d+(st|nd|rd|th)[- ].*|early.*|late.*|Romanesque.*|Gothic.*)$','',c)
    parts=[x.strip() for x in c.split(',') if x.strip()]
    if not parts: return ''
    return parts[0] if len(parts)==1 else f"{parts[0]} ({', '.join(parts[1:3])})"
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
MM={'Sculpture':'Sculpture & Metalwork','Metalwork':'Sculpture & Metalwork','Jewelry':'Craft & Object','Ivory':'Sculpture & Metalwork','Jade':'Craft & Object','Silver':'Craft & Object','Ceramic':'Craft & Object','Furniture and woodwork':'Craft & Object','Arms and Armor':'Craft & Object','Mosaic':'Craft & Object','Glyptic':'Craft & Object','Tapestry':'Diagram, Cyanotype & Textile','Embroidery':'Diagram, Cyanotype & Textile','Garment':'Diagram, Cyanotype & Textile','Painting':'Painting','Print':'Print & Woodcut','Manuscript':'Scroll & Paper','Drawing':'Drawing','Textile':'Diagram, Cyanotype & Textile','Photograph':'Photograph & Film','Enamel':'Craft & Object','Lacquer':'Craft & Object','Glass':'Craft & Object','Velvet':'Diagram, Cyanotype & Textile','Carpet':'Diagram, Cyanotype & Textile','Sampler':'Diagram, Cyanotype & Textile','Leather':'Craft & Object','Lamp':'Craft & Object','Timepiece':'Craft & Object','Musical Instrument':'Craft & Object','Mask':'Sculpture & Metalwork','Basketry':'Craft & Object','Amulets':'Craft & Object','Scarabs':'Craft & Object','Plaque':'Sculpture & Metalwork','Funerary Equipment':'Craft & Object','Miscellaneous':'Craft & Object','Portrait Miniature':'Painting','Wood':'Craft & Object','Stone':'Sculpture & Metalwork','Portfolio':'Painting','Monotype':'Print & Woodcut','Vessels':'Craft & Object'}
GF={'Tapestry':'Full-Bleed Color','Embroidery':'Full-Bleed Color','Garment':'Full-Bleed Color','Mosaic':'Full-Bleed Color','Painting':'Full-Bleed Color','Print':'Full-Bleed Color','Manuscript':'Full-Bleed Color','Drawing':'Full-Bleed Color','Textile':'Full-Bleed Color','Photograph':'Full-Bleed Color','Velvet':'Full-Bleed Color','Carpet':'Full-Bleed Color','Sampler':'Full-Bleed Color','Portrait Miniature':'Full-Bleed Color','Portfolio':'Full-Bleed Color','Monotype':'Full-Bleed Color'}
LATE={'Victor Emile Prouvé':1943,'Quezal':1925,'Clara Wolcott Driscoll':1944,'Tiffany Studios':1933,'William Nicholson':1949,'Alphonse Mucha':1939,'Henri Gabriel Ibels':1936,'Armand Point':1932,'Julius Mihalik':1943,'Maurice Pillard Verneuil':1942,'Kamisaka Sekka':1942,'Henry Keller':1949,'Charles Burchfield':1967,'Émile Bernard':1941,'Mortimer Menpes':1938,'Tiffany':1933,'Bernard Moore':1935,'Coudray':1932,'Tiffany Glass':1933,'Marguerite Zorach':1968,'Waylande Gregory':1971,'Gaston Lachaise':1935,'Ernst Ludwig Kirchner':1938,'Henri Rivière':1951,'Charles Guilloux':1946,'Alfredo Müller':1940,'Wiktorya J. Gorynska':1945,'Edward Alexander Wadsworth':1949,'Maurice Denis':1943,'Orville Houghton Peets':1968,'Edwin Kaufman':1939,'Yamamoto Kanae':1946,'Charles William Bartlett':1940,'Christopher Nevinson':1946,'Pierre Bonnard':1947,'Peter Vilhelm Ilsted':1933,'Victor Emile Prouvé':1943,'Kálmán Kubinyi':1973,'Maximilien Luce':1941,'Aristide Maillol':1944,'Ker Xavier Roussel':1944,'Auguste Clot':1936}
MAKER={123963:'Probably William Kent, after Inigo Jones',134853:'Pierre-François-Mathis de Beaulieu and François Dumont',136398:'Marie Gallois for Tiffany & Co.'}
def maker(p):
    c=p['creators']
    if not c: return 'Maker unknown'
    out=''
    for k,x in enumerate(c):
        nm=re.sub(r'\s*\(.*$','',x['description']).strip(); q=(x.get('qualifier') or '').strip()
        if nm=='Workshop': nm='workshop'
        if k==0: out=(q+' '+nm).strip() if q and q not in('and','or') else nm
        else: out+=f" {q or 'and'} {nm}"
    return out[0].upper()+out[1:]
def fdate(t):
    t=re.sub(r'(?<=[\ds])-(?=[\dce])','–',t); t=re.sub(r'\bca?\.\s*','c. ',t); t=re.sub(r'^[cC] (?=\d)','c. ',t); t=re.sub(r'\s*–\s*','–',t); t=re.sub(r'(?<=s)- ','–',t)
    return t if t.startswith('c.') else t[:1].upper()+t[1:]
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for p in S:
    i=p['id']
    subj,mood,see,tags,score=A[i]
    t=re.sub(r'\s+',' ',p['title']).strip(); artist=re.sub(r'\s+',' ',MAKER.get(i,maker(p)))
    if t.startswith('Altarpiece with The Passion of Christ'): t=f'{t}, {p["acc"]}'
    if key(t,artist) in have: t=f'{t}, {p["acc"]}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    y0,y1=int(p['y0']),int(p['y1']); assert y1<=1930,(i,p['date'])
    if p['type'] not in MM: print('MMTYPE',p['type'])
    if y0<-3000: y0=y1
    ym=(y0+y1)//2
    dl=fdate(p['date'])
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':GF.get(p['type'],'3D Totem & Silhouette'),'craftSpec':'',
      'region':(lambda r: r if r[:1].isupper() else '')(region(p['culture'])),'medium':p['tech'] or '','subjectShort':subj,'emotionShort':mood,'macroRegion':macro(p['culture'] or 'Europe'),'macroMedium':MM[p['type']],
      'imageUrl':p['web'],'highResUrl':p['print'] or p['web'],'sourceUrl':p['url'],'museum':'Cleveland Museum of Art','note':'','noteSource':p['url'],'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' cleveland').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'cleveland18',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if p['meas']: rec['dimensions']=p['meas'].split(';')[0].strip()
    if not rec['medium']: rec['mediumBlank']=True
    prov=' / '.join(re.sub(r'\s+',' ',x.get('description') or '').strip() for x in p['prov'])
    note=(f"Cleveland round seventeen, 8 Dec 2026 (overnight run toward 20,000 art): open-access objects, manuscripts and textiles with curator text not taken in earlier Cleveland rounds, chosen by eye from colour-ranked sheets of every remaining record. "
          f"Title, maker, date, medium and size from the Cleveland Museum of Art's open-access record ({p['acc']}, CC0). Culture as the record gives it: {p['culture']}. Holder's type: {p['type']}.")
    if prov: note+=f" Holder's provenance: {prov[:700]}."
    if dl!=p['date']: note+=f" Holder's date line: {p['date']}."
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    for nm,dd in LATE.items():
        if nm in artist: note+=f" {nm} died in {dd}; the work is dated before 1931 and the free tier rests on the holder's CC0 mark and the date: take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at in the holder's own file."
    im=Image.open(f"big/{p['id']}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,p['acc'],t[:40],rec['region'][:30],rec['macroRegion'][:8],dl,artist[:25])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/clev18.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
if APPLY:
    os.makedirs('nw4/src',exist_ok=True); os.makedirs('nw4/notes',exist_ok=True)
    M=[];out={}
    byid={p['id']:p for p in S}
    for (vid,acc,*_),p in zip(added,S):
        M.append(vid)
        tx=[f"Title: {p['title']}",f"Maker: {maker(p)}",f"Date: {p['date']}",f"Medium: {p['tech']}",f"Culture: {p['culture']}",'',p.get('desc') or '','',p.get('dyk') or '','',' / '.join(re.sub(r'\s+',' ',x.get('description') or '') for x in p['prov'])]
        open(f'nw4/src/{vid}.m.txt','w').write(html.unescape(re.sub(r'<[^>]+>','','\n'.join(tx))))
        if p['id'] in N:
            nt,ev=N[p['id']]; out[vid]={'note':nt,'ev':ev,'src':'https://www.clevelandart.org/'}
    json.dump(M,open('nw4/map.json','w')); json.dump(out,open('nw4/notes/a.json','w'),ensure_ascii=False,indent=0)
    print('notes',len(out))
