# Thin-countries round one (13 Dec 2026). Builds records from the second-look sheet.
# Inputs beside this file: keep2.json, look.json, cand2.json, wd.json, raw/, ann2.txt, sizes.json, crop/
import json,re,sys,os,hashlib,urllib.parse
from PIL import Image
from meta import C,W,date
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
L=json.load(open('look.json')); K=json.load(open('keep2.json')); S=json.load(open('sizes.json'))
A={int(l.split('|')[0]):l.split('|') for l in open('ann2.txt',encoding='utf8').read().split('\n') if l.strip()}
DROP={318,335}  # no date on record
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
# title overrides: idx -> (title shown, holder/Wikidata title kept in titleOriginal or None)
T={5:('Corpus Christi Procession (Procissão Corpus Christi)','Procissão Corpus Christi'),10:('Bathing Beach, Póvoa de Varzim (Praia de Banhos, Póvoa de Varzim)','Praia de Banhos, Póvoa de Varzim'),
11:('Portrait of Antero de Quental (Retrato de Antero de Quental)','Retrato de Antero de Quental'),13:("The Lion's Group (O Grupo do Leão)",'O Grupo do Leão'),14:('Camões and the Tágides',None),
19:('The Blue Blouse',None),21:('Missing Boat',None),44:('Sad Inheritance (Triste herencia)','Triste herencia'),47:('The Judgement of Paris (El Juicio de Paris)','El Juicio de Paris'),
49:('Señora de Sorolla in Black',None),55:('Still Life with Game Fowl, Vegetables and Fruits',None),56:('Queen Isabel la Católica Dictating Her Last Will and Testament (Doña Isabel la Católica dictando su testamento)','Doña Isabel la Católica dictando su testamento'),
62:('Decadent Young Woman (Joven decadente)','Joven decadente'),64:('The Charge (La Carga)','La Carga'),65:('The Execution of the Comuneros of Castile (Ejecución de los comuneros de Castilla)','Ejecución de los comuneros de Castilla'),
66:('The Execution of Torrijos and His Companions on the Beach at Málaga',None),67:('Garrote vil',None),72:('The Bell of Huesca (La campana de Huesca)','La campana de Huesca'),82:('Bogatyrs (Heroes)',None),87:('Rye',None),90:('Vladimirka',None),
101:('On White II (Auf Weiss II)','Auf Weiss II'),111:('The Mother of God with the Child',None),113:('Colourful Life (Das bunte Leben)','Das bunte Leben'),117:('Indian Summer (Babie lato)','Babie lato'),133:('Italian Midday',None),
137:("Merchant's Wife at Tea",None),190:("Midsummer Eve Bonfire on Skagen Beach (Sankt Hansblus på Skagen strand)",'Sankt Hansblus på Skagen strand'),
194:("Albertine in the Police Doctor's Waiting Room (Albertine i politilægens venteværelse)",'Albertine i politilægens venteværelse'),195:('The Wild Hunt of Odin',None),
212:('The Meeting on the Turret Stairs (Hellelil and Hildebrand)','Hellelil and Hildebrand, the meeting on the turret stairs'),213:('A Connemara Girl',None),220:("Le Chef de l'Hôtel Chatham, Paris",None),228:('Charles Dickens',None),229:('A Convoy, North Sea',None),
241:('True Portrait of Marguerite Bourgeoys (Vrai portrait de Marguerite Bourgeoys)','Vrai portrait de Marguerite Bourgeoys'),244:("Autumn Foliage (Feuillage d'automne)",None),257:('A Break Away!',None),
261:("The Purple Noon's Transparent Might",None),264:('The White Glove',None),265:('Anzacs Bathing',None),266:('Anzac, the Landing 1915',None),271:('A Sergeant of the Light Horse',None),272:('Across the Black Soil Plains',None),273:('Pan Is Dead (Still Life)',None),
280:('The Boy with the Palette',None),282:('Departure of the Orient, Circular Quay',None),283:('The Hot Sands, Mustapha, Algiers',None),285:('The National Game',None),286:('Still Glides the Stream, and Shall for Ever Glide',None),
288:('Bad News (Más Notícias)','Más Notícias'),290:('The Last Tamoio',None),292:('Battle of Guararapes (Batalha dos Guararapes)','Batalha dos Guararapes'),294:('Gold Cycle (Ciclo do Ouro)','Ciclo do Ouro'),296:('Passage of the Chaco (Passagem do Chaco)','Passagem do Chaco'),
297:('Departure of the Monsoon Expedition (Partida da Monção)','Partida da Monção'),298:('Passage of Humaitá (Passagem de Humaitá)','Passagem de Humaitá'),305:('Loading the Canoes (Carga de Canoas)','Carga de Canoas'),307:('Girl in the Wheat Field (Moça no trigal)','Moça no trigal'),
308:('The Spat (Arrufos)','Arrufos'),312:('Without Bread and Without Work (Sin pan y sin trabajo)','Sin pan y sin trabajo'),313:('The Return of the Raid (La vuelta del malón)','La vuelta del malón'),315:('In the Sun (Al solcito)','Al solcito'),
317:('The Haystacks (Las parvas)','Las parvas (la pampa de hoy)'),319:('Self-Portrait (Autorretrato)','Autorretrato'),321:('The Manila Shawls (Los mantones de Manila)','Los mantones de Manila'),322:('The Goat Pen (El corral de las cabras)','El corral de las cabras'),
323:('The Soup of the Poor',None),324:('After the Battle of Curupaytí (Después de la Batalla de Curupaytí)','Después de la Batalla de Curupaytí'),326:('A Halt in the Country (Un alto en el campo)','Un alto en el campo'),
331:('The Oath of the Thirty-Three Orientals (El juramento de los Treinta y Tres Orientales)','El juramento de los Treinta y Tres Orientales'),332:('Café Impression: Portrait of Bernabé Michelena (Impresión de caffe. Rto. Planista. Bernabé Michelena)','Impresión de caffe. Rto. Planista. Bernabé Michelena'),
336:('The Offering',None),338:('The Brother of San Miguel (El cofrade de San Miguel)','El cofrade de San Miguel'),342:('The Great Comet of 1882 (Gran Cometa de 1882)','Gran Cometa de 1882'),343:('Cardón, State of Oaxaca (Cardón, Estado de Oaxaca)','Cardón, Estado de Oaxaca'),
344:('Indian Women of Oaxaca (Indias de Oaxaca)','Indias de Oaxaca'),349:('The Broken Lance (La vara rota)','La vara rota'),351:('Charlotte Corday (Carlota Corday)','Carlota Corday'),353:('The Liberator in Campaign Dress (El Libertador en traje de campaña)','El Libertador en traje de campaña'),
354:('The Hailstorm at Reims (El Granizo de Reims)','El Granizo de Reims'),356:('The Founding of Santiago (La fundación de Santiago)','La fundación de Santiago'),357:('The Geography Lesson',None),359:("Piérola's Entry into Lima through the Cocharcas Gate (Entrada de Piérola a Lima por la Puerta de Cocharcas)",None),
360:('The Capture of Atahualpa (La captura de Atahualpa)','La captura de Atahualpa'),362:('The Last Cartridge (El último cartucho)','El último cartucho'),363:('The Reply (La respuesta)','La respuesta'),368:('Lady Sitting by the Sea',None),
379:('Ferdowsi Reading the Shahnameh to Shah Mahmud of Ghazni',None),390:('The Lighting of the Tobacco Pipe',None),395:('The Naughty Grandson (Der böse Enkel)','Der böse Enkel'),398:('Lennuk',None),399:('Mary Rose Tudor',None),400:('Death of the Miser',None),
401:('Tunisian Girl (Bedouin Woman in White)',None),402:('Night Motif from Capri',None),405:('Portrait of a Man',None),413:('Hermine in a Large Hat (Hermine au grand chapeau)','Hermine au grand chapeau'),417:('The Harbour (Der Hafen)','Der Hafen'),
419:('The Astronomer (Der Astronom)','Der Astronom (Zyklus Arbeit)'),427:('Departure of the Six Canoes from Rarotonga for New Zealand',None),431:('Will She Weather It?',None),438:('Portrait of King Yeongjo',None),436:('Geumgang in Autumn',None),
442:('Golestan Palace Springhouse',None),444:('The Egyptian Man',None),445:('The Baghdadi Goldsmith',None),450:('Sister Tone (Motra Tone)','Motra Tone'),452:("Old Man in Front of Children's Graves",None),457:('Goethe in the Harem (Haremde Goethe)','Haremde Goethe'),460:("The Girls' Atelier",None),
77:('Girl with Peaches',None),107:('Moscow Courtyard',None),42:('Boy with a Dog',None),37:('The Holy Family with a Little Bird',None),40:('The Defence of Cádiz Against the English',None),12:('The Drama of Inês de Castro',None),
116:('Saint Nicholas of Myra Saves Three Innocents from Death',None),193:('Leiv Eirikson Discovering America',None),200:('Low Church Devotion (Haugianerne)',None),206:('Grindelwald Glacier',None),209:('After First Communion',None),
252:('A Holiday at Mentone',None),260:("Fire's On",None),109:('Brig Mercury Attacked by Two Turkish Ships',None),129:('Appearance of Jesus Christ to Mary Magdalene',None),148:('Little Girl in a Fur Coat',None),9:('Waiting for the Boats',None),
287:('Gippsland, Sunday Night, February 20th, 1898',None),22:('Vasco da Gama before the Samorim of Calicut',None),372:('The Parisian Life',None),374:('Tampuhan',None),263:('Menin Gate at Midnight',None),386:('Train in Kakheti',None),384:("Bego's Friends",None)}
T.update({0:('Greyhounds (Os galgos)','Os galgos'),43:('Saint Francis Embracing Christ on the Cross',None),46:('Clotilde Seated on the Sofa',None),57:('Witches Going to Their Sabbath',None),157:('Woman Carrying Brushwood',None),169:('View of Trau at Sunset',None),
 205:('Braiding Her Hair',None),249:('Spring Break-up, North River',None),309:('The Silversmith',None),310:('Self-Portrait',None),425:('Self-Portrait',None),316:('Indolent Women',None),378:('Semiramis at the Corpse of Ara the Beautiful',None),397:('Landscape with a Red Cloud',None),422:('Self-Portrait with a Dog',None)})
