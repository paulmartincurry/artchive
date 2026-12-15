# Round eight: turn the looked-at Smithsonian and Cleveland records into one list (items.json). Run in the working folder that holds cand.json, si_src.json, cma.json, cma_cand.json, crop/crops.json.
import json,re,sys,os,html
W=sys.argv[1]
J=lambda f: json.load(open(os.path.join(W,f)))
cand=J('cand.json'); src=J('si_src.json'); crops={int(k):v for k,v in J('crop/crops.json').items()}
crops[231]=[8.5,3.5,83,92]; crops[237]=[10,3.5,82.5,91]
MUS={'SAAM':'Smithsonian American Art Museum, Washington','CHNDM':'Cooper Hewitt, Smithsonian Design Museum, New York','NMAAHC':'National Museum of African American History and Culture, Smithsonian Institution, Washington','NMAH':'National Museum of American History, Smithsonian Institution, Washington','NMAfA':'National Museum of African Art, Washington'}
# key: (title or None for the holder's, artist, dateLabel, year, region, macroMedium)
P,S,PH,D,T,O,E='Painting','Sculpture & Metalwork','Photograph & Film','Drawing & Watercolour','Diagram, Cyanotype & Textile','Craft & Object','Letterform, Score & Ephemera'
SI={0:(None,'George Overbury "Pop" Hart','1924',1924,'Haiti','Print & Woodcut'),
1:('Button, Haiti, 1949-94-9','Attributed to Agostino Brunias','Late 18th century',1790,'Haiti',O),
4:('Button, Haiti, 1949-94-12','Attributed to Agostino Brunias','Late 18th century',1790,'Haiti',O),
20:('Bank Note, Banque Nationale d\'Haïti, September 1875','Maker unknown','September 1875',1875,'Haiti',E),
23:(None,'Maker unknown','July 10, 1862',1862,'Haiti / United States (Baltimore)',PH),
24:(None,'Maker unknown','Early 19th century',1810,'Haiti',T),
25:('Pleated Fan, Cuba, 1884','Maker unknown','1884',1884,'Cuba',O),
26:(None,'Maker unknown','19th century',1850,'Cuba',O),
39:(None,'Frederic Edwin Church','May–September 1865',1865,'Jamaica',P),41:(None,'Frederic Edwin Church','May–September 1865',1865,'Jamaica',P),
44:(None,'Frederic Edwin Church','June 1865',1865,'Jamaica',P),58:(None,'Frederic Edwin Church','June 1865',1865,'Jamaica',P),89:(None,'Frederic Edwin Church','August 1865',1865,'Jamaica',P),
183:(None,'Maker unknown','1671',1671,'Jamaica',O),
218:(None,'Henry Samuel Hawker','May 1838',1838,'Jamaica / Bahamas (Nassau)',D),
228:(None,'Catalina Juliana Mason','1836',1836,'Puerto Rico',T),
229:(None,'George Overbury "Pop" Hart','1923',1923,'Dominican Republic (Santo Domingo)','Print & Woodcut'),
230:(None,'John Milton (1759–1805)','1788',1788,'Barbados',O),
231:('Carte-de-visite of a Young Man, Bridgetown','Edward Fraas','ca. 1880',1880,'Barbados (Bridgetown)',PH),
234:(None,'Winslow Homer','1898–99',1899,'United States',D),
237:(None,'Hippolyte Hartmann','ca. 1870',1870,'Martinique (Saint-Pierre)',PH),
247:('Beadwork Apron, Guyana','Maker unknown','19th century',1850,'Guyana',T),
249:(None,'William Frankland','1822',1822,'Greenland',D),
250:(None,'Dunmore and Critcherson','1869, published 1873',1869,'Greenland (Melville Bay)',PH),
251:(None,'Dunmore and Critcherson','1869, published 1873',1869,'Greenland',PH),
259:(None,'Eadweard Muybridge','1875, published 1877',1875,'El Salvador (La Unión)',PH),260:(None,'Eadweard Muybridge','1875, published 1877',1875,'El Salvador (La Unión)',PH),
263:(None,'Eadweard Muybridge','1875, published 1877',1875,'Guatemala',PH),293:(None,'Eadweard Muybridge','1875, published 1877',1875,'Guatemala (Lake Amatitlán)',PH),
328:(None,'Eadweard Muybridge','1875, published 1877',1875,'Panama',PH),
338:('Ornament, Coclé, Panama','Maker unknown','Possibly 5th century',450,'Panama (Coclé)',S),
345:('Fourth Corps Headquarters, Hesperange','J. André Smith','1918',1918,'Luxembourg (Hesperange)',D),
348:(None,'J. André Smith','October 1918',1918,'Luxembourg (Echternach)',D),
349:(None,'Ernest Clifford Peixotto','1918',1918,'Luxembourg',D),352:(None,'Ernest Clifford Peixotto','1918',1918,'Luxembourg (Echternach)',D),
357:('Knife with Ivory Handle, Sarajevo','Maker unknown','ca. 1896',1896,'Bosnia and Herzegovina (Sarajevo)',O),
377:('Mahdi Flag','Maker unknown','1882–1885',1884,'Sudan',T)}
CM={1:('Buckle, Bulgaria',None,None,1860,'Bulgaria',S),6:('Bracelet, Bulgaria, 1916.371.1',None,None,1800,'Bulgaria',S),8:('Bracelet, Bulgaria, 1916.528',None,None,1800,'Bulgaria',S),
17:(None,None,None,1915,'Hawaii',O),18:('Tapa Cloth, Hawaii, 1971.159',None,None,1915,'Hawaii',T),20:('Tapa Cloth, Hawaii, 1971.160',None,None,1915,'Hawaii',T),
23:('Vinca Idol, 2000.201',None,None,-4000,'Serbia (Vinča)',S),24:('Vinca Idol, 2000.202',None,None,-4000,'Serbia (Vinča)',S),27:(None,None,None,1910,'Serbia',T),
31:(None,None,None,1860,'Albania',S),33:('Headcloth, Albania',None,None,1850,'Albania',T),35:('Club, Fiji',None,None,1800,'Fiji',S),
63:('Head Ornament, Copán, 1947.176',None,None,750,'Honduras (Copán)',S),64:('Vase, Honduras',None,None,600,'Honduras',S),65:('Head Ornament, Copán, 1945.119',None,None,750,'Honduras (Copán)',S),
66:('Ring, Oman',None,None,1908,'Oman',S),67:(None,None,None,970,"Yemen (Sana'a)",T),73:('Scepter, Angola',None,None,1900,'Angola',S),
81:('Dagger, Darfur',None,None,1915,'Sudan (Darfur)',S),82:('Dagger, Sudan, 1916.724.a',None,None,1895,'Sudan',S),95:('Carpet, Azerbaijan, 1890',None,None,1890,'Azerbaijan',T),
29:(None,'Chaïm Soutine',None,1923,'France',P)}
RID={345:'https://americanhistory.si.edu/collections/object/nmah_445699',348:'https://americanhistory.si.edu/collections/object/nmah_384044',349:'https://americanhistory.si.edu/collections/object/nmah_445341',352:'https://americanhistory.si.edu/collections/object/nmah_445347',228:'https://americanhistory.si.edu/collections/object/nmah_1141754',377:'https://n2t.net/ark:/65665/ys7314daac2-4912-4415-b828-9e383e595611'}
MED={345:'Charcoal and pastel on paper',348:'Pencil and colored pencil on paper',349:'Charcoal and ink wash on paper',352:'Charcoal and ink wash on paper',228:'Silk thread on cotton ground'}
DIM={20:'',345:'20.3 × 29.4 cm (8 × 11 9/16 in.)',348:'18.4 × 27.9 cm (7 1/4 × 11 in.)',349:'40.3 × 54 cm (15 7/8 × 21 1/4 in.)',352:'36.8 × 52.7 cm (14 1/2 × 20 3/4 in.)',228:'28.6 × 39.1 cm (11 1/4 × 15 3/8 in.)'}
clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t or ''))).strip()
out=[]
def field(t,*labs):
    for l in labs:
        m=re.search(r'^'+re.escape(l)+r': (.*)$',t,re.M|re.I)
        if m: return clean(m.group(1))
    return ''
