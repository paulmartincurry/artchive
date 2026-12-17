# The last two nations (round fifteen, 17 Dec 2026): Djibouti and Comoros, the only nations the site had no artwork from.
# Pools: Rijksmuseum photographs and voyage prints (rk) and Wikimedia Commons photographs of sites, museum objects and paintings (c).
# I holds the picks. Each note's evidence is a list of exact strings: R(...) from the holder's record or the Commons file page,
# W(article, string) from a fetched Wikipedia article saved in WORK/wk. The build writes w/src/<VAULT-id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint (the medium group) for tools/medgroup.py.
import json,re,sys,os,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
WORK='/home/claude/cr15'; IMG=WORK+'/im'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sq=lambda t: re.sub(r'\s+',' ',t).strip()
PA,PH,CO,SC,TX,DW,PR='Painting','Photograph & Film','Craft & Object','Sculpture & Metalwork','Diagram, Cyanotype & Textile','Drawing & Watercolour','Print & Woodcut'
MG={PA:'Painting',PH:'Photograph',CO:'Craft & Object',SC:'Sculpture',TX:'Textile',DW:'Drawing & Watercolour',PR:'Print'}
EU,AM,IN,NE,EA='Europe','Americas','Africa, Oceania & Indigenous Americas','Near East & South Asia','East & Inner Asia'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','BD':'Blades & Duels'}
WIKI={}
def wurl(n): return WIKI.get(n) or 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(n.replace(' ','_'))
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{WORK}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
def W(n,t): return ('W',n,t)
def R(t): return ('R',t)
picks=json.load(open(WORK+'/picks.json')); ii=json.load(open(WORK+'/ii.json'))
rkrec={}; rkcrop={}; rkinfo={}; RKX={}
CC=json.load(open(WORK+'/ccrop.json'))
def im_w(ref):
    i=Image.open('/home/claude/artchive/images/crops/'+CC[str(ref)]['file']); return f'{i.width:,} × {i.height:,}'