ART={'Francisco Goya':'Francisco de Goya','Joaquín Sorolla':'Joaquín Sorolla y Bastida','Vicente López Portaña':'Vicente López y Portaña','Peder Severin Krøyer':'P. S. Krøyer','Michael Sittow':'Michel Sittow','Q983949':'Józef Chełmoński','Q469063':'Jules Pascin',
 'Saturnino Herrán Guinchard':'Saturnino Herrán','José María Velasco Gómez Obregón':'José María Velasco','Vassili Vladimirovich Pukiryov':'Vasily Pukirev','Luis Candido Lopez':'Cándido López','Mainie Harriet Jellett':'Mainie Jellett','Maurice Galbraith Cullen':'Maurice Cullen',
 'George Washington Lambert':'George W. Lambert','Pedro Lira Rencoret':'Pedro Lira','Anonymous master of Hell':'Maker unknown','Joaquín Mir Trinxet':'Joaquim Mir','William Beckwith McInnes':'W. B. McInnes','Clas Edvard Friström':'Edward Friström','Hans Gude; Adolph Tidemand':'Adolph Tidemand and Hans Gude','Jo Seokjin; Chae Yong-sin':'Chae Yong-sin and Jo Seok-jin'}
AX={31:'Attributed to Francisco de Goya'}
# region by maker (the maker's own country), else the candidate list's country
REG={'Poland':['Aleksander Gierymski','Józef Chełmoński','Walenty Wańkowicz','Henryk Siemiradzki'],'Latvia':['Janis Rozentāls','Jēkabs Kazaks','Vilhelms Purvītis'],'Ukraine':['Arkhip Kuindzhi'],'Denmark':['P. S. Krøyer'],
 'Slovakia':['Mikuláš Galanda'],'Armenia':['Vardges Sureniants'],'Georgia':['Niko Pirosmani'],'Albania':['Kolë Idromeno'],'Germany':['Wassily Kandinsky'],'France':['Juan Gris'],'Brazil':['Alejandro Cicarelli']}
