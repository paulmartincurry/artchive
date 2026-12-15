# Thin-countries lap two, round nine (15 Dec 2026): painters for the countries still at nothing or nearly, from Wikidata and Wikimedia Commons.
# Inputs beside this file: pool.json (Wikidata candidates; the list index is the key), info.json (Commons size and licence), ent.json and lab.json (the works' Wikidata records),
# makers.json (birth and death years, Wikipedia titles), fp/<n>.txt (Commons file pages, raw), wk/ (makers' Wikipedia articles, raw). Writes items.json.
import json,re,hashlib,urllib.parse
from strip import strip
P=json.load(open('pool.json'));I=json.load(open('info.json'));E=json.load(open('ent.json'));L=json.load(open('lab.json'));M=json.load(open('makers.json'));WL=json.load(open('wk/log.json'))
I['Giuseppe Calì, Death of Dragut (cropped).jpg']={'width':2359,'height':3161,'extmetadata':{'LicenseShortName':{'value':'Public domain'}}}
FILE={61:'Giuseppe Calì, Death of Dragut (cropped).jpg'}   # the Wikidata image shows the frame; Commons has the same photograph cut to the canvas
NGS='National Gallery of Slovenia, Ljubljana';MNHA='National Museum of Archaeology, History and Art, Luxembourg';MUZA='MUŻA, Valletta';MG='National Museum of Modern Art, Zagreb';MNW='National Museum in Warsaw'
NGM='National Gallery of North Macedonia, Skopje';AMG='Art Museum of Georgia, Tbilisi';LNM='Latvian National Museum of Art, Riga';TG='Tretyakov Gallery, Moscow'
P_='Painting';D_='Drawing & Watercolour'
# n: (title, holder's or Commons title if different, dateLabel, year, region, medium, museum, size, macroMedium)
T={
0:('Port of Spain from Fort George',None,'Before 1888',1860,'Trinidad and Tobago','Oil on canvas','','45.7 × 60.9 cm',P_),
1:('Shipping in a Swell off the French Coast','Shipping in a swell off the French coast','Before 1888',1860,'Trinidad and Tobago / France','Oil on canvas','','37.8 × 50.9 cm',P_),
2:('The Beach at Calvados, Normandy','The beach at Calvados, Normandy','Before 1888',1860,'Trinidad and Tobago / France (Normandy)','Oil on canvas','','37.4 × 53.9 cm',P_),
4:('Unloading Sugar Cane at the Woodbrook Estate Factory, Port of Spain','Unloading sugar cane at the Woodbrook Estate Factory, Port of Spain, Trinidad','Before 1888',1860,'Trinidad and Tobago','Oil on paper','','24.1 × 31.1 cm',P_),
5:('City Landscape with Figures (Pejzaż miejski z postaciami)','Pejzaż miejski z postaciami','1924',1924,'Bosnia and Herzegovina','Oil on canvas',MNW,'',P_),
6:('Pastorale (Пасторала)','Пасторала','1915',1915,'North Macedonia','Oil on canvas',NGM,'120 × 150 cm',P_),
13:('Self-Portrait (Автопортрет)','Автопортрет','1902',1902,'North Macedonia (Bitola)','Pastel',NGM,'54 × 40 cm',D_),
14:('Portrait of a Child (Детски портрет)','Детски портрет','1900',1900,'North Macedonia (Bitola)','Pastel',NGM,'47 × 33 cm',D_),
17:('Self-Portrait with Palette (Autoportrait à la palette)','Autoportrait à la palette','1922',1922,'Moldova (born Orhei) / France (Paris)','Oil on canvas','','',P_),
18:('The Poet David Knut (Le poète David Knut)','Le poète David Knut','1923',1923,'Moldova (born Orhei) / France (Paris)','Oil on canvas',"Musée d'Art et d'Histoire du Judaïsme, Paris",'92 × 73 cm',P_),
22:('Afternoon (Après-midi)','Après-midi','1916',1916,'Luxembourg','Oil on canvas',MNHA,'54.8 × 42.5 cm',P_),
23:('Family Around a Table (Famille à table)','Famille à table','c. 1930',1930,'Luxembourg','Gouache on paper',MNHA,'47.4 × 52.5 cm',D_),
26:('Dredger on the Moselle (Dragueur sur la Moselle)','Dragueur sur la Moselle','1928',1928,'Luxembourg','Oil on canvas',MNHA,'',P_),
27:('The Weir (Le barrage)','Le barrage','1913',1913,'Luxembourg','Oil on canvas',MNHA,'80 × 67 cm',P_),
29:("Winter Morning (Matin d'hiver)","Matin d'hiver",'1917',1917,'Luxembourg','Oil on canvas',MNHA,'54 × 75.5 cm',P_),
30:('Messengers of Spring (Messagères du printemps)','Messagères du printemps','1904',1904,'Luxembourg','Oil on canvas',MNHA,'110 × 151 cm',P_),
31:('Summer Landscape',None,'c. 1905–1920',1912,'Luxembourg','Oil on canvas',MNHA,'50 × 60.5 cm',P_),
39:('View of the City of Luxembourg from the Fetschenhof (Vue de la ville de Luxembourg depuis le Fetschenhof)','Vue de la ville de Luxembourg depuis le Fetschenhof','1870',1870,'Luxembourg','Oil on canvas',MNHA,'',P_),
49:('The Grand Bazaar',None,'Second half of the 19th century',1865,'Malta / Turkey (Istanbul)','Watercolour on paper','Pera Museum, Istanbul','',D_),
50:('The Silk Bazaar',None,'Second half of the 19th century',1865,'Malta / Turkey (Istanbul)','Watercolour on paper','Pera Museum, Istanbul','',D_),
55:('St Nicholas of Myra',None,'Before 1773',1750,'Malta','Oil on canvas',MUZA,'',P_),
56:('King George V','HM King George V (1865–1936)','1928',1928,'Malta','Oil on canvas','Museum of the Order of St John, London','',P_),
58:('Maltese Landscape',None,'c. 1912',1912,'Malta','Oil on canvas','','70 × 105.5 cm',P_),
59:('Christ and the Samaritan Woman',None,'Before 1716',1680,'Malta','',MUZA,'',P_),
60:('View of Manoel Island',None,'Before 1851',1820,'Malta','Oil on canvas',MUZA,'',P_),
61:('Death of Dragut',None,'1867',1867,'Malta','Oil on canvas',MUZA,'',P_),
99:("In the Rooms of the Artist's Estate at Zakharnichi (В комнатах усадьбы художника И.Ф. Хруцкого «Захарничи»)",'В комнатах усадьбы художника И.Ф. Хруцкого «Захарничи»','1855',1855,'Belarus','Oil on canvas',TG,'67 × 84 cm',P_),
102:('Still Life with a Lorgnette (Martwa natura z lornetką)','Martwa natura z lornetką','1839',1839,'Belarus','Oil on canvas',MNW,'',P_),
103:('Vilnius Calvary (Kalwaria wileńska)','Kalwaria wileńska','1844–1849',1844,'Belarus / Lithuania (Vilnius)','Oil on canvas',MNW,'',P_),
112:('Old Woman Knitting a Sock (Старуха, вяжущая чулок)','Старуха, вяжущая чулок','1838',1838,'Belarus','Oil on canvas',TG,'',P_),
123:('Evening in Minsk Province (Вечер в Минской губернии)','Вечер в Минской губернии','1870s',1875,'Belarus','Oil on canvas','Belarusian National Arts Museum, Minsk','',P_),
167:('Tatar Camel Driver',None,'1900s',1905,'Georgia','',AMG,'',P_),
169:('Porter with a Wineskin','Musha with wineskin','Before 1918',1910,'Georgia','Oil on oilcloth',AMG,'',P_),
171:('Signboard for a Pub at Zakataly',None,'Before 1918',1905,'Georgia','Oil on oilcloth',AMG,'92 × 120 cm',P_),
182:('At the Village Chancellery',None,'1893',1893,'Georgia','Oil on canvas',AMG,'34 × 45 cm',P_),
183:('A Kakhetian Man with a Jar','A Kakhetian man with a jar','1883',1883,'Georgia','Oil on canvas',AMG,'31 × 29 cm',P_),
189:('Self-Portrait',None,'1894–1895',1894,'Slovenia','Oil on cardboard','','60.5 × 35.5 cm',P_),
195:('Ironers (Likarice)','Likarice','1891',1891,'Slovenia','Oil on canvas','','100 × 80 cm',P_),
203:('Mountain Lake (Gorsko jezero)','Gorsko jezero (Belopeško jezero, Klanško jezero)','1864',1864,'Slovenia','Oil on canvas',NGS,'',P_),
209:('In the Kokra Valley in Carniola (Im Kankerthall in Krain)','Im Kankerthall in Krain','1862',1862,'Slovenia','Oil on canvas','','77 × 63.5 cm',P_),
215:('Roza Karinger and Baroness Schmidburg (Roza Karinger in baronica Schmidburg)','Roza Karinger in baronica Schmidburg','1869',1869,'Slovenia','Oil on canvas',NGS,'',P_),
217:('Family Idyll, with a View of the Ortler from Mals','The Family Idyll, in the Background a View of Ortler from Mals','1864',1864,'Slovenia / Italy (South Tyrol)','Oil on canvas','','98 × 82 cm',P_),
219:('Dog (Pes)','Pes','1868',1868,'Slovenia','Oil on canvas',NGS,'',P_),
221:('Mojstrana with the Vrata Valley (Mojstrana z dolino Vrat)','Mojstrana z dolino Vrat','1865',1865,'Slovenia','Oil on canvas',NGS,'',P_),
226:("Blind Man's Buff (Slepe miši)",'Slepe miši','1891',1891,'Slovenia','',NGS,'',P_),
227:('The Red Parasol (Rdeči parazol)','Rdeči parazol','1904',1904,'Slovenia','Oil on canvas',NGS,'125.5 × 85 cm',P_),
228:('The Sculptor Ivan Zajec (Kipar Ivan Zajec)','Kipar Ivan Zajec','1904',1904,'Slovenia','Oil on canvas',NGS,'',P_),
231:('Lobster (Jastog)','Jastog','By 1900',1900,'Slovenia','Oil on canvas',NGS,'',P_),
273:('The Painter Desrivières with His Mother in a Studio (Slikar Desrivières z materjo v ateljeju)','Slikar Desrivières z materjo v ateljeju','1882',1882,'Slovenia / France (Paris)','Oil on canvas',NGS,'',P_),
277:('Brna',None,'1899',1899,'Slovenia','Oil on canvas','City Museum of Ljubljana','66 × 96 cm',P_),
280:('The Rakers (Grabljice)','Grabljice','1902',1902,'Slovenia','Oil on canvas','City Museum of Ljubljana','133.5 × 107.5 cm',P_),
286:('Bearded Old Man (Polakt sedečega starca)','Polakt sedečega starca (Polakt starca z brado)','Before 1905',1900,'Slovenia / Germany (Munich)','Oil on canvas',NGS,'95 × 77 cm',P_),
287:('Portrait of a Black Woman (Zamorka)','Zamorka','1895',1895,'Slovenia / Germany (Munich)','Oil on wood',NGS,'55 × 39.5 cm',P_),
290:('Portrait of a Girl (Portretna študija dekleta)','Portretna študija dekleta','1888',1888,'Slovenia / Germany (Munich)','Oil on canvas',NGS,'',P_),
294:('Man in a Bow Tie (Moški v kravati)','Moški v kravati','c. 1890',1890,'Slovenia / Germany (Munich)','Oil on canvas',NGS,'',P_),
305:('A View of Dubrovnik',None,'By 1905',1900,'Slovenia / Croatia (Dubrovnik)','Watercolour on paper','','35 × 25 cm',D_),
308:('Southern Arcade (Südländischer Arkadengang)','Südländischer Arkadengang','By 1905',1900,'Slovenia / Croatia','Watercolour','','35 × 25 cm',D_),
309:('Street in Ragusa (Strasse in Ragusa)','Strasse in Ragusa','By 1905',1900,'Slovenia / Croatia (Dubrovnik)','Oil on canvas','','18.9 × 10.3 cm',P_),
313:('Dubrovnik Fortress (Dubrovniška trdnjava)','Dubrovniška trdnjava','By 1905',1900,'Slovenia / Croatia (Dubrovnik)','Watercolour on paper','','',D_),
342:('Study of Rebecca (Studija Rebeke)','Studija Rebeke','1894',1894,'Croatia','Oil on canvas',MG,'',P_),
344:('Two Women (Dvije žene)','Dvije žene','By 1928',1920,'Croatia','Oil on canvas',MG,'',P_),
345:('Bonvivant',None,'By 1913',1912,'Croatia','Oil on canvas','','',P_),
346:('Ripe Fruit (Zrelo voće)','Zrelo voće','1912',1912,'Croatia','Oil on canvas',MG,'',P_),
347:('Mother and Child','Mother and a child','1908',1908,'Croatia','Oil on canvas','','',P_),
349:('Half-Nude of a Woman (Poluakt žene)','Poluakt žene','1895',1895,'Croatia','Oil on canvas',MG,'',P_),
352:('Penelope (Penelopa)','Penelopa','1894',1894,'Croatia','Oil on canvas',MG,'',P_),
353:('Dante and Beatrice (Dante i Beatrice)','Dante i Beatrice','1904',1904,'Croatia','Watercolour on paper',MG,'',D_),
354:('Sappho (Sapho)','Sapho','1908',1908,'Croatia','Oil on canvas',MG,'',P_),
359:('Ta-bu-bu',None,'1911',1911,'Croatia','Oil on canvas',MG,'',P_),
363:('Illyrian Revival, Curtain of the Croatian National Theatre in Zagreb (Hrvatski narodni preporod)','Hrvatski narodni preporod','1896',1896,'Croatia','Oil on canvas','Croatian National Theatre, Zagreb','',P_),
374:('A Young Girl Returning Home with Cuttings','A young girl returning home with cuttings','1878',1878,'Croatia / France (Paris)','Oil on canvas','','29 × 21.5 in',P_),
391:("Portrait of the Artist's Wife Antonina (Portret żony Antoniny)",'Portret żony Antoniny','c. 1830',1830,'Lithuania','Oil on canvas','National Museum in Kraków','',P_),
394:('Trunks and Foliage',None,'1925',1925,'Latvia / Germany (Berlin)','',LNM,'',P_),
395:('Path of the Nightmare',None,'1916',1916,'Latvia','',LNM,'',P_),
396:('Three Women on a Street in Baghdad','Three Women on the Street of Baghdad','1919',1919,'Latvia','',LNM,'',P_),
403:('Landscape with a House (Пейзаж с домом)','Пейзаж с домом','1919',1919,'Azerbaijan','','National Art Museum of Azerbaijan, Baku','',P_),
406:('Mosque with a Ruined Minaret (Minarəsi dağıdılmış məscid)','Minarəsi dağıdılmış məscid','1920',1920,'Azerbaijan','','','',P_),
408:('Landscape with Mountains','Landscape with mountains','Before 1922',1920,'Azerbaijan','','','',P_),
}
XA={61:('en','Death of Dragut','wk/W_en_DeathofDragut.txt')}   # an article on the work itself, put ahead of the maker's
ART={'Georgi Donev':'Gjorgji Andonov','Kanuty Rusiecki':'Kanutas Ruseckas','Apollinary Goravsky':'Apollinary Goravsky','Francesco Zahra':'Francesco Zahra'}
def cl(e,p):
    o=[]
    for c in e.get('claims',{}).get(p,[]):
        try: v=c['mainsnak']['datavalue']['value']
        except Exception: continue
        if isinstance(v,dict):
            if 'id' in v: o.append(L.get(v['id'],v['id']))
            elif 'time' in v: o.append(v['time'][1:5])
            elif 'amount' in v: o.append(v['amount'].lstrip('+'))
            elif 'text' in v: o.append(v['text'])
        else: o.append(str(v))
    return ', '.join(o)