sys.path.insert(0,'/home/user/artchive/tools/round/countries11/work'); import lic
def by(who,lic_,thing='work'): return f'The {thing} is in the public domain; the photograph is by {who}, {lic_} (Wikimedia Commons). Free to use with credit.'
BS=' Changed versions of the photograph must carry the same licence.'
SITE='Building & Site'
# kind, ref, title, titleOriginal, artist, dateLabel, year, region, medium, dims, museum, macroMedium, macroRegion, subject, mood, score, see, tags, note, evidence, noteSource article (or None = holder), rights (or None), extra audit, medium group (or None = from macroMedium)
CX={0:'(no caption on the print)',1:'No. 1. Chefs de Caravanes (Danakil de Tadjourah).',2:'No. 36. Danakil en Conseil (Obock).',3:'No. 46. Rue à Tadjourah.',4:'No. 37. Groupe et Campement de Danakil (Obock).',5:"No. 5. Donkali d'Obock."}
MA='Maurice Maindron'; NIM="Bibliothèque Carré d'Art, Nîmes (through Gallica)"
MX=" The album is catalogued under Maurice Maindron as photographer and dated 1893; an engraving of the sultan group from the same album was printed in the Journal des Voyages in April 1889 (Commons file 'Tadjoura sultan Mohammed Leitah 1885-1889.jpg'), so some prints may be older than 1893 and by another hand. The label follows the holder. The picture is cut from the mounted print and kept on the site (the uncropped Commons rendering is in rawImageUrl)."
PDF='Public domain (marked PD-France and PD-US-expired on Wikimedia Commons; scan from Gallica). Free to use.'
I=[
('c',0,'A Chief and His Companions, Tadjoura or Obock','',MA,'By 1893',1893,'Djibouti','Photographic print on card','',NIM,PH,IN,'MG','Resolve',150,
 'A sepia photograph of six men in front of a wall of poles and matting: at the left a man in a turban and a dark coat with large round ornaments sits on a patterned bench with a curved sword across his knee; beside him sit two men in white wraps, one with a staff, and three stand behind, one holding a round shield and a spear. A metal box sits on the gravel. Feel: formal, guarded, sunlit.',
 'djibouti, tadjoura, obock, afar, danakil, chief, sultan, turban, sword, shield, spear, group portrait, 19th century photograph, horn of africa, red sea',
 "Six men pose in front of a wall of poles and matting. One sits apart in a turban and a dark coat hung with round ornaments, a curved sword across his knee. Others hold a staff, a spear and a round shield. The print has no caption, so the men are not named here. It comes from an album of photographs of Tadjoura and Obock catalogued under Maurice Maindron and dated 1893.",
 [R('Ensemble de photographies de Tadjoura et Obock (Djibouti)'),R('Maindron, Maurice (1857-1911). Photographe'),R('|date = 1893')],None,PDF,MX,None),
('c',1,'Caravan Chiefs, Danakil of Tadjoura','Chefs de Caravanes (Danakil de Tadjourah)',MA,'By 1893',1893,'Djibouti (Tadjoura)','Photographic print on card','',NIM,PH,IN,'MG','Resolve',152,
 'A sepia photograph of two men seated close together in the opening of a shelter built of rough branches. Both wear white wraps with striped borders; the man on the right holds a long staff and looks straight at the camera, the younger man on the left rests a hand on his knee. Feel: steady, close, watchful.',
 'djibouti, tadjoura, afar, danakil, caravan, chiefs, two men, staff, hut, portrait, 19th century photograph, horn of africa',
 "Two men in white wraps with striped borders sit in the mouth of a shelter made of branches. One holds a long staff and looks straight into the camera. The caption printed on the photograph calls them caravan chiefs, Danakil of Tadjoura. Danakil is another name for the Afar. In the 19th century caravans brought ivory to Tadjoura for sale.",
 [R('Caption read from the print: No. 1. Chefs de Caravanes (Danakil de Tadjourah).'),W('Afar people',"also known as the '''Danakil'''"),W('Tadjoura','The other important commodity sold in Tadjoura in the 19th century was [[ivory]], brought by [[Caravan (travellers)|caravan]]s')],None,PDF,MX,None),
('c',2,'Danakil in Council, Obock','Danakil en Conseil (Obock)',MA,'By 1893',1893,'Djibouti (Obock)','Photographic print on card','',NIM,PH,IN,'RW','Resolve',154,
 'A sepia photograph of three bare-chested men with thick curled hair crouching and sitting close together before a rough plaster wall. The man at the left sits on a chair in a striped waist cloth; the middle man holds a large round shield with a central boss and a spear; the third squats in a dark hide cape. Feel: tense, intimate, sharp.',
 'djibouti, obock, afar, danakil, council, warriors, shield, spear, three men, 19th century photograph, horn of africa',
 "Three men talk in front of a plaster wall. One sits on a chair in a striped waist cloth. One crouches behind a large round shield with a spear, and the third squats in a hide cape. The printed caption reads Danakil in council, Obock. Obock was the site of the first French colony in the region, set up by treaty with Afar rulers in 1862.",
 [R('Caption read from the print: No. 36. Danakil en Conseil (Obock).'),W('Obock','the site of the first [[France|French]] colony in the region, established by treaty with the local [[Afar people|Afar]] rulers on March 11, 1862')],None,PDF,MX,None),
('c',3,'A Street in Tadjoura','Rue à Tadjourah',MA,'By 1893',1893,'Djibouti (Tadjoura)','Photographic print on card','',NIM,PH,IN,'MG','Melancholy',150,
 'A sepia photograph of an open gravel space between huts built of branches, matting and thatch. A row of children squats in the middle distance with a few adults standing behind; at the left edge a man stands in shadow beside a hut whose roof poles jut out. Feel: dusty, quiet, midday.',
 'djibouti, tadjoura, street, village, huts, thatch, children, afar, 19th century photograph, horn of africa, gulf of tadjoura',
 "Huts of branches, matting and thatch stand around an open stretch of gravel. A row of children squats in the middle of it, with a few adults standing behind. The printed caption reads a street in Tadjoura. Tadjoura is one of the oldest towns in Djibouti. It rose in the early 19th century as a trading port.",
 [R('Caption read from the print: No. 46. Rue à Tadjourah.'),W('Tadjoura','is one of the oldest towns in [[Djibouti]]'),W('Tadjoura','The town rose to prominence in the early 19th century as an alternative trading port')],None,PDF,MX,None),
('c',4,'Group and Camp of Danakil, Obock','Groupe et Campement de Danakil (Obock)',MA,'By 1893',1893,'Djibouti (Obock)','Photographic print on card','',NIM,PH,IN,'RW','Resolve',152,
 'A sepia photograph of about twenty people gathered on stony ground under a wide pale sky: men stand with upright spears and round shields, others sit among low domed huts, and a camel stands at the right with a child beside it. Thorn bushes edge the scene. Feel: open, wary, still.',
 'djibouti, obock, afar, danakil, camp, camel, spears, shields, warriors, nomads, 19th century photograph, horn of africa',
 "Men with spears and round shields stand on stony ground among low domed huts. Others sit in front of them, and a camel stands at the right. The printed caption calls it a group and camp of Danakil at Obock. The Afar, also called the Danakil, live in the Horn of Africa.",
 [R('Caption read from the print: No. 37. Groupe et Campement de Danakil (Obock).'),W('Afar people',"also known as the '''Danakil'''"),W('Afar people','inhabiting the [[Horn of Africa]]')],None,PDF,MX,None),
('c',5,'A Danakil Man of Obock','Donkali d\'Obock',MA,'By 1893',1893,'Djibouti (Obock)','Photographic print on card','',NIM,PH,IN,'MG','Melancholy',154,
 'A sepia photograph of an old bare-chested man seated in profile before a plank wall, both hands wrapped around a tall staff. He has a white beard, thinning curled hair and a lined forehead, and wears a striped cloth at the waist. Feel: weathered, quiet, close.',
 'djibouti, obock, afar, danakil, old man, staff, portrait, white beard, 19th century photograph, horn of africa',
 "An old man with a white beard sits in profile, both hands around a tall staff. He is bare to the waist and wears a striped cloth. A wall of planks stands behind him. The printed caption calls him a Danakil of Obock and gives no name. Obock became a French colony in 1884.",
 [R("Caption read from the print: No. 5. Donkali d'Obock."),W('Obock','Obock became a true colony in 1884')],None,PDF,MX,None),
('c',6,'Sultan Said Ali of Grande Comore with Dignitaries','','','Before 1916',1905,'Comoros (Grande Comore)','Photograph','','Centre National de Documentation et de Recherche Scientifique, Moroni',PH,IN,'MG','Resolve',156,
 'A black-and-white photograph of ten men posed before a rough stone house with a carved doorway. Six sit in a row in turbans and long robes, two of them in dark embroidered coats with curved daggers at the waist and swords in hand; four stand behind, one in a white jacket with crossed straps. Feel: stately, composed, bright.',
 'comoros, grande comore, ngazidja, moroni, sultan, said ali, bambao, turbans, swords, daggers, group portrait, dignitaries, early photograph, indian ocean',
 "Ten men pose in front of a stone house with a carved door. Six sit in turbans and long robes, two holding swords. The file names the group as Sultan Said Ali bin Said Omar with important people of Grande Comore. He was the first and last paramount sultan of the whole island. The photograph predates his death in 1916 and comes from the national documentation centre in Moroni.",
 [R('of [[w:Sultanate of Bambao|Bambao]], is photographed here seated with other important people'),R('source=Centre National de Documentation et de Recherche Scientifique'),R('date={{other date|<|1916}}'),W('Sayyid Ali bin Omar of Grande Comore',"He was the first and last ''sultan tibe'' or paramount king of the whole island"),W('Sayyid Ali bin Omar of Grande Comore','died 10 February 1916')],None,'Public domain (marked PD-old-70-expired on Wikimedia Commons: maker unknown, taken before 1916). Free to use.'," The file does not say which of the seated men is the sultan, so the note does not either. The source is given as the Comoros national documentation centre (CNDRS), which runs the national museum; its own record was not reachable.",None),
('c',7,'Mutsamudu, Port of Anjouan','Mutzamodou. Port d\'Anjouan','Eugène Gallois','1902–08',1905,'Comoros (Anjouan)','Photograph on glass','8.5 × 10 cm','Bibliothèque nationale de France, Société de Géographie, Paris',PH,IN,'SS','Sublime',154,
 'A black-and-white photograph of sailing boats with tall slanted masts moored in a harbour, a man standing on the nearest deck. Behind them a long white warehouse and a few white houses sit on the shore under a steep, dark, ridged mountain. Feel: bright, still, towering.',
 'comoros, anjouan, mutsamudu, port, harbour, dhows, sailing boats, mountain, indian ocean, lantern slide, early photograph',
 "Sailing boats with tall slanted masts lie moored in a harbour. A man stands on the nearest deck, and a long white warehouse sits on the shore under a steep mountain. The slide's title reads Mutsamudu, port of Anjouan, from a photograph by Eugène Gallois. The file dates it between 1902 and 1908. Mutsamudu is the second-largest city in the Comoros.",
 [R("Mutzamodou. Port d'Anjouan. [Moutsamoudou] / Cl[iché] Eug[ène] Gallois"),R('Gallois, Eugène (1856-1916)'),R('date = {{Other date|between|1902|1908}}'),W('Mutsamudu','is the second-largest city in the [[Comoros]]')],None,'Public domain (the photographer died in 1916; marked PD-France and PD-US-expired on Wikimedia Commons; scan from Gallica). Free to use.','',None),
]