R2={x:r for r,l in REG.items() for x in l}
RX={111:'Ukraine (Kyiv)',355:'Brazil (Rio de Janeiro)',15:'Portugal'}
CN={'NewZealand':'New Zealand','Czechia':'Czechia'}
MR={'Europe':'Portugal Spain Russia Czechia Hungary Norway Ireland Estonia Greece Romania Latvia Bulgaria Croatia Serbia Poland Ukraine Denmark Slovakia Georgia Albania Germany France'.split(),
 'Americas':'Brazil Canada Argentina Venezuela Mexico Peru Uruguay Chile Cuba'.split(),'Africa, Oceania & Indigenous Americas':['Australia','New Zealand'],'East & Inner Asia':['Korea','Philippines'],'Near East & South Asia':['Iran','India','Turkey','Armenia']}
M2={c:m for m,l in MR.items() for c in l}
HM={'Art Gallery of New South Wales':'Art Gallery of New South Wales, Sydney','Art Gallery of Ontario':'Art Gallery of Ontario, Toronto','Art Gallery of South Australia':'Art Gallery of South Australia, Adelaide','Art Gallery of Western Australia':'Art Gallery of Western Australia, Perth',
"Art Museum of Estonia's painting collection":'Art Museum of Estonia, Tallinn','Art Museums of Bergen':'KODE, Bergen','KODE Art museums and composer homes':'KODE, Bergen','Auckland Art Gallery':'Auckland Art Gallery Toi o Tāmaki','Australian War Memorial':'Australian War Memorial, Canberra',
'Belvedere':'Belvedere, Vienna','Hermitage Museum':'Hermitage Museum, Saint Petersburg','Centro de Arte Moderna Gulbenkian':'Centro de Arte Moderna Gulbenkian, Lisbon','Chilean National Museum of Fine Arts':'Museo Nacional de Bellas Artes, Santiago','Christian Museum':'Christian Museum, Esztergom',
'Círculo del Liceo':'Círculo del Liceo, Barcelona','Déri Museum':'Déri Museum, Debrecen',"Enn Kunila's art collection":'Enn Kunila Collection','Feodosia National Gallery I. K. Aivazovsky':'Aivazovsky National Art Gallery, Feodosia','Gemäldegalerie Berlin':'Gemäldegalerie, Berlin',
'Georgian National Museum':'Georgian National Museum, Tbilisi','Golestan Palace':'Golestan Palace, Tehran','Grão Vasco National Museum':'Grão Vasco National Museum, Viseu','Hillwood Estate, Museum & Gardens':'Hillwood Estate, Museum & Gardens, Washington','Hirschsprung Collection':'The Hirschsprung Collection, Copenhagen',
'Hungarian National Gallery':'Hungarian National Gallery, Budapest','Imperial War Museum London':'Imperial War Museum, London','Imperial War Museums':'Imperial War Museum, London','Irish Museum of Modern Art':'Irish Museum of Modern Art, Dublin','José Malhoa Museum':'José Malhoa Museum, Caldas da Rainha',
'Kansong Art Museum':'Kansong Art Museum, Seoul','Kunsthistorisches Museum':'Kunsthistorisches Museum, Vienna','Latvian National Museum of Art':'Latvian National Museum of Art, Riga','Lenbachhaus':'Lenbachhaus, Munich','Library, Museum and Document Center of Iran Parliament':'Library, Museum and Document Center of Iran Parliament, Tehran',
'Lima Art Museum':'Museo de Arte de Lima','Machado de Castro National Museum':'Machado de Castro National Museum, Coimbra','Mauritshuis':'Mauritshuis, The Hague','Metropolitan Museum of Art':'The Metropolitan Museum of Art, New York','Munch Museum':'Munch Museum, Oslo','Museo Bolivariano':'Museo Bolivariano, Caracas',
'Museo Nacional Centro de Arte Reina Sofía':'Museo Reina Sofía, Madrid','Museo Nacional de Arte':'Museo Nacional de Arte, Mexico City','Museo del Prado':'Museo del Prado, Madrid','Museu Histórico Nacional collection':'Museu Histórico Nacional, Rio de Janeiro',"Museu Nacional d'Art de Catalunya":"Museu Nacional d'Art de Catalunya, Barcelona",
'Museu Nacional de Belas Artes':'Museu Nacional de Belas Artes, Rio de Janeiro','Museu Paulista collection':'Museu Paulista, São Paulo','Museum Boijmans Van Beuningen':'Museum Boijmans Van Beuningen, Rotterdam','Museum Ludwig':'Museum Ludwig, Cologne','Museum of Grenoble':'Musée de Grenoble','Museum of Montserrat':'Museu de Montserrat',
'Museum of the Fighters of Morro de Arica':'Museo de los Combatientes del Morro de Arica, Lima',"Musée National d'Art Moderne":"Musée National d'Art Moderne, Centre Pompidou, Paris","Musée d'Orsay":"Musée d'Orsay, Paris",'National Art Gallery':'Galería de Arte Nacional, Caracas','National Art Gallery of Albania':'National Art Gallery of Albania, Tirana',
'National Gallery':'National Gallery, London','National Gallery of Armenia':'National Gallery of Armenia, Yerevan','National Gallery of Athens':'National Gallery, Athens','National Gallery of Australia':'National Gallery of Australia, Canberra','National Gallery of Canada':'National Gallery of Canada, Ottawa','National Gallery of Georgia':'National Gallery of Georgia, Tbilisi',
'National Gallery of Ireland':'National Gallery of Ireland, Dublin','National Gallery of Modern Art':'National Gallery of Modern Art, New Delhi','National Gallery of Norway':'National Museum, Oslo','National Museum of Art, Architecture and Design':'National Museum, Oslo','National Gallery of Victoria':'National Gallery of Victoria, Melbourne',
'National Museum Soares dos Reis':'National Museum Soares dos Reis, Porto','National Museum of Ancient Art':'Museu Nacional de Arte Antiga, Lisbon','National Museum of Archaeology, Anthropology, and History of Peru':'National Museum of Archaeology, Anthropology and History of Peru, Lima',
'National Museum of Contemporary Art - Chiado Museum':'National Museum of Contemporary Art (Museu do Chiado), Lisbon','National Museum of Fine Arts of Cuba':'Museo Nacional de Bellas Artes, Havana','National Museum of Fine Arts, Argentina':'Museo Nacional de Bellas Artes, Buenos Aires','National Museum of Korea':'National Museum of Korea, Seoul',
'National Museum of Modern Art':'National Museum of Modern Art, Zagreb','National Museum of Serbia':'National Museum of Serbia, Belgrade','National Museum of Visual Arts':'Museo Nacional de Artes Visuales, Montevideo','National Museum of the Philippines':'National Museum of the Philippines, Manila','National Palace Museum of Korea':'National Palace Museum of Korea, Seoul',
'National Portrait Gallery':'National Portrait Gallery, London','Palacio de las Cortes':'Congress of Deputies, Madrid','Penlee House Museum and Gallery':'Penlee House Gallery & Museum, Penzance','Pera Museum':'Pera Museum, Istanbul','Pinacoteca Ruben Berta':'Pinacoteca Ruben Berta, Porto Alegre','Reales Alcázares':'Real Alcázar, Seville',
'Revoltella Museum':'Revoltella Museum, Trieste','Royal Academy of Arts':'Royal Academy of Arts, London','Royal Academy of Fine Arts of San Fernando':'Real Academia de Bellas Artes de San Fernando, Madrid','Russian Museum':'State Russian Museum, Saint Petersburg','Senate of Spain':'Senate of Spain, Madrid','Slovak National Gallery':'Slovak National Gallery, Bratislava',
'Sorolla Museum':'Sorolla Museum, Madrid',"St. Cyril's Church":"St Cyril's Church, Kyiv",'State Library of New South Wales':'State Library of New South Wales, Sydney','State Museum of Oriental Art':'State Museum of Oriental Art, Moscow',"Tartu Art Museum's painting collection":'Tartu Art Museum',"Tartu Art Museum's watercolor collection":'Tartu Art Museum',
'Tate':'Tate, London','Te Whare O Rehua Sarjeant Gallery':'Sarjeant Gallery Te Whare o Rehua, Whanganui','The Artistic-Cultural Collection of the Governmental Palaces of the State of São Paulo':'Acervo Artístico-Cultural dos Palácios do Governo do Estado de São Paulo','The Storting’s art collection':'The Storting, Oslo',
'Tretyakov Gallery':'Tretyakov Gallery, Moscow','Van Gogh Museum':'Van Gogh Museum, Amsterdam','Veracruz State Art Museum':'Museo de Arte del Estado de Veracruz, Orizaba','Victoria Memorial':'Victoria Memorial, Kolkata','Victoria and Albert Museum':'Victoria and Albert Museum, London','Aguascalientes Museum':'Museo de Aguascalientes',
'Belarusian National Arts Museum':'Belarusian National Arts Museum, Minsk','Bristol City Museum & Art Gallery':'Bristol Museum & Art Gallery','Marguerite Bourgeoys Museum':'Marguerite Bourgeoys Museum, Montreal','Mucha Foundation':'Mucha Foundation, Prague','Skagens Museum':'Skagens Museum','Museu de Lisboa':'Museu de Lisboa'}
HX={42:'Hermitage Museum, Saint Petersburg',44:'Fundación Bancaja, Valencia',56:'Museo del Prado, Madrid',149:'Café Slavia, Prague',180:'Gothenburg Museum of Art',190:'Skagens Museum',336:'Museo Nacional de Arte, Mexico City',355:'Pinacoteca de São Paulo',412:'Buffalo AKG Art Museum',
 457:'State Art and Sculpture Museum, Ankara',270:'National Gallery of Australia, Canberra',349:'Galería de Arte Nacional, Caracas',441:'Golestan Palace, Tehran'}