for k,(ti,ar,dl,y,reg,mm) in SI.items():
    c=cand[k]; t=src[str(k)]; t0=clean(c['title']); ids={377:'NMAfA-D20000084'}.get(k,c['idsId'])  # the flag's second photograph shows it the right way up
    acc=field(t,'Object number','ID Number','Accession Number','accession number')
    if k in crops:
        x,yy,w,h=crops[k]; base=f'https://ids.si.edu/ids/iiif/{ids}/pct:{x},{yy},{w},{h}'
        img,hi=base+'/!1200,1200/0/default.jpg',base+'/full/0/default.jpg'
    else: img,hi=f'https://ids.si.edu/ids/deliveryService?id={ids}&max=1200',f'https://ids.si.edu/ids/deliveryService?id={ids}'
    rec=field(t,'Record') or RID[k]
    dm=[clean(x) for x in re.findall(r'^(?:Dimensions|Measurements): (.*)$',t,re.M)]
    med=field(t,'Medium') or '; '.join(clean(x).split(' (')[0] for x in re.findall(r'^Physical Description: (.*)$',t,re.M)[:3])
    med=MED.get(k,re.sub(r'^Medium: ','',med))
    if k in DIM: dm=[DIM[k]]
    out.append(dict(key=f'si{k}',src='si',unit=c['unit'],title0=t0,title=ti or t0,artist=ar,dateLabel=dl,year=y,region=reg,mm=mm,medium=med,dims=dm[0] if dm else '',acc=acc,credit=field(t,'Credit Line'),
        museum=MUS[c['unit']],sourceUrl=rec,imageUrl=img,highResUrl=hi,rightsLine=', '.join(clean(x) for x in re.findall(r'^Restrictions & Rights: (.*)$',t,re.M)) or 'CC0 (the open-access record marks the image CC0)',ids=ids,crop=crops.get(k),
        names='; '.join(f'{m[0]}: {clean(m[1])}' for m in re.findall(r'^(Artist|Attributed to|Created by|Photograph by|maker|artist|associated person|Designed by|Commissioned by|For|Subject of|Manufactured by): (.*)$',t,re.M)),
        text=clean(re.sub(r'^(Topic|See more items in|Classification|Department|Data Source|Unit|Catalogue Status|Location)[^\n]*\n','',t,flags=re.M).replace('\n',' \n '))))
