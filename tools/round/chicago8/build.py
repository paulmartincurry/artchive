import json,re,sys,os,subprocess,io
from PIL import Image
os.chdir('/home/claude/r171'); exec(open('ann.py').read()); import html
APPLY='--apply' in sys.argv
PP={p['id']:p for p in json.load(open('cand.json'))}; S=[PP[i] for i in json.load(open('pickids.json'))]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
MAC=[(r'Peru|Nasca|Nazca|Chancay|Chimú|Wari|Moche|Navajo|Colima|Panama|Coclé|Mexico|Puebla|United States|New York|Pennsylvania|Baltimore|America|Philadelphia|Newport|Florida|Massachusetts|Boston','Americas'),
 (r'Egypt|Ethiopia','Africa, Oceania & Indigenous Americas'),(r'China|Japan|Java|Indonesia|Uzbekistan|Bukhara|Samarkand|Central Asia|Tibet|Nepal|Bhutan','East & Inner Asia'),
 (r'Burma|Myanmar|Iran|Herat|India|Turkey|Gandhara|Afghanistan|Pakistan','Near East & South Asia'),(r'.','Europe')]
def macro(c):
    for rx,m in MAC:
        if re.search(rx,c): return m
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
MM={'Print':'Print','Photograph':'Photograph & Film','Painting':'Painting','Drawing and Watercolor':'Drawing','Textile':'Diagram, Cyanotype & Textile','Costume and Accessories':'Diagram, Cyanotype & Textile','Coverings and Hangings':'Diagram, Cyanotype & Textile',
 'Book':'Scroll & Paper','Miniature Painting':'Scroll & Paper','Sculpture':'Sculpture & Metalwork','Metalwork':'Sculpture & Metalwork'}
FLAT={'Print','Photograph','Painting','Drawing and Watercolor','Textile','Coverings and Hangings','Book','Miniature Painting','Costume and Accessories'}
NAMES={'Katsukawa Shunshō 勝川 春章':'Katsukawa Shunshō','Paul Cezanne':'Paul Cézanne','Kaigetsudo Doshu':'Kaigetsudō Doshu','Kaigetsudo Dohan':'Kaigetsudō Dohan','Kawanabe Kyosai':'Kawanabe Kyōsai','Shiba Kokan':'Shiba Kōkan','Pierre-Auguste Renoir':'Auguste Renoir',"Jacques Fabien Gautier D'Agoty":"Jacques Fabien Gautier d'Agoty",'Sesson Shukei':'Sesson Shūkei','Soga Shōhaku 曾我 蕭白':'Soga Shōhaku','Signature of Wang Meng 王蒙':'Signature of Wang Meng','Ippitsusai Bunchô':'Ippitsusai Bunchō','Honoré Victorin Daumier':'Honoré Daumier','Chobunsai Eishi':'Chōbunsai Eishi','Jean Baptiste Oudry':'Jean-Baptiste Oudry','Urs Graf, the Elder':'Urs Graf','Tuscan':'Maker unknown','Austrian or Bavarian':'Maker unknown','Chinese or Tibetan':'Maker unknown','Francisco José de Goya y Lucientes':'Francisco de Goya','Henry Fuseli':'Henry Fuseli (Johann Heinrich Füssli)','Théophile-Alexandre Steinlen':'Théophile Alexandre Steinlen',
 'Vasily Kandinsky':'Wassily Kandinsky','Kitagawa Utamaro 喜多川 歌麿':'Kitagawa Utamaro','Katsushika Hokusai 葛飾 北斎':'Katsushika Hokusai','Utagawa Kunisada I (Toyokuni III)':'Utagawa Kunisada',
 'Antoine Louis Barye':'Antoine-Louis Barye','Utagawa Kunisada I':'Utagawa Kunisada','J. H. W. Tischbein':'Wilhelm Tischbein','Theodore Roussel':'Théodore Roussel','Jean Antoine Watteau':'Antoine Watteau','Jean Léon Gérôme':'Jean-Léon Gérôme','Edouard Vuillard':'Édouard Vuillard','Utagawa Hiroshige 歌川 広重':'Utagawa Hiroshige','Suzuki Harunobu 鈴木 春信':'Suzuki Harunobu','Katsukawa Shunsho 勝川 春章':'Katsukawa Shunshō','Utagawa Toyokuni I 初代 歌川 豊国':'Utagawa Toyokuni I','Sir Joshua Reynolds':'Sir Joshua Reynolds','Frans Floris, I':'Frans Floris','Hans Holbein the Younger':'Hans Holbein the Younger','Toshusai Sharaku 東洲斎 写楽':'Tōshūsai Sharaku','Utagawa Hiroshige II (Shigenobu)':'Utagawa Hiroshige II','Joachim Antonisz. Wtewael':'Joachim Wtewael','Israhel van Meckenem the Younger':'Israhel van Meckenem'}