HBLANK={57,83,140,151,156,161,168,169,249,250,276,307,374,456,390,391,453,344,20}
DX={194:('1887',1887,'the English Wikipedia article on the painting'),202:('1875–76',1875,'the English Wikipedia article on the painting'),223:('1840',1840,'the English Wikipedia article on the painting (shown at the Royal Academy in 1840)'),213:('1870s',1870,'the English Wikipedia article on the painting (early 1870s)'),389:('before 1888',1887,'the English Wikipedia article on the painting'),446:('1887–88',1887,'the Commons file page (1305 AH)'),44:('1899',1899,'the Commons file page'),268:('1912',1912,'the Commons file page'),294:('1922',1922,'the Commons file page'),360:('c. 1920–27',1920,'the Commons file page'),
 12:('1901–04',1901,'the Commons file page'),97:('1889–90',1889,'the Commons file page'),71:('1906–09',1906,'the Commons file page'),332:('1913–14',1913,'the Commons file page')}
MX={51:'Oil, collage and graphite on canvas',157:'Oil on panel',185:'Oil on canvas',212:'Watercolour and gouache on paper',254:'Oil on canvas on composition board',398:'Tempera, pastel, graphite, silver and bronze paint',407:'Watercolour on cardboard',57:'Oil on poplar panel',
 111:'',386:'Oil on oilcloth',384:'Oil on oilcloth',385:'',48:'Oil on panel',215:'Gouache',447:'Tempera on paper',143:'Tempera on canvas',175:'Tempera on wood',401:'Pastel on paper',402:'Pastel on paper',56:'Oil on canvas',31:'Oil on canvas',161:'Oil on canvas',169:'Oil on canvas',
 168:'Oil on canvas',391:'Oil on canvas',446:'Oil on canvas',349:'Oil on canvas',353:'Oil on canvas',332:'Oil on cardboard',336:'Oil on canvas',250:'Oil on canvas',249:'Oil on panel'}
