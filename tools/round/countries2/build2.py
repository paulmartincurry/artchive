# Thin-countries round two (13 Dec 2026): Canada, Australia, Brazil, Scotland from Wikidata and Commons.
# Inputs beside this file: cand2.json, wd.json, sizes.json, raw/, ann.txt, th/ (500 px Commons thumbnails)
import json,re,sys,os,hashlib,urllib.parse,shutil
from chk import C,W,S,date
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
A={int(l.split('|')[0]):l.rstrip('\n').split('|') for l in open('ann.txt',encoding='utf8') if l.strip()}
DROP={181,386}  # no date on record
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
T={5:('The Flying Canoe (La Chasse-galerie)','La Chasse-galerie'),9:('The Thaw (La Fonte des neiges)','La Fonte des neiges'),52:('The Old Holton House, Montreal (La Vieille Maison Holton à Montréal)','La Vieille Maison Holton à Montréal'),
57:('Madame Joseph Laurin',None),72:('The Ice Bridge at Quebec (Le Pont de glace à Québec)','Le Pont de glace à Québec'),84:('The Reader (La Liseuse)','La Liseuse'),88:("Noémie, Eugénie, Antoinette and Séphora Hamel, the Artist's Nieces",None),
144:('Women Operators',None),171:('The Herd of Aberdeen Angus Owned by Hon. J. H. Pope',None),175:('7 a.m., April 22nd, 1915',None),281:('The Lady in Blue (Mr and Mrs J. S. MacDonald)',None),
227:("Arrival of Burke, Wills and King at the Deserted Camp at Cooper's Creek, Sunday Evening, 21st April 1861",None),316:('The Flood in the Darling, 1890',None),326:('A Billabong of the Goulburn, Victoria',None),
330:('Adelaide, a Tribe of Natives on the Banks of the River Torrens',None),355:('Ramon Guthrie',None),344:('Old Bee Farm',None),
380:('Session of the Cortes of Lisbon (Sessão das Cortes de Lisboa)','Sessão das Cortes de Lisboa'),381:('Prince Regent Dom Pedro and Jorge de Avilez Aboard the Frigate União (Príncipe Regente Dom Pedro e Jorge de Avilez a Bordo da Fragata União)','Príncipe Regente Dom Pedro e Jorge de Avilez a Bordo da Fragata União'),
383:('Portrait of Father José de Anchieta (Retrato do Padre José de Anchieta)','Retrato do Padre José de Anchieta'),390:('Night Accompanied by the Geniuses of Study and Love',None),394:('Joan of Arc',None),395:('The Vow of Heloise (O Voto de Heloísa)','O Voto de Heloísa'),
401:('Self-Portrait (Autorretrato)','Autorretrato'),407:('Partial View of the City of Nossa Senhora do Desterro (Vista parcial da cidade de Nossa Senhora do Desterro)','Vista parcial da cidade de Nossa Senhora do Desterro'),
431:('Papaya Tree (Mamoeiro)','Mamoeiro'),432:('Portrait of Gonzaga Duque (Retrato de Gonzaga Duque)','Retrato de Gonzaga Duque'),443:('Meditating (Meditando)','Meditando'),452:('A Corner of My Studio (Um canto no meu ateliê)','Um canto no meu ateliê'),
469:('Building a Dam, Fazenda Cachoeira, Campinas (Construção de Açude, Fazenda Cachoeira, Campinas)','Construção de Açude - Fazenda Cachoeira - Campinas'),484:('Sulking (Amuada)','Amuada'),485:("The Artist's Studio in Paris (Ateliê do Artista em Paris)",'Ateliê do Artista em Paris'),
488:('Desdemona (Desdêmona)','Desdêmona'),489:("A Woman's Back (Dorso de mulher)",'Dorso de mulher'),503:('Pine Tree (Pinheiro)','Pinheiro'),482:('Bust of Mrs Amoedo',None),450:('John VI of Portugal and Carlota Joaquina of Spain',None),
461:('The Proclamation of the Independence of Brazil',None),388:('Pedro II of Brazil',None),519:('Portrait of Castagneto',None),
538:('George III',None),544:("Anne Emily Sophia Grant ('Daisy' Grant), Mrs William Markham",None),561:('Pegwell Bay, Kent: a Recollection of October 5th 1858',None),577:('Prince Charles Edward Stuart',None),595:('William Fraser of Reelig',None),
612:('Mrs Eleanor Bethune',None),643:("Puck and Fairies, from A Midsummer Night's Dream",None),641:("A Life Study of John Mongo ('The Punka-walla')",None),670:('Sri Ganga Singh Bahadur, the Maharaja of Bikaner',None),684:('John George Bartholomew',None),
685:('Joseph Crawhall',None),708:('Self-Portrait',None),720:('Charles Lenox Cumming-Bruce in Turkish Dress',None),744:('Sir John Sinclair',None),746:('Self-Portrait',None),783:('Lady Margaret Sackville',None),
786:('Black Grouse in Flight in a Winter Woodland',None),787:('Red Deer in a Highland Landscape',None),788:('Cock and Hen Pheasant in the Undergrowth',None),762:("Portrait of a Lady ('Phyllis in Town')",None),128:('Self-Portrait',None),228:('Self-Portrait',None),234:('Self-Portrait',None),477:('Self-Portrait',None),
695:('Still Life: Apples and Jar',None),598:('David Roberts in Arab Dress',None),585:('Robert Burns',None)}
ART={'George Washington Lambert':'George W. Lambert','Maurice Galbraith Cullen':'Maurice Cullen','Henry Raeburn':'Sir Henry Raeburn','David Wilkie':'Sir David Wilkie','Eugene von Guerard':'Eugene von Guérard','Samuel Peploe':'Samuel John Peploe',
 'Francis Cadell':'F. C. B. Cadell','Elizabeth MacNicol':'Bessie MacNicol','David Young Cameron':'D. Y. Cameron','Edward Arthur Walton':'E. A. Walton','Robert Burns':'Robert Burns (painter)','1835-1907, Henry James Johnstone':'H. J. Johnstone',
 'William Piguenit':'W. C. Piguenit','Lindsay Bernard Hall':'Bernard Hall','Harold Septimus Power':'H. Septimus Power','Pedro Alexandrino Borges':'Pedro Alexandrino','Maria Pardos Ferreira Lage':'Maria Pardos','Lucius Richard O\'Brien':"Lucius O'Brien",
 'Frederic Marlett Bell-Smith':'F. M. Bell-Smith','John William Beatty':'J. W. Beatty','Joseph Ernest Sampson':'J. E. Sampson','William Quiller Orchardson':'Sir William Quiller Orchardson','Francis Grant':'Sir Francis Grant','James Guthrie':'Sir James Guthrie','Joseph Noel Paton':'Joseph Noel Paton'}