d=J('cma.json'); cc=J('cma_cand.json'); byid={r['id']:r for rs in d.values() for r in rs}
for k,(ti,ar,dl,y,reg,mm) in CM.items():
    r=byid[cc[k]['id']]; t0=clean(r['title']); acc=r['accession_number']
    cr='; '.join(x['description'] for x in r.get('creators',[]))
    text=' '.join(clean(r.get(f)) for f in ['description','did_you_know','wall_description'] if r.get(f))
    text+=f" \n Title: {t0}. Date: {r.get('creation_date')}. Medium: {r.get('technique')}. Culture: {'; '.join(r.get('culture') or [])}. Maker: {cr or 'none named'}. Size: {r.get('measurements')}. Type: {r.get('type')}."
    out.append(dict(key=f'cm{k}',src='cma',unit='CMA',title0=t0,title=ti or t0,artist=ar or 'Maker unknown',dateLabel=dl or r.get('creation_date'),year=y,region=reg,mm=mm,medium=(r.get('technique') or '')[:1].upper()+(r.get('technique') or '')[1:],dims=(re.search(r'Unframed: ([^;]+)',r.get('measurements') or '') or [0,r.get('measurements') or ''])[1],acc=acc,credit=r.get('creditline') or '',
        museum='Cleveland Museum of Art',sourceUrl=f'https://clevelandart.org/art/{acc}',imageUrl=r['images']['web']['url'],highResUrl=r['images']['print']['url'],rightsLine=r.get('share_license_status'),names=cr,culture='; '.join(r.get('culture') or []),typ=r.get('type'),text=text))
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=1); print(len(out))
for o in out:
    if not o['sourceUrl'] or not o['acc']: print('CHECK',o['key'],o['title'],o['acc'],o['sourceUrl'])