out=[]
for n,(title,t0,dl,y,region,med,mus,dims,mm) in T.items():
    p=P[n]; f=FILE.get(n,p['file']); i=I.get(f) or I[f.replace('_',' ')]
    u=f.replace(' ','_'); h=hashlib.md5(u.encode()).hexdigest(); q=urllib.parse.quote(u,safe="(),!*'-._~")
    full=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'
    img=full if i['width']<=960 else f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}'
    lic=re.sub('<[^>]+>','',i['extmetadata'].get('LicenseShortName',{}).get('value',''))
    fp=open(f'fp/{n}.txt',encoding='utf8').read(); tag=re.search(r'\{\{\s*((?:PD|Licensed-PD|self|Cc)[^{}]*)\}\}',fp,re.I)
    mk=M[p['maker']]; e=E[p['q']]; lab=e.get('labels',{})
    wd='Wikidata %s. Labels: %s. Inception: %s. Material: %s. Collection: %s. Inventory: %s. Creator: %s (born %s, died %s).'%(p['q'],'; '.join(f"{k}: {v['value']}" for k,v in lab.items()),cl(e,'P571'),cl(e,'P186'),cl(e,'P195'),cl(e,'P217'),p['maker'],mk['b'],mk['d'])
    arts=[];src=None
    if n in XA:
        lang,wt,fn=XA[n]; arts.append(f"Wikipedia ({lang}), {wt}:\n"+strip(open(fn,encoding='utf8').read())); src=f'https://{lang}.wikipedia.org/wiki/'+urllib.parse.quote(wt.replace(' ','_'))
    for lang,wt,fn in WL[p['maker']]:
        arts.append(f"Wikipedia ({lang}), {wt}:\n"+strip(open(fn,encoding='utf8').read()))
        if not src: src=f'https://{lang}.wikipedia.org/wiki/'+urllib.parse.quote(wt.replace(' ','_'))
    out.append({'key':str(n),'q':p['q'],'file':f,'title':title,'title0':t0,'artist':ART.get(p['maker'],p['maker']),'born':mk['b'],'died':mk['d'],'dateLabel':dl,'year':y,'region':region,'medium':med,'museum':mus,'dims':dims,'mm':mm,
        'imageUrl':img,'highResUrl':full,'sourceUrl':'https://commons.wikimedia.org/wiki/File:'+q,'w':i['width'],'h':i['height'],'lic':lic,'tag':tag.group(1).strip() if tag else '','noteSource':src,
        'text':'Commons file page, File:%s:\n%s\n\n%s\n\n%s'%(f,fp,wd,'\n\n'.join(arts))})
json.dump(out,open('items.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(out),collections.Counter(o['region'].split(' /')[0].split(' (')[0] for o in out))
for o in out:
    if not re.search(r'public domain|cc0|cc by',o['lic'],re.I) or not o['tag']: print('LIC?',o['key'],o['lic'],'|',o['tag'])
    if min(o['w'],o['h'])<600: print('SMALL',o['key'],o['w'],o['h'])
    if int(o['died'])>1955 or o['year']>1930: print('DATE',o['key'])
