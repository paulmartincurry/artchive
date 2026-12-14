# Thin-countries round four (14 Dec 2026): paintings from Latin America, the Philippines, Indonesia and New Zealand. Wikidata and Commons.
# Inputs beside this file: cand2.json, wd.json, sizes.json, raw/, ann.txt, th/ (500 px Commons thumbnails)
import json,re,sys,os,hashlib,urllib.parse,shutil
from chk import C,W,S,date as date0
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
A={int(l.split('|')[0]):l.rstrip('\n').split('|') for l in open('ann.txt',encoding='utf8') if l.strip()}
TRIM={'Mexico':238,'Peru':236}   # not thin countries: only the best stay
CX={514:'Chile'}   # Gil de Castro's portrait of Isabel Riquelme was painted in Santiago and hangs in Chile's history museum
DROP={63:'already on the site (VAULT-20846)',94:'already on the site (VAULT-20842)',428:"the only date on record is the maker's lifespan",538:"the date on record (1839) is the year of the event shown, not of the painting",175:"already on the site from the Met's own record",401:'dates on record contradict each other',159:'two makers on record, attribution unclear',61:'no dependable date on record',119:'no dependable date on record',
 515:'no date on record',532:'no date on record',533:'no date on record',534:'no date on record',536:'no date on record',539:'no date on record',547:'no date on record',516:'no date on record',520:'no date on record',526:'no date on record',529:'no date on record'}
# label, year, where the date comes from
DATEFIX={88:('early 20th century',1912,"Wikidata says 19th century, which cannot be right for a maker born in 1887; he died in 1921"),89:('early 20th century',1912,"Wikidata says 19th century, which cannot be right for a maker born in 1887; he died in 1921"),
 90:('early 20th century',1912,"Wikidata gives the 1900s at century precision; the maker died in 1921"),111:('before 1901',1885,"the Commons file page gives 'before 1901', the year the maker died; the timeline year is a rough placing"),
 444:('c. 1795',1795,"Wikidata says 18th century and the Commons file page 1795"),467:('early 18th century',1705,"Wikidata gives the 1700s at century precision; the maker died in 1716"),476:('early 18th century',1715,"Wikidata gives the 1700s at century precision; the maker died in 1728"),
 525:('17th century',1680,"the Commons file page gives 'Siglo XVII'"),527:('c. 1871',1871,"no date on record; 1871 is the year in the title and of the epidemic shown"),
 537:('late 18th century',1790,"the Smithsonian American Art Museum's record (1996.91.7)")}