LATE={'Lilla Cabot Perry':1933}
ANON=r'^(Nazca|England|France$|Unknown|Artist unknown|European|Italian|French|German|English|Peru|Nasca|Moche|Chimú|Wari|Navajo|Egyptian|Chancay|Colima|Coclé|Talavera|Mosan|Netherlandish|Northern|South German|Flemish|Swiss|Zug|China|Japan|India|Iran|Tibet|Nepal|Manchu|Han-Chinese|Gondar|Belgian|Uzbekistan|Indonesia|Afghanistan|Bhutan|Possibly Chimú|Probably|Staffordshire|Spain|Ioannina|Scotland|Bukhara|Russia|Herat|Egypt)'
def maker(p):
    ad=(p.get('artist_display') or '').split('\n')[0].strip()
    t=p.get('artist_title')
    if not t or re.search(ANON,ad): return 'Maker unknown',ad
    nm=re.sub(r'\s*\(.*$','',ad).strip()
    q=''
    m=re.match(r'^(Attributed to|Possibly by|possibly|Formerly attributed to|Workshop of|Circle of|Designed by|Printed by|Produced by|Made by|Marked by|published by)\s+(.*)$',nm,re.I)
    if m: q,nm=m.group(1),m.group(2)
    nm=NAMES.get(nm,nm)
    if q.lower() in('designed by','printed by','produced by','made by','marked by'): q=''
    out=(q[0].upper()+q[1:]+' '+nm) if q else nm
    if q.lower()=='possibly': out='Possibly '+nm
    return out,ad
def fdate(p):
    t=p['date_display'] or ''
    if t in('n.d.',''): return f"Undated (made between {p['date_start']} and {p['date_end']})"
    t=re.sub(r'(?<=\d)-(?=\d)','–',t); t=re.sub(r'\bca?\.\s*','c. ',t)
    return t