HM={'Art Gallery of Ontario':'Art Gallery of Ontario, Toronto','Musée national des beaux-arts du Québec':'Musée national des beaux-arts du Québec, Quebec City','National Gallery of Canada':'National Gallery of Canada, Ottawa','Montreal Museum of Fine Arts':'Montreal Museum of Fine Arts',
'McMichael Canadian Art Collection':'McMichael Canadian Art Collection, Kleinburg','Walker Art Gallery':'Walker Art Gallery, Liverpool','National Gallery':'Tate, London','Tate':'Tate, London','Royal Collection':'Royal Collection','Glenbow Museum':'Glenbow Museum, Calgary','Vancouver Art Gallery':'Vancouver Art Gallery',
'Canadian War Museum':'Canadian War Museum, Ottawa','Musée de la civilisation':'Musée de la civilisation, Quebec City','McCord Stewart Museum':'McCord Stewart Museum, Montreal','National Gallery of Australia':'National Gallery of Australia, Canberra','Art Gallery of New South Wales':'Art Gallery of New South Wales, Sydney',
'Geelong Art Gallery':'Geelong Gallery','National Gallery of Victoria':'National Gallery of Victoria, Melbourne','Art Gallery of South Australia':'Art Gallery of South Australia, Adelaide','Mosman Art Gallery':'Mosman Art Gallery, Sydney','Hood Museum of Art':'Hood Museum of Art, Dartmouth College','Australian War Memorial':'Australian War Memorial, Canberra',
'Museu Paulista collection':'Museu Paulista, São Paulo','Paulista Museum Fund Collection':'Museu Paulista, São Paulo','São Paulo Museum of Art':'Museu de Arte de São Paulo (MASP)','Museu Nacional de Belas Artes':'Museu Nacional de Belas Artes, Rio de Janeiro','Museu Victor Meirelles':'Museu Victor Meirelles, Florianópolis',
'Pinacoteca de São Paulo':'Pinacoteca de São Paulo','National Historical Museum':'Museu Histórico Nacional, Rio de Janeiro','Imperial Museum of Brazil':'Museu Imperial, Petrópolis','Mariano Procópio Museum':'Museu Mariano Procópio, Juiz de Fora','Pinacoteca Barão de Santo Ângelo':'Pinacoteca Barão de Santo Ângelo, Porto Alegre',
'Scottish National Gallery':'National Galleries of Scotland, Edinburgh','National Galleries Scotland':'National Galleries of Scotland, Edinburgh','National Portrait Gallery':'National Portrait Gallery, London','Royal Academy of Arts':'Royal Academy of Arts, London','Apsley House':'Apsley House, London',
'Bavarian State Painting Collections':'Neue Pinakothek, Munich','Birmingham Museums Trust':'Birmingham Museum and Art Gallery','Manchester Art Gallery':'Manchester Art Gallery','Dundee Art Galleries and Museums':'The McManus, Dundee','Yale Center for British Art':'Yale Center for British Art, New Haven',
'Victoria and Albert Museum':'Victoria and Albert Museum, London','Metropolitan Museum of Art':'The Metropolitan Museum of Art, New York','Royal Scottish Academy':'Royal Scottish Academy, Edinburgh','City Art Centre':'City Art Centre, Edinburgh','Hermitage Museum':'Hermitage Museum, Saint Petersburg',
'Guildhall Art Gallery':'Guildhall Art Gallery, London','Glasgow Museums Resource Centre':'Glasgow Museums','Hunterian Museum and Art Gallery':'The Hunterian, Glasgow','Kelvingrove Art Gallery and Museum':'Kelvingrove Art Gallery and Museum, Glasgow','Laing Art Gallery':'Laing Art Gallery, Newcastle upon Tyne','Barnes Foundation':'Barnes Foundation, Philadelphia'}
HX={192:'',2:'Art Gallery of Guelph',53:'Tate, London'}
DX={561:('c. 1858',1858,'the Commons file page')}
MX={175:'Watercolour on paper',485:'Watercolour on cardboard',789:'Watercolour and bodycolour',1:'Oil on cardboard',757:'',557:'Tempera on canvas',567:'Tempera on canvas'}
PAPER={175,485,789,790,786,787,788,757}
SMALLW={'a','an','the','of','in','on','at','to','and','from','with','by','for','near','de','du','la','le','à','as'}
def tcase(t):
    w=t.split(' ')
    return ' '.join(x if (i and x.lower() in SMALLW) or not x[:1].islower() else x[:1].upper()+x[1:] for i,x in enumerate(w))