FX={}
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
TAGFIX={}; SEEFIX={}
T={219:('España y Filipinas',None),432:('Fray Bartolomé de las Casas',None),0: ('Don José Mas Ferrer', None), 4: ('Saint John of Nepomuk (San Juan Nepomuceno)', 'San Juan Nepomuceno'), 5: ('The Nativity (La Natividad)', 'La Natividad'), 7: ('Annunciation (Anunciación)', 'Anunciación'), 8: ('The Sculptor Eduardo Rubino', None), 9: ('The Iguazú Falls (La cascada del Iguazú)', 'La cascada del Iguazú'), 11: ('Cavalry Combat in the Time of Rosas (Combate de caballería en la época de Rosas)', 'Combate de caballería en la época de Rosas'), 12: ('Cavalry Charge (Carga de caballería)', 'Carga de caballería'), 13: ('Payada in a Pulpería (Payada en una pulpería)', 'Payada en una pulpería'), 17: ('Repose (Reposo)', 'Reposo'), 19: ("The Maid's Awakening (El despertar de la criada)", 'El despertar de la criada'), 24: ('Portrait of the Poet Alfredo R. Bufano', None), 26: ('Nature in Silence (Naturaleza en silencio)', 'Naturaleza en silencio'), 32: ('Portrait of a Lady (Retrato de Señora)', 'Retrato de Señora'), 36: ('Feeding the Pigs (La comida de los cerdos)', 'La comida de los cerdos'), 37: ('Chapel of Ischilín (Capilla de Ischilín)', 'Capilla de Ischilín'), 39: ('Self-Portrait', None), 45: ('The Old Cockfighter (Gallero viejo)', 'Gallero viejo'), 49: ('Assault of the Fourth Argentine Column at the Battle of Curupaytí', None), 52: ('Still Life (Naturaleza muerta)', 'Naturaleza muerta'), 53: ('Attack of the Brazilian Squadron on the Batteries of Curupaytí (Ataque de la escuadra brasileña a las baterías de Curupaytí)', 'Ataque de la escuadra brasileña a las baterías de Curupaytí'), 54: ('Trench at Curupaytí (Trinchera de Curupaytí)', 'Trinchera de Curupaytí'), 59: ('Still Life with Pumpkins and Fruit', None), 62: ('Nocturne (Nocturno)', 'Nocturno'), 63: ('The Haystacks (Las parvas, la pampa de hoy)', 'Las parvas, la pampa de hoy'), 64: ('Landscape (Paisaje)', 'Paisaje'), 66: ('In the Heart of Nature (En plena naturaleza)', 'En plena naturaleza'), 67: ('Portrait of Cecilia R. de Peralta Ramos and Her Son (Retrato de Cecilia R. de Peralta Ramos y su hijo)', 'Retrato de Cecilia R. de Peralta Ramos y su hijo'), 68: ('Landscape with Boats (Paisaje con barcos)', 'Paisaje con barcos'), 69: ('Coastal Landscape with Sailing Boats (Paisaje de la costa con veleros)', 'Paisaje de la costa con veleros'), 70: ('Portrait of Elvira Lavalleja de Calzadilla (Retrato de la Señora Elvira Lavalleja de Calzadilla)', 'Retrato de la Señora Elvira Lavalleja de Calzadilla'), 74: ('A Sunday in the Suburbs of San Isidro (Un domingo en los suburbios de San Isidro)', 'Un domingo en los suburbios de San Isidro'), 77: ('Outskirts of Paris (Alrededores de París)', 'Alrededores de París'), 84: ('Study for Salomé (Estudio de Salomé)', 'Estudio de Salomé'), 89: ('Portrait of My Mother', None), 90: ('Self-Portrait', None), 93: ('Countrymen (Paisanos)', 'Paisanos'), 94: ('The Return of the Raid (La vuelta del malón)', 'La vuelta del malón'), 95: ('Portrait of J. C. M.', None), 96: ('Haystacks (Parvas)', 'Parvas'), 106: ('Sport (Deporte)', 'Deporte'), 108: ('Portrait of General Fructuoso Rivera (Retrato del General Fructuoso Rivera)', 'Retrato del General Fructuoso Rivera'), 111: ('Battle of Sarandí', None), 112: ('Lament (Lamento)', 'Lamento'), 116: ('Gathering at the Inn before the Meal (Tertulia en la fonda antes de comer)', 'Tertulia en la fonda antes de comer'), 130: ('Calle Ahumada in 1902 (Calle Ahumada en 1902)', 'Calle Ahumada en 1902'), 155: ('Portrait of Luis José de Orbegoso (Retrato de Luis José de Orbegoso)', 'Retrato de Luis José de Orbegoso'), 157: ('Portrait of José Olaya (Retrato de José Olaya)', 'Retrato de José Olaya'), 160: ('The Thirteen of the Isle of Gallo (Los trece de la Isla del Gallo)', 'Los trece de la Isla del Gallo'), 165: ('Going to Church: Lady and Duenna', None), 169: ('Portrait of Don Manuel de Amat y Junyent, Viceroy of Peru', None), 174: ('Entry of Viceroy Archbishop Morcillo into Potosí (Entrada del Virrey arzobispo Morcillo en Potosí)', 'Entrada del Virrey arzobispo Morcillo en Potosí'), 177: ('William Jameson', None), 186: ('The Mystical Betrothal of Saint Rose of Lima', None), 187: ('Saint Joseph with the Child', None), 190: ('Church of El Carmen (Iglesia del Carmen)', 'Iglesia del Carmen'), 192: ('Portrait of María Ibarra de Matos', None), 193: ('Diana the Huntress', None), 196: ('Patio', None), 199: ('Self-Portrait', None), 209: ('Portrait of Lily Hidalgo', None), 212: ('The Swearing-In of Pedro Santana as Governor and Captain General of Santo Domingo (Jura del gobernador capitán general de Santo Domingo don Pedro Santana)', 'Jura del gobernador capitán general de Santo Domingo don Pedro Santana'), 234: ('Posthumous Portrait of Herman Willem Daendels', None), 260: ('Te Aho', None), 298: ('Still Life: Anemones and Hyacinths', None), 319: ("The Artist's Niece, Kathleen: Portrait of a Musician", None), 327: ('Bateaux des Pommes, Paris', None), 346: ('The Phantom Canoe: A Legend of Lake Tarawera', None), 348: ('Self-Portrait Wearing a Hat', None), 378: ('Self-Portrait', None), 399: ('Untitled (Man with a Sword)', None), 411: ('Self-Portrait', None), 414: ('El Costeño (The Young Man from the Coast)', None), 425: ('The Immaculate Conception', None), 437: ('Self-Portrait', None), 438: ('Portrait of Dolores Hoyos (Retrato de Dolores Hoyos)', 'Retrato de Dolores Hoyos'), 441: ('The Inspiration of Christopher Columbus (Inspiración de Cristóbal Colón)', 'Inspiración de Cristóbal Colón'), 470: ('The Conquest of Mexico: The Reception of Moctezuma', None), 476: ('Self-Portrait', None), 478: ('From Mestizo and Indian, Coyote (De mestizo y de india produce coyote)', 'De mestizo y de india produce coyote'), 483: ('The Last Moments of Atala', None), 485: ('The Love of the Hummingbird', None), 489: ('Doña María de la Luz Padilla y Gómez de Cervantes', None), 500: ("Nun's Badge with the Virgin of the Immaculate Conception", None), 502: ('Portrait of Agustín I of Mexico', None), 511: ('Painting (La Pintura)', 'La Pintura'), 514: ('Isabel Riquelme', None), 525: ('The Home at Nazareth', None), 537: ('Our Lady of Bethlehem (Nuestra Señora de Belén)', 'Nuestra Señora de Belén'), 538: ('Assassination of Maza', None), 431: ('Moses and the Brazen Serpent and the Transfiguration of Jesus', None), 433: ('Galileo Demonstrating the New Astronomical Theories at the University of Padua', None)}
ART={'Luis Candido Lopez':'Cándido López','José María Velasco Gómez Obregón':'José María Velasco','Juan Cordero de Hoyos':'Juan Cordero','Saturnino Herrán Guinchard':'Saturnino Herrán','Jose Maria Obregon':'José María Obregón',
 'Gregorio Vasquez de Arce y Ceballos':'Gregorio Vásquez de Arce y Ceballos','Martin Tovar y Tovar':'Martín Tovar y Tovar','Daniel Hernández Morillo':'Daniel Hernández','C. F. Goldie':'Charles Frederick Goldie',
 'Baltazar de Echave Ibia':'Baltasar de Echave Ibía','Miguel González; Juan González':'Miguel González and Juan González','Pedro Lira Rencoret':'Pedro Lira','Petrus Van der Velden':'Petrus van der Velden'}
