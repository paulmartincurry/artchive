# Thin-countries round three (14 Dec 2026): Russia, Ukraine, Ireland, Wales, Portugal, Hungary, Czechia, Romania, the Balkans, the Baltics, Belarus, Georgia, Armenia, Iceland. Wikidata and Commons.
# Inputs beside this file: cand2.json, wd.json, sizes.json, raw/, ann.txt, th/ (500 px Commons thumbnails), alt/ (replacement files)
import json,re,sys,os,hashlib,urllib.parse,shutil
from chk import C,W,S,date
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
A={int(l.split('|')[0]):l.rstrip('\n').split('|') for l in open('ann.txt',encoding='utf8') if l.strip()}
TRIM={'Russia':238,'Hungary':236,'Czechia':236,'Ireland':236}   # countries that already had a round: only the best stay
CX={441:'Belarus',442:'Belarus',134:'Ukraine',220:'Ukraine',514:'Ukraine',515:'Ukraine'}   # filed where the maker worked or was born
DROP={219:'date runs past 1930 (1926–1932)',512:'dated 1930–1931',475:'no dependable date on record',484:'no dependable date on record',703:'no dependable date on record',354:'no dependable date on record',347:'no dependable date on record',
      560:'no dependable title on record',292:'already on the site (VAULT-11035)',611:'already on the site (VAULT-10384)',267:'too close to the Praia das Maçãs already on the site (VAULT-20582)',765:'same title and year as another Mägi; kept the other'}
FX={20:('Ilya Repin - Портрет композитора М.П.Мусоргского - Google Art Project.jpg','3205x4000','PD-Art')}   # a bigger Commons file of the same painting
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
TAGFIX={118:('ursula mniszech, countess, ',''),416:('grace knewstub, ',''),520:('ida nettleship, gwen salmond, ',''),521:('meudon, mere poussepin, ',''),311:(', banknote',''),441:('sabbath, ',''),249:('entrada, ',''),
 579:('brittany, ',''),697:('dubrovnik, ',''),22:('tuberculosis, ',''),294:('anna benois, ',''),462:(', italy',''),550:('merthyr tydfil, ',''),645:('coronation, ','')}