def med(i,w):
    if i in MX: return MX[i]
    m=set(w.get('matLabel') or [])
    if 'oil paint' in m:
        for k,v in (('canvas','canvas'),('panel','panel'),('cardboard','cardboard'),('plywood','plywood')):
            if k in m: return 'Oil on '+v
    return ''
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
M2={'Canada':'Americas','Brazil':'Americas','Australia':'Africa, Oceania & Indigenous Americas','Scotland':'Europe'}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]; man=[]; held=[]
for i in sorted(A):
    k='d%03d'%i; c=C[k]; w=W[c['q']]; an=A[i]; sz=S[c['img'].replace('_',' ')]
    W0,H0=[int(x) for x in sz.split('x')]
    if i in DROP: held.append((i,c['artist'],c['title'],'no date on record')); continue
    if max(W0,H0)<700: held.append((i,c['artist'],c['title'],f'file too small ({sz})')); continue
    subj,mood,score,see,tags=SUBJ[an[1]],an[2],int(an[3]),an[4].strip(),an[5].strip()
    a0='; '.join(w.get('crLabel') or [c['artist']]); artist=ART.get(a0,a0); assert not re.match(r'Q\d+$',artist),(i,artist)
    t0=c['title'].strip(); t,orig=T.get(i,(tcase(t0),None)); t=t.rstrip('.')
    dt=DX.get(i) or date(k); assert dt,i; dl,y0,dsrc=dt
    if y0>1930: held.append((i,c['artist'],c['title'],'dated after 1930')); continue
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(i,t,artist); have.add(key(t,artist))
    reg=c['c']; mr=M2[reg]
    hs=[x for x in (w.get('collLabel') or []) if not x.startswith('http') and not re.match(r'Q\d+$',x)]
    mus=HX[i] if i in HX else (HM[hs[0]] if hs and hs[0] in HM else '')
    if hs and hs[0] not in HM and i not in HX: print('NOHOLDERMAP',i,hs)
    md=med(i,w)
    fn=c['img']; enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    big=f'https://upload.wikimedia.org/wikipedia/commons/{hx[0]}/{hx[:2]}/{enc}'
    img=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/{pre}960px-{enc}{suf}' if (W0>960 or pre) else big
    n+=1; vid=f'VAULT-{n}'; page='https://commons.wikimedia.org/wiki/File:'+enc
    st=(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' '+mus.lower()+' '+reg.lower())[:400]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':md,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,
      'macroMedium':'Scroll & Paper' if i in PAPER else 'Painting','sourceUrl':page,'museum':mus,'note':'','noteSource':page,'noteRev':4,'iconicScore':score,'searchTags':st,'isSeed':True,'audit':'verified','grow':'countries2',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W0/H0,3),'imageUrl':img,'highResUrl':big}
    if orig: rec['titleOriginal']=orig
    if not md: rec['mediumBlank']=True
    pdt=', '.join(x for x in c['tags'] if x.startswith(('pd','licensed-pd','cc0','cc-zero','museu'))) or ', '.join(c['tags'])
    note=f"Thin-countries round two, 13 Dec 2026. Title, maker"+(', medium' if md else '')+(' and holder' if mus else '')+f" from the work's Wikidata record ({c['q']}) and its Wikimedia Commons file ({fn.replace('_',' ')}), which carries a public-domain tag ({pdt})."
    note+=f" Date from {dsrc}." if i in DX else (" Date from the Commons file page." if dsrc=='commons' else " Date from the Wikidata record.")
    if t!=t0: note+=f" Wikidata's title: {t0}."+(" The English is Claude's translation." if orig else '')
    if artist!=a0: note+=f" Maker as Wikidata gives it: {a0}."
    if not mus: note+=" No public holder is shown: the record gives a private or unknown collection."
    dy=max(int(x[:4]) for x in w['death']) if w.get('death') else None
    if dy and dy>1925: note+=f" The maker died in {dy}."
    note+=" Size is left off because Wikidata gives it without a dependable unit."
    note+=f" The picture is Commons' 960 px rendering and the full-size link is the original file ({W0:,} × {H0:,} px)." if img!=big else f" The picture is the original Commons file ({W0:,} × {H0:,} px)."
    rec['auditNote']=note+" Image looked at on a contact sheet of Commons thumbnails."
    d.append(rec); added.append((vid,i,t[:50],artist[:24],dl,md[:18],reg[:9],mus[:30])); desc.append({'id':vid,'d':see}); man.append({'id':vid,'idx':i,'key':k,'q':c['q'],'file':fn,'artist':artist,'title':t,'country':reg})
    if APPLY: shutil.copy(f'th/{k}.jpg',f'/home/claude/vis/img/{vid}.jpg')
print(len(added),'held',len(held)); [print(' ',*x,sep=' | ') for x in added]
json.dump(held,open('held.json','w'),ensure_ascii=False,indent=0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/countries2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(man,open('manifest.json','w'),ensure_ascii=False); print('APPLIED')