def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True);bad=0
for it in I:
    assert len(it)==24,(it[1],len(it))
    kind,ref,t,torig,artist,dl,y,region,medium,dims,museum,mm,mr,sj,emo,score,see,tags,note,evs,nsrc,rights,extra,mg=it
    artist=artist or 'Maker unknown'; vid=f'VAULT-{nid}'; nid+=1; w={}
    crop=None
    if kind=='rk':
        r=rkrec[ref]; c=rkcrop.get(ref); inf=rkinfo[ref]; base=inf['base']; reg='pct:'+','.join(str(x) for x in c) if c else 'full'
        cw,ch=(round(inf['W']*c[2]/100),round(inf['H']*c[3]/100)) if c else (inf['W'],inf['H'])
        acc=r['accession']; url=f'https://www.rijksmuseum.nl/en/collection/{acc}' if '-' in acc else f'https://id.rijksmuseum.nl/{ref}'
        img=f"{base}/{reg}/{'960,' if cw>960 else 'max'}/0/default.jpg"; hi=f'{base}/{reg}/max/0/default.jpg'
        if c:
            crop=[round(c[0]/100,4),round(c[1]/100,4),round((c[0]+c[2])/100,4),round((c[1]+c[3])/100,4)]
            w['rawImageUrl']=f'{base}/full/960,/0/default.jpg'; w['rawHighResUrl']=f'{base}/full/max/0/default.jpg'
        museum='Rijksmuseum, Amsterdam'; rights=rights or 'Public domain (Rijksmuseum). Free to use.'; imf=f'{IMG}/rk_{ref}.jpg'
        rec='\n'.join(f'{k}: {v}.' for k,v in [('Title',r['title']),('Maker',r['maker']),('Date',r['date']),('Medium',r['medium']),('Accession number',acc),('Credit line',r['credit']),('Rights',r['rights'])] if v)+'\n'+r['description']+(('\nInscription read from the print: '+RKX[ref]) if ref in RKX else '')
        how=f"the Rijksmuseum's record ({acc}, marked public domain by the museum). "+(f"The picture is cut from the museum's scan through its image server, so the mount or margin is left out; the uncropped scan is kept in rawImageUrl. The crop is {cw} × {ch} px." if c else f"The museum's scan is {cw} × {ch} px.")
        hsrc=url
    else:
        ft=picks[ref][1]; inf=ii[str(ref)]; name=ft[5:]; orig=inf['url'].split('?')[0]
        th=inf['thumb'].split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org')
        assert (inf['w']<=960 or '/960px-' in th) and orig.startswith('https://upload.wikimedia.org/wikipedia/commons/'),ft
        img=th if inf['w']>960 else orig; hi=orig; url='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(ft.replace(' ','_'),safe=':/(),\'!*')
        assert min(inf['w'],inf['h'])>=600,ft
        raw=lic.raw(ft) or ''; li=lic.info(ft) if hasattr(lic,'info') else ''
        rec=f'Commons file: {name}\n'+raw+(('\nCaption read from the print: '+CX[ref]) if ref in CX else '')
        if str(ref) in CC:
            cc=CC[str(ref)]; w['rawImageUrl']=th; w['rawHighResUrl']=orig; crop=cc['crop']; img=hi='https://www.paulmartincurry.com/artchive/images/crops/'+cc['file']
        rights=rights or 'Public domain. Free to use.'; imf=f'{IMG}/c_{ref:02d}.jpg'
        how=f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px), whose page and licence tags were read ({sq(str(li))[:160]}). The picture is Commons' 960 px rendering and the full-size link is the original file." if inf['w']>960 else f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px, used whole), whose page and licence tags were read ({sq(str(li))[:160]})."
        if str(ref) in CC: how=how.replace("The picture is Commons' 960 px rendering and the full-size link is the original file.",f"The picture is a {im_w(ref)} px crop of the print, made from Commons' 2,400 px rendering and saved at 1,600 px.")
        hsrc=url
    assert url not in s and img not in s,('already on site',ref)
    assert nk(t,artist) not in KEYS,(ref,t); KEYS.add(nk(t,artist))
    im=Image.open(imf)
    # evidence
    rsq=sq(rec); src=[f'Record ({hsrc}):\n{rec}']; ev=[]
    for e in evs:
        if e[0]=='R':
            if sq(e[1]) not in rsq: print('EV-R MISSING',ref,e[1][:70]); bad+=1
            ev.append(sq(e[1]))
        else:
            txt=wk(e[1]); k=txt.find(sq(e[2]))
            if k<0: print('EV-W MISSING',ref,e[1],e[2][:70]); bad+=1; continue
            src.append(f'From {wurl(e[1])} (fetched 17 Dec 2026):\n'+txt[max(0,k-300):k+len(sq(e[2]))+300]); ev.append(sq(e[2]))
    if len(note.split())>72: print('LONG',ref,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',ref,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',ref,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note+see,re.I): print('WORD',ref)
    w0={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else 'Full-Bleed Color','craftSpec':'','region':region,
       'medium':medium,'subjectShort':SUBJ.get(sj,sj),'emotionShort':emo,'macroRegion':mr,'macroMedium':mm,'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':museum,
       'iconicScore':score,'searchTags':(f"{tags}, {t.lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries15','mgHint':MG[mm] if not mg else mg,'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    w0.update(w); w=w0
    if crop: w['crop']=crop
    if dims: w['dimensions']=dims
    if torig and torig!=t: w['titleOriginal']=torig
    w['auditNote']=("The last two nations (round fifteen), 17 Dec 2026: chosen by eye for Djibouti and Comoros, the only nations the site held no artwork from. Label details from "+how
        +(f" The holder's title is {torig}; the English is Claude's, or the place was added to tell it from others on the site." if torig and torig!=t else '')
        +(f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(abs(y)) not in dl else '')
        +" Image looked at larger than a thumbnail."+extra)
    out.append(w); desc.append({'id':vid,'d':see})
    open(f'w/src/{vid}.txt','w',encoding='utf8').write('\n\n'.join(src))
    notes[vid]={'note':note.strip(),'ev':ev,'src':wurl(nsrc) if nsrc else hsrc}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open('dry.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'],out[-1]['id'],'bad',bad)
if APPLY:
    assert not bad
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open('/home/claude/vis/desc/countries15.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