SEEFIX={645:('white and silver coronation gown','white and silver gown'),613:('Two crows','Two ravens'),779:('plays a lute','plays a lute-like instrument')}
T={0:('Above Eternal Peace',None),1:('Spring. High Water',None),2:('Autumn Day. Sokolniki',None),5:('Birch Grove',None),13:('Twilight. Haystacks',None),14:('Four Squares',None),17:('Pushkin on the Black Sea Coast',None),
19:('Portrait of Maria Lopukhina',None),20:('Portrait of Modest Mussorgsky',None),26:("After Prince Igor's Battle with the Polovtsy",None),27:('The Flying Carpet',None),31:('Italian Morning',None),32:('Chumak Road in Mariupol',None),
35:('Troika',None),36:('Maslenitsa (Shrovetide)',None),37:('The Bolshevik',None),42:('Evening. Golden Plyos',None),43:('Autumn. Village Road',None),47:('To the Harvest (Marfa and Vanka)',None),
53:('Tsarevna Sophia at the Novodevichy Convent',None),54:('Life Is Everywhere',None),57:('Moonlit Night',None),61:('Suvorov Crossing the Alps',None),65:('The Dnieper in the Morning',None),68:('After the Rain',None),
69:('Portrait of Fyodor Dostoevsky',None),70:('Volga Lagoons',None),77:('Winter Caravan on the Road',None),79:('Seeing Off a Recruit',None),80:('Autumn Bouquet',None),83:('The Girl Student',None),86:('The Contemplator',None),
87:('Nekrasov in the Period of the Last Songs',None),89:('The Snow Maiden',None),91:('Girl Against a Persian Carpet',None),102:('Hunters at Rest',None),107:('Portrait of Professors Kapitsa and Semyonov (Портрет профессоров Капицы и Семёнова)','Портрет профессоров Капицы и Семёнова'),
112:('Lieutenant A. P. F. Rhys Davids',None),116:('Coffee Drinker',None),120:('Catherine II as Legislator in the Temple of the Goddess of Justice',None),121:('Portrait of the Sisters Anna and Varvara Gagarina',None),
122:('Portrait of Prince Alexander Kurakin',None),123:('17 October 1905',None),124:("The Raising of Jairus's Daughter",None),126:('Portrait of Elizaveta Zvantseva',None),127:('What Freedom!',None),134:('Portrait of Pyotr Tchaikovsky',None),
144:('They Attack Unawares',None),145:('They Are Triumphant',None),147:('Portrait of Count Felix Sumarokov-Elston, later Prince Yusupov',None),148:('The Wanderer',None),149:('Autumn in Abramtsevo (Осень в Абрамцеве)','Осень в Абрамцеве'),
150:('Easter Procession in a Village',None),153:('Sunlit Pines',None),164:('The Knight Woman',None),176:('Self-Portrait',None),178:("Malvolio and the Countess, from 'Twelfth Night'",None),194:('Under the Cherry Tree',None),
202:('View of Mount Triglav from Bohinj',None),203:('Willows',None),214:('Wedding in Kyiv Province',None),217:('Catherine II Walking in the Park at Tsarskoye Selo',None),220:("The Artist's Sister-in-Law",None),
239:('The Doors of Tamerlane',None),241:('Visit of the Tsarevna to a Convent',None),243:('The Death of Inês de Castro',None),251:('Title Unknown (Boats)',None),255:('The Little Bright House',None),256:('Coty',None),
257:('Autumn (Outono)','Outono'),267:('Praia das Maçãs',None),268:('Woman of Minho',None),277:('The Slav Epic: Tsar Simeon I of Bulgaria',None),280:('The Slav Epic: The Meeting at Křížky',None),281:('The Slav Epic: The Abolition of Serfdom in Russia',None),
285:('Gypsy Girl from Ghergani',None),288:('The Guard at Chailly',None),291:('Portrait of the Great Ban Năsturel Herescu (Portretul marelui ban Năsturel Herescu)','Portretul marelui ban Năsturel Herescu'),292:('Old Woman with Geese',None),
294:('Supper',None),299:('Children under a Mulberry Tree',None),304:('Worship of the Cross',None),305:("The Artist's Wife, Justine",None),330:('Portrait of the Artist Frederica',None),
342:('Homer Teaches Dante, Shakespeare and Goethe to Sing',None),361:('The Three Sisters of Phaethon Weeping over the Tomb of Their Brother',None),400:('Mixed Flowers on Pink Cloth',None),429:('Mountain near Metzingen',None),
450:('George MacDonald',None),483:('Self-Portrait',None),505:('Portrait of Olena Prakhova',None),508:('Funeral of the Kish Otaman',None),513:('Nasturtiums III',None),514:('The Meeting',None),528:('Deep Twilight, Pyrenees',None),
550:('South Wales Industrial Landscape',None),553:('The Studio of the Sculptor Simões de Almeida',None),556:('The Bread Sellers, a Market in Figueiró',None),574:('The Undines (As Ondinas)','As Ondinas (Heine)'),585:('Youth',None),
597:('Ox Cart (Carro de bois)','Carro de bois'),628:("The Country's Troubles",None),655:('Girls Tending Flowers',None),661:('The Discovery of the Body of King Louis II',None),687:('Portrait of the Painter Utrillo',None),
691:('Winter, Study for a Painting for the National Theatre in Prague',None),693:('Les Grands Boulevards',None),695:('Two Women by the Water (Dvě ženy u vody)','Dvě ženy u vody'),779:('Roman Woman with a Lute',None),789:("Orphan on His Mother's Grave",None),
720:('Stream in the Sunshine',None),478:('Lake under Mangart',None),615:('Self-Portrait with Pipe',None),632:('Girls Getting Dressed (Red Furniture and Yellow Wall)',None),659:('Interior',None),670:('Me and My Wife',None),504:('Self-Portrait',None),664:('Self-Portrait',None),660:('Self-Portrait',None),748:('Self-Portrait',None),418:('Self-Portrait',None),422:('Self-Portrait',None),522:('Self-Portrait',None),152:('Self-Portrait',None),696:('Self-Portrait',None)}
ART={'Q469063':'Jules Pascin','Q829892':'János Vaszary','Q1508974':'Georges Kars','Marie Bashkirtseva':'Marie Bashkirtseff','Nikolai Dmitriyevich Kuznetsov':'Nikolai Kuznetsov','Dmitry Levitzky':'Dmitry Levitsky',
 'Amadeo de Souza Cardoso':'Amadeo de Souza-Cardoso','Abraham A. Manievich':'Abraham Manievich','László Mednyánszky':'Ladislav Mednyánszky','Kanuty Rusiecki':'Kanutas Ruseckas','Julius Fedders':'Jūlijs Feders'}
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
'Art Gallery of New South Wales':'Art Gallery of New South Wales, Sydney','Kunsthalle Kiel':'Kunsthalle Kiel','National Museum Cardiff':'National Museum Cardiff','Lviv National Museum':'Lviv National Museum'}
HX={}
SAME=set('''Stedelijk Museum Amsterdam|Nizhny Novgorod State Art Museum|Pinacoteca Nazionale di Bologna|Hartlepool Museums and Heritage Service|Manchester Art Gallery|Rybinsk Museum-Preserve|Art Institute of Chicago|Museu Militar de Lisboa|National Trust|Vitebsk Regional Museum of Local History|Belgrade City Museum|National Museum in Warsaw|Dnipro Art Museum|São Paulo Museum of Art|József Attila Museum, Makó|Museum of Fine Arts, Houston|National Gallery Prague|Gallery of Fine Arts in Ostrava|Plovdiv Regional Ethnographic Museum|Moravian Gallery in Brno|Kaluga Museum of Fine Arts|Smolensk Art Gallery|Central Naval Museum|Chuvashian State Arts Museum|Finnish National Gallery|V. V. Vereshchagin Mykolaiv Art Museum|Museum of Art in Łódź'''.split('|'))
MX={152:'Tempera on cardboard',106:'Distemper on cardboard'}
PAPER={772,433,771,598}
SMALLW={'a','an','the','of','in','on','at','to','and','from','with','by','for','near','de','du','la','le','à','as'}
def tcase(t):
    w=t.split(' ')
    return ' '.join(x if (i and x.lower() in SMALLW) or not x[:1].islower() else x[:1].upper()+x[1:] for i,x in enumerate(w))