HM={'Tretyakov Gallery':'Tretyakov Gallery, Moscow','Russian Museum':'State Russian Museum, Saint Petersburg','National Gallery of Slovenia':'National Gallery of Slovenia, Ljubljana','Lithuanian National Museum of Art':'Lithuanian National Museum of Art, Vilnius',
'Kiev National Picture Gallery':'Kyiv National Picture Gallery','Latvian National Museum of Art':'Latvian National Museum of Art, Riga','Feodosia National Gallery I. K. Aivazovsky':'Aivazovsky National Art Gallery, Feodosia',
"Academician P. L. Kapitsa's Memorial Museum Office":'P. L. Kapitsa Memorial Museum, Moscow','National Museum of Serbia':'National Museum of Serbia, Belgrade','National Gallery of Armenia':'National Gallery of Armenia, Yerevan',
'Belarusian National Arts Museum':'Belarusian National Arts Museum, Minsk','National Gallery of Ireland':'National Gallery of Ireland, Dublin','National Portrait Gallery':'National Portrait Gallery, London','Imperial War Museums':'Imperial War Museums, London',
'Tate':'Tate, London','Tate Britain':'Tate, London','Penlee House Museum and Gallery':'Penlee House Gallery and Museum, Penzance','Ulster Museum':'Ulster Museum, Belfast','Aberdeen Archives, Gallery and Museums collections':'Aberdeen Art Gallery',
'Déri Museum':'Déri Museum, Debrecen','Hungarian National Gallery':'Hungarian National Gallery, Budapest','National Art Museum of Ukraine':'National Art Museum of Ukraine, Kyiv','Yale Center for British Art':'Yale Center for British Art, New Haven',
'State Historical Museum':'State Historical Museum, Moscow','Caramulo Museum':'Museu do Caramulo','Centro de Arte Moderna Gulbenkian':'Centro de Arte Moderna Gulbenkian, Lisbon','National Museum of Contemporary Art - Chiado Museum':'Museu Nacional de Arte Contemporânea do Chiado, Lisbon',
'José Malhoa Museum':'José Malhoa Museum, Caldas da Rainha','Belém Palace':'Belém Palace, Lisbon','Dionísio Pinheiro And Alice Cardoso Pinheiro Foundation':'Fundação Dionísio Pinheiro e Alice Cardoso Pinheiro, Águeda',
'museum collection of the Prague City Gallery':'Prague City Gallery','Mucha Museum':'Mucha Museum, Prague','National Museum of Art of Romania':'National Museum of Art of Romania, Bucharest',"Musée d'art moderne de Paris":"Musée d'Art Moderne de Paris",
'Museum of Fine Arts of Lyon':'Musée des Beaux-Arts de Lyon','National Academy of Arts':'National Academy of Arts, Sofia','National Art Gallery of Bulgaria':'National Art Gallery of Bulgaria, Sofia','Walker Art Gallery':'Walker Art Gallery, Liverpool',
'Pavle Beljanski Memorial Collection':'Pavle Beljanski Memorial Collection, Novi Sad','Mercer Art Gallery':'Mercer Art Gallery, Harrogate','Croatian Institute of History':'Croatian Institute of History, Zagreb','National Museum of Modern Art':'National Museum of Modern Art, Zagreb',
'Schloss Weißenstein':'Schloss Weißenstein, Pommersfelden','Art Museum of Georgia':'Art Museum of Georgia, Tbilisi','National Gallery of Iceland':'National Gallery of Iceland, Reykjavík','Museum of Modern Art':'Museum of Modern Art, New York',
'Auckland Art Gallery':'Auckland Art Gallery Toi o Tāmaki','Museum of New Zealand Te Papa Tongarewa':'Museum of New Zealand Te Papa Tongarewa, Wellington',"Musée d'Orsay":"Musée d'Orsay, Paris",'National Gallery of Victoria':'National Gallery of Victoria, Melbourne',
'Metropolitan Museum of Art':'The Metropolitan Museum of Art, New York','Victoria and Albert Museum':'Victoria and Albert Museum, London','National Museum of Slovenia':'National Museum of Slovenia, Ljubljana','Belvedere':'Belvedere, Vienna',
'Art Gallery of South Australia':'Art Gallery of South Australia, Adelaide','Fitzwilliam Museum':'Fitzwilliam Museum, Cambridge','National Library of Wales':'National Library of Wales, Aberystwyth','Design Museum':'','Slovak National Gallery':'Slovak National Gallery, Bratislava',
'Rippl-Rónai Museum':'Rippl-Rónai Museum, Kaposvár','Berlinische Galerie':'Berlinische Galerie, Berlin',"Art Museum of Estonia's painting collection":'Art Museum of Estonia, Tallinn',"Tartu Art Museum's painting collection":'Tartu Art Museum',
'The Pudil Family Foundation':'Pudil Family Foundation, Prague','Polenovo':'Polenovo Museum-Reserve','Rijksmuseum':'Rijksmuseum, Amsterdam','Uffizi Gallery':'Uffizi, Florence','Radishchev Art Museum':'Radishchev Art Museum, Saratov',
'National Galleries Scotland':'National Galleries of Scotland, Edinburgh','Universalmuseum Joanneum':'Universalmuseum Joanneum, Graz','Moscow':'','National Gallery':'National Gallery, London','City Museum of Ljubljana':'City Museum of Ljubljana',
'Art Gallery of New South Wales':'Art Gallery of New South Wales, Sydney','Kunsthalle Kiel':'Kunsthalle Kiel','National Museum Cardiff':'National Museum Cardiff','Lviv National Museum':'Lviv National Museum','National Museum of Fine Arts, Argentina':'Museo Nacional de Bellas Artes, Buenos Aires','Museu Nacional de Belas Artes':'Museu Nacional de Belas Artes, Rio de Janeiro','Juan B. Castagnino Fine Arts Museum':'Museo Castagnino, Rosario',
'National Museum of Visual Arts':'Museo Nacional de Artes Visuales, Montevideo','Museo Histórico Nacional':'Museo Histórico Nacional, Montevideo','Chilean National Museum of Fine Arts':'Museo Nacional de Bellas Artes, Santiago','Lima Art Museum':'Museo de Arte de Lima',
'National Museum of Archaeology, Anthropology, and History of Peru':'Museo Nacional de Arqueología, Antropología e Historia del Perú, Lima',"Museu Nacional d'Art de Catalunya":"Museu Nacional d'Art de Catalunya, Barcelona",'Museum of the Americas':'Museo de América, Madrid',
'Hispanic Society of America':'Hispanic Society of America, New York','Royal Botanic Gardens, Kew, Library, Art & Archives':'Royal Botanic Gardens, Kew','Museum of Colonial Art':'Museo Colonial, Bogotá','Museo de Arte Miguel Urrutia':'Museo de Arte Miguel Urrutia, Bogotá',
'National Art Gallery':'Galería de Arte Nacional, Caracas','La Casona':'La Casona, Caracas','National Museum of Fine Arts of Cuba':'Museo Nacional de Bellas Artes de Cuba, Havana','Museo del Prado':'Museo del Prado, Madrid','Museum of Fine Arts of Córdoba':'Museo de Bellas Artes de Córdoba',
'Department of Paintings of the Louvre':'Musée du Louvre, Paris','Te Whare O Rehua Sarjeant Gallery':'Sarjeant Gallery Te Whare o Rehua, Whanganui','Pitt Rivers Museum':'Pitt Rivers Museum, Oxford','Museo Nacional de Arte':'Museo Nacional de Arte, Mexico City',
'Museo Soumaya':'Museo Soumaya, Mexico City','Instituto Nacional de Antropología e Historia':'','Colección Andrés Blaisten':'Colección Andrés Blaisten, Mexico City','Louisiana State Museum':'Louisiana State Museum, New Orleans',
'Chapultepec Castle':'Museo Nacional de Historia, Chapultepec Castle, Mexico City','National Palace':'National Palace, Mexico City','Instituto Nacional de Bellas Artes y Literatura':'','Chilean National History Museum':'Museo Histórico Nacional, Santiago',
'Wellcome Collection':'Wellcome Collection, London','Smithsonian American Art Museum':'Smithsonian American Art Museum, Washington','Blanton Museum of Art':'Blanton Museum of Art, Austin'}
HX={431:'Puebla Cathedral',506:'Museo de Aguascalientes'}
SAME=set('Fundación Banco Santander|Brooklyn Museum|Blackburn Museum and Art Gallery|National Gallery Singapore|Dunedin Public Art Gallery|Rotorua Museum|Towner Eastbourne|Perth Art Gallery|National Trust|Berwick Museum and Art Gallery|Puebla Cathedral|Colección Patricia Phelps de Cisneros|Museum of Fine Arts, Budapest|Dallas Museum of Art|Cusco Cathedral'.split('|'))
MX={449:'Oil on fabric mounted on paperboard',7:''}
PAPER={165,166,168,68,69,74,24,287,354,355,399,419}
def date(k):
    i=int(k[1:])
    if i in DATEFIX: return DATEFIX[i][0],DATEFIX[i][1],'fix'
    return date0(k)