def iiif(p,w): return f"https://www.artic.edu/iiif/2/{p['image_id']}/full/{w},/0/default.jpg"
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i,p in enumerate(S):
    subj,mood,see,tags,score=A[p['id']]
    t=re.sub(r'\s+',' ',p['title']).strip(); artist,ad=maker(p); dl=fdate(p)
    OV={8733:'Maker unknown',183287:'Shen Yongling',100836:'David Octavius Hill and Robert Adamson',41162:'Hendrik Goudt after Adam Elsheimer'}
    if p['id'] in OV: artist=OV[p['id']]
    if artist in ('Lambayeque','Colonial Inca','Rimac','Roman'): artist='Maker unknown'
    if key(t,artist) in have: t=f'{t}, {p["main_reference_number"]}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    y0,y1=int(p['date_start']),int(p['date_end']); assert y1<=1930,(i,dl); ym=(y0+y1)//2
    W=(p.get('thumbnail') or {}).get('width') or 843
    n0+=1; vid=f'VAULT-{n0}'
    po=p.get('place_of_origin') or ''
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color' if p['artwork_type_title'] in FLAT else '3D Totem & Silhouette','craftSpec':'',
      'region':po,'medium':p.get('medium_display') or '','subjectShort':subj,'emotionShort':mood,'macroRegion':macro(po+' '+ad+(' United States' if False else '')),'macroMedium':MM.get(p['artwork_type_title'],'Craft & Object'),
      'imageUrl':iiif(p,min(843,W)),'highResUrl':iiif(p,min(1686,W)),'sourceUrl':f"https://www.artic.edu/artworks/{p['id']}",'museum':'Art Institute of Chicago','note':'','noteSource':f"https://www.artic.edu/artworks/{p['id']}",'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' art institute of chicago')[:400],'isSeed':True,'audit':'verified','grow':'chicago8',
      'rights':'Public domain (Art Institute of Chicago). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    REG={110761:('Venice','Europe'),31816:('Seville','Europe'),191183:('Paris','Europe'),256797:('Giverny','Europe'),109193:('Venice','Europe'),121738:('Egypt','Africa, Oceania & Indigenous Americas'),102479:('Lebanon','Near East & South Asia')}
    if p['id'] in REG: rec['region'],rec['macroRegion']=REG[p['id']]
    if p.get('dimensions'): rec['dimensions']=p['dimensions'].split(';')[0].strip()
    if not rec['medium']: rec['mediumBlank']=True
    prov=re.sub(r'\s+',' ',p.get('provenance_text') or '').strip()
    note=(f"Chicago round eight, 6 Dec 2026 (the run to 20,000): the Art Institute's public-domain prints, photographs and paintings with curator text over 200 characters, not already on the site, ranked by colour and chosen by eye (ranks 768 to 933 of round five's pool). "
          f"Title, maker, date, medium and size from the Art Institute of Chicago's own record ({p['main_reference_number']}); image marked public domain by the museum. Holder's artist line: {ad or 'none'}. Holder's type: {p['artwork_type_title']}. Credit: {p.get('credit_line') or 'none given'}.")
    note+=f" Holder's provenance: {prov[:700]}." if prov else " Holder's provenance: none given."
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    for nm,dd in LATE.items():
        if nm in artist: note+=f" {nm} died in {dd}; the work is dated before 1931 and the free tier rests on the holder's public-domain mark and the date: take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet from the holder's IIIF file, then again larger."
    im=Image.open(f"th/{p['id']}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:28],dl[:25],rec['macroRegion'][:8],rec['medium'][:20])); desc.append({'id':vid,'d':see})
    if APPLY:
        r=subprocess.run(['curl','-s','-L','-m','60',iiif(p,min(400,W))],capture_output=True)
        try: v=Image.open(io.BytesIO(r.stdout)).convert('RGB')
        except Exception: v=im.copy()
        v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/chi8.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')

if APPLY:
    os.makedirs('nw/src',exist_ok=True); os.makedirs('nw/notes',exist_ok=True)
    def cl(t): return html.unescape(re.sub(r'<[^>]+>','',t or ''))
    M=[];out={}
    for (vid,*_),p in zip(added,S):
        M.append(vid)
        tx=[f"Title: {p['title']}",f"Maker: {p.get('artist_display') or ''}",f"Date: {p['date_display']}",f"Medium: {p.get('medium_display') or ''}",'',cl(p.get('description')),'',cl(p.get('provenance_text')),'',cl(p.get('inscriptions'))]
        open(f'nw/src/{vid}.m.txt','w').write('\n'.join(tx))
        if p['id'] in N:
            nt,ev=N[p['id']]; out[vid]={'note':nt,'ev':ev,'src':f"https://www.artic.edu/artworks/{p['id']}"}
    json.dump(M,open('nw/map.json','w')); json.dump(out,open('nw/notes/a.json','w'),ensure_ascii=False,indent=0)
    print('notes',len(out))