PAPER={212,215,398,407,401,402,447,434,436,438,439}
def med(i,w):
    if i in MX: return MX[i]
    m=set(w.get('matLabel') or [])
    if 'oil paint' in m:
        for k,v in (('canvas','canvas'),('panel','panel'),('cardboard','cardboard')):
            if k in m: return 'Oil on '+v
    return ''
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]; man=[]
for i in K:
    if i in DROP: continue
    k=L[i]; c=C[k]; w=W[c['q']]; an=A[i]; assert an[1]!='X',i
    subj,mood,score,see,tags=SUBJ[an[1]],an[2],int(an[3]),an[4].strip(),an[5].strip()
    a0='; '.join(w.get('crLabel') or [c['artist']]); artist=AX.get(i) or ART.get(a0,a0); assert not re.match(r'Q\d+$',artist),(i,artist)
    t0=c['title'].strip(); t,orig=T.get(i,(t0,None)); t=t.rstrip('.')
    dt=DX.get(i) or date(k); assert dt,i; dl,y0,dsrc=dt; assert y0<=1930,(i,y0)
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(i,t,artist); have.add(key(t,artist))
    ctry=CN.get(c['c'],c['c']); reg=RX.get(i) or R2.get(artist) or ctry; mr=M2[reg.split(' (')[0]]
    hs=[x for x in (w.get('collLabel') or []) if not x.startswith('http') and not re.match(r'Q\d+$',x)]
    mus='' if i in HBLANK else HX.get(i) or (HM.get(hs[0],hs[0]) if hs else '')
    md=med(i,w)
    fn=c['img']; enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    W0,H0=[int(x) for x in S[i].split('x')]
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    big=f'https://upload.wikimedia.org/wikipedia/commons/{hx[0]}/{hx[:2]}/{enc}'
    img=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/{pre}960px-{enc}{suf}' if (W0>960 or pre) else big
    n+=1; vid=f'VAULT-{n}'; page='https://commons.wikimedia.org/wiki/File:'+enc
    st=(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' '+mus.lower()+' '+reg.split(' (')[0].lower())[:400]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':md,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,
      'macroMedium':'Scroll & Paper' if i in PAPER else 'Painting','sourceUrl':page,'museum':mus,'note':'','noteSource':page,'noteRev':4,'iconicScore':score,'searchTags':st,'isSeed':True,'audit':'verified','grow':'countries1',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W0/H0,3),'imageUrl':img,'highResUrl':big}
    if orig: rec['titleOriginal']=orig
    if not md: rec['mediumBlank']=True
    pdt=', '.join(x for x in c['tags'] if x.startswith(('pd','licensed-pd','cc0','cc-zero'))) or ', '.join(c['tags'])
    note=f"Thin-countries round one, 13 Dec 2026. Title, maker"+(', medium' if md else '')+(' and holder' if mus else '')+f" from the work's Wikidata record ({c['q']}) and its Wikimedia Commons file ({fn.replace('_',' ')}), which carries a public-domain tag ({pdt})."
    note+=f" Date from {dsrc}." if i in DX else (" Date from the Commons file page." if dsrc=='commons' else " Date from the Wikidata record.")
    if t!=t0: note+=f" Wikidata's title: {t0}."+(" The English is Claude's translation." if orig and i not in (44,56,101,113,117,190,194,212,312,362) else '')
    if artist!=a0: note+=f" Maker as Wikidata gives it: {a0}."
    if i==31: note+=" The Prado, which once gave the painting to Goya outright, questioned the attribution in 2008–09 and now labels it as attributed to Goya; the label here follows that."
    if i==441: note+=" The date is uncertain: Wikidata says 1896, the Commons page 1882 and the English Wikipedia article 1876."
    if i==15: note+=" Wikidata credits an anonymous Portuguese master."
    if i==438: note+=" The Commons page says this is the 1900 copy of a 1744 original."
    if not mus: note+=" No public holder is shown: the record gives a private or unknown collection."
    dy=max(int(x[:4]) for x in w['death']) if w.get('death') else None
    if dy and dy>1925: note+=f" The maker died in {dy}."
    note+=" Size is left off because Wikidata gives it without a dependable unit."
    note+=f" The picture is Commons' 960 px rendering and the full-size link is the original file ({W0:,} × {H0:,} px)." if img!=big else f" The picture is the original Commons file ({W0:,} × {H0:,} px)."
    rec['auditNote']=note+" Image looked at on a contact sheet in a browser."
    d.append(rec); added.append((vid,i,t[:50],artist[:24],dl,md[:18],reg[:14],mus[:30])); desc.append({'id':vid,'d':see}); man.append({'id':vid,'idx':i,'key':k,'q':c['q'],'file':fn})
    if APPLY:
        im=Image.open(f'crop/{i}.jpg').convert('RGB'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',*x,sep=' | ') for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/countries1.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(man,open('manifest.json','w'),ensure_ascii=False); print('APPLIED')