def MRF(reg): return 'East & Inner Asia' if reg in('Philippines','Indonesia') else 'Africa, Oceania & Indigenous Americas' if reg=='New Zealand' else 'Americas'
SMALLW={'a','an','the','of','in','on','at','to','and','from','with','by','for','near','de','du','la','le','à','as'}
def tcase(t):
    w=t.split(' ')
    return ' '.join(x if (i and x.lower() in SMALLW) or not x[:1].islower() else x[:1].upper()+x[1:] for i,x in enumerate(w))
def med(i,w):
    if i in MX: return MX[i]
    m=set(w.get('matLabel') or [])
    sup=next((v for k,v in (('canvas','canvas'),('panel','panel'),('copper','copper'),('wood','wood'),('cardboard','cardboard'),('paperboard','cardboard'),('plywood','plywood'),('paper','paper')) if k in m),None)
    for k,v in (('oil paint','Oil'),('watercolor paint','Watercolour'),('pastel','Pastel'),('tempera','Tempera'),('gouache paint','Gouache')):
        if k in m and sup: return f'{v} on {sup}'
    return ''
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]; man=[]; held=[]; trimmed=[]
for i in sorted(A):
    k='e%03d'%i; c=C[k]; w=W[c['q']]; an=A[i]; reg=CX.get(i,c['c'])
    if int(an[3])<TRIM.get(reg,0): trimmed.append((i,c['artist'],c['title'],reg)); continue
    fn=c['img']; sz=S[fn.replace('_',' ')]; fxtag=None
    if i in FX: fn,sz,fxtag=FX[i]; fn=fn.replace(' ','_')
    W0,H0=[int(x) for x in sz.split('x')]
    if i in DROP: held.append((i,c['artist'],c['title'],DROP[i])); continue
    if max(W0,H0)<700: held.append((i,c['artist'],c['title'],f'file too small ({sz})')); continue
    subj,mood,score,see,tags=SUBJ[an[1]],an[2],int(an[3]),an[4].strip(),an[5].strip()
    if i in TAGFIX: assert TAGFIX[i][0] in tags,(i,tags); tags=tags.replace(*TAGFIX[i])
    if i in SEEFIX: assert SEEFIX[i][0] in see,(i,see); see=see.replace(*SEEFIX[i])
    a0='; '.join(w.get('crLabel') or [c['artist']]); artist=ART.get(a0,a0); assert not re.match(r'Q\d+$',artist),(i,artist)
    t0=c['title'].strip(); t,orig=T.get(i,(tcase(t0),None)); t=t if i in T else t.rstrip('.')
    dt=date(k); assert dt,i; dl,y0,dsrc=dt
    if y0>1930: held.append((i,c['artist'],c['title'],'dated after 1930')); continue
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(i,t,artist); have.add(key(t,artist))
    mr=MRF(reg)
    hs=[x for x in (w.get('collLabel') or []) if not x.startswith('http') and not re.match(r'Q\d+$',x)]
    h0=hs[0] if hs else ''
    if h0=='National Gallery' and any(x.startswith('Tate') for x in hs): h0='Tate'
    mus=HX[i] if i in HX else HM[h0] if h0 in HM else h0 if h0 in SAME else ''
    if h0 and h0 not in HM and h0 not in SAME and i not in HX: print('NOHOLDERMAP',i,hs)
    if h0=='National Gallery': print('NG',i,artist,t,hs)
    md=med(i,w)
    enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    big=f'https://upload.wikimedia.org/wikipedia/commons/{hx[0]}/{hx[:2]}/{enc}'
    img=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/{pre}960px-{enc}{suf}' if (W0>960 or pre) else big
    n+=1; vid=f'VAULT-{n}'; page='https://commons.wikimedia.org/wiki/File:'+enc
    st=(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' '+mus.lower()+' '+reg.lower())[:400]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':md,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,
      'macroMedium':'Scroll & Paper' if i in PAPER else 'Painting','sourceUrl':page,'museum':mus,'note':'','noteSource':page,'noteRev':4,'iconicScore':score,'searchTags':st,'isSeed':True,'audit':'verified','grow':'countries4',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W0/H0,3),'imageUrl':img,'highResUrl':big}
    if orig: rec['titleOriginal']=orig
    if not md: rec['mediumBlank']=True
    pdt=fxtag or ', '.join(x for x in c['tags'] if x.startswith(('pd','licensed-pd','cc0','cc-zero','museu'))) or ', '.join(c['tags'])
    note=f"Thin-countries round four, 14 Dec 2026. Title, maker"+(', medium' if md else '')+(' and holder' if mus else '')+f" from the work's Wikidata record ({c['q']}) and its Wikimedia Commons file ({fn.replace('_',' ')}), which carries a public-domain tag ({pdt})."
    if i in FX: note+=f" Wikidata's own picture ({c['img'].replace('_',' ')}) is small, so a larger Commons file of the same painting is used."
    note+=" Date from the Commons file page." if dsrc=='commons' else f" Date: {DATEFIX[i][2]}." if dsrc=='fix' else " Date from the Wikidata record."
    if t!=t0: note+=f" Wikidata's title: {t0}."+(" The English is Claude's translation." if orig else '')
    if artist!=a0: note+=f" Maker as Wikidata gives it: {a0}."
    if i in CX: note+=f" Filed under {reg}; the candidate list had the maker under {c['c']}."
    if not mus: note+=" No public holder is shown: the record gives a private or unknown collection."
    dy=max(int(x[:4]) for x in w['death']) if w.get('death') else None
    if dy and dy>1925: note+=f" The maker died in {dy}."
    note+=" Size is left off because Wikidata gives it without a dependable unit."
    note+=f" The picture is Commons' 960 px rendering and the full-size link is the original file ({W0:,} × {H0:,} px)." if img!=big else f" The picture is the original Commons file ({W0:,} × {H0:,} px)."
    rec['auditNote']=note+" Image looked at on a contact sheet of Commons thumbnails."
    d.append(rec); added.append((vid,i,t[:50],artist[:24],dl,md[:18],reg[:9],mus[:30])); desc.append({'id':vid,'d':see}); man.append({'id':vid,'idx':i,'key':k,'q':c['q'],'file':fn,'artist':artist,'title':t,'country':reg})
    if APPLY: shutil.copy(f'alt/{i}.jpg' if i in FX else f'th/{k}.jpg',f'/home/claude/vis/img/{vid}.jpg')
import collections
print(len(added),'held',len(held),'trimmed',len(trimmed),collections.Counter(x[6] for x in added).most_common())
if '-v' in sys.argv: [print(' ',*x,sep=' | ') for x in added]
json.dump(held,open('held.json','w'),ensure_ascii=False,indent=0); json.dump(trimmed,open('trimmed.json','w'),ensure_ascii=False,indent=0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/countries4.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(man,open('manifest.json','w'),ensure_ascii=False); print('APPLIED')