def med(i,w):
    if i in MX: return MX[i]
    m=set(w.get('matLabel') or [])
    sup=next((v for k,v in (('canvas','canvas'),('panel','panel'),('cardboard','cardboard'),('paperboard','cardboard'),('plywood','plywood'),('paper','paper')) if k in m),None)
    for k,v in (('oil paint','Oil'),('pastel','Pastel'),('tempera','Tempera'),('gouache paint','Gouache')):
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
    t0=c['title'].strip(); t,orig=T.get(i,(tcase(t0),None)); t=t.rstrip('.')
    dt=date(k); assert dt,i; dl,y0,dsrc=dt
    if y0>1930: held.append((i,c['artist'],c['title'],'dated after 1930')); continue
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(i,t,artist); have.add(key(t,artist))
    mr='Near East & South Asia' if reg=='Armenia' else 'Europe'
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
      'macroMedium':'Scroll & Paper' if i in PAPER else 'Painting','sourceUrl':page,'museum':mus,'note':'','noteSource':page,'noteRev':4,'iconicScore':score,'searchTags':st,'isSeed':True,'audit':'verified','grow':'countries3',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W0/H0,3),'imageUrl':img,'highResUrl':big}
    if orig: rec['titleOriginal']=orig
    if not md: rec['mediumBlank']=True
    pdt=fxtag or ', '.join(x for x in c['tags'] if x.startswith(('pd','licensed-pd','cc0','cc-zero','museu'))) or ', '.join(c['tags'])
    note=f"Thin-countries round three, 14 Dec 2026. Title, maker"+(', medium' if md else '')+(' and holder' if mus else '')+f" from the work's Wikidata record ({c['q']}) and its Wikimedia Commons file ({fn.replace('_',' ')}), which carries a public-domain tag ({pdt})."
    if i in FX: note+=f" Wikidata's own picture ({c['img'].replace('_',' ')}) is small, so a larger Commons file of the same painting is used."
    note+=" Date from the Commons file page." if dsrc=='commons' else " Date from the Wikidata record."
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
    open('/home/claude/vis/desc/countries3.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(man,open('manifest.json','w'),ensure_ascii=False); print('APPLIED')
