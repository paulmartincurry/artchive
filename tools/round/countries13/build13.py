# One work for every nation, round thirteen (15 Dec 2026): the third batch, for seven of the nine nations still without an artwork.
# Pool: Wikimedia Commons photographs of sites and museum objects, and one voyage print, found by category (work/ch.py, work/c3.py).
# I holds the picks. Each note's evidence is a list of exact strings: R(...) from the Commons file page,
# W(article, string) from a fetched Wikipedia article saved in WORK/wk. The build writes w/src/<VAULT-id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint (the medium group) for tools/medgroup.py.
import json,re,sys,os,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
WORK='/home/claude/cr13'; IMG=WORK+'/im'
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
sys.path.insert(0,'/home/user/artchive/tools/round/countries11/work'); import lic
picks=json.load(open(WORK+'/picks3.json')); ii=json.load(open(WORK+'/ii3.json')); RKX={}
def by(who,lic_,thing='work'): return f'The {thing} is in the public domain; the photograph is by {who}, {lic_} (Wikimedia Commons). Free to use with credit.'
BS=' Changed versions of the photograph must carry the same licence.'
SITE='Building & Site'
# kind, ref, title, titleOriginal, artist, dateLabel, year, region, medium, dims, museum, macroMedium, macroRegion, subject, mood, score, see, tags, note, evidence, noteSource article (or None = holder), rights (or None), extra audit, medium group (or None = from macroMedium)
I=[
('c',5,'Sphinx of Adi Gramaten','La sfinge di Adi Gramaten','','Ancient',-500,'Eritrea (Adi Gramaten)','Stone','','National Museum of Eritrea, Asmara',SC,IN,'DB','Sublime',154,
 'A weathered reddish stone sphinx with a human head and long ribbed hair lies on a block base, seen from the side in a museum room. Two lines of angular carved letters run across the front of the base. Glass cases with pots stand behind it. Feel: ancient, heavy, watchful.',
 'eritrea, sphinx, adi gramaten, asmara, national museum of eritrea, stone, inscription, carved letters, antiquity, sculpture, horn of africa',
 "A stone sphinx with a human head and long ribbed hair lies on a block base. Two lines of carved letters run across the front of the base. The photographer's caption names it as the sphinx of Adi Gramaten, in the national museum in Asmara. The National Museum of Eritrea was established in 1992 and exhibits collections from local sites.",
 [R('Asmara, museo nazionale, la sfinge di adi gramaten 03.jpg'),W('National Museum of Eritrea','Established in 1992'),W('National Museum of Eritrea','exhibits cultural items and collections from local sites')],'National Museum of Eritrea',by('Sailko','CC BY-SA 3.0','sculpture')+BS," The file gives no date: the timeline year is a placeholder for an ancient work, not a sourced date. The identification rests on the photographer's caption. Photographed through glass in November 2015.",None),
('c',18,'Column Base and Capital, Failaka Island','','','Ancient',-250,'Kuwait (Failaka Island)','Stone','','',SC,NE,'GD','Sublime',152,
 'A black-and-white photograph of a short stone column: a capital with two big spiral scrolls sits on a drum carved with a ring of pointed leaves, on a stepped base. Low block walls and a pale empty sky lie behind, with tiny figures on the ruins. Feel: sunlit, worn, monumental.',
 'kuwait, failaka, ikaros, column, capital, scrolls, ionic, ruins, archaeology, hellenistic, greek, temple, stone, black and white',
 "A capital with two spiral scrolls sits on a short column drum carved with a ring of leaves. Low stone walls stand behind it. The photographer's caption places it among the archaeological sites on Failaka Island, Kuwait. The ancient Greeks colonized the bay of Kuwait in the 4th century BC. Remains of their settlement on Failaka include a large fort and two Greek temples.",
 [R('Archaeological sites in Failaka Island'),W('Failaka Island','In 4th century BC, the [[ancient Greeks]] colonized the bay of Kuwait'),W('Failaka Island','Remains of the settlement include a large [[Hellenistic]]')],'Failaka Island',by('Ghasem Bavi','CC BY-SA 4.0','monument')+BS," The file does not say which of the island's sites this is or give a date: the timeline year is a placeholder for an ancient work, not a sourced date. Photographed in November 2026.",SITE),
('c',20,'Two Columns in the Ruins on Failaka Island','','','Ancient',-250,'Kuwait (Failaka Island)','Stone','','',SC,NE,'GD','Yearning',152,
 'Two short pale stone columns with spiral-scroll capitals stand on a stepped platform inside low ruined walls, under a white-blue sky. A carved block with a palm-leaf fan stands on the wall at the left. Sand and more low ruins stretch behind. Feel: bleached, quiet, deserted.',
 'kuwait, failaka, ikaros, columns, capitals, scrolls, ionic, ruins, platform, archaeology, hellenistic, greek, temple, artemis, stone, desert',
 "Two short columns with scroll capitals stand on a stepped stone platform inside low ruined walls. A carved block with a fan of leaves stands on the wall at the left. The photograph was taken among the archaeological sites of Failaka Island, off Kuwait. Alexander the Great ordered the island to be called Icarus. In Hellenistic times it had a temple of Artemis.",
 [R('Archaeological sites in Failaka Island'),W('Failaka Island','[[Alexander the Great]] ordered the island to be called Icarus'),W('Failaka Island','there was a temple of [[Artemis]] on the island')],'Failaka Island',by('Ghasem Bavi','CC BY-SA 4.0','monument')+BS," The file does not say which of the island's sites this is or give a date: the timeline year is a placeholder for an ancient work, not a sourced date. Photographed in November 2026.",SITE),
('c',23,'Al Zubara Fort with a Cannon','','','1938',1938,'Qatar (Zubarah)','Coral rock and limestone, plastered','','',SC,NE,'RW','Sublime',154,
 'A dark iron cannon on a big spoked wooden carriage fills the foreground, seen from low down. Behind it rises a round sand-coloured tower with pointed battlements and a long fort wall, under streaked grey cloud. A rope fence runs along the left. Feel: stark, dusty, defensive.',
 'qatar, zubarah, al zubara fort, fort, cannon, tower, battlements, desert, coral rock, limestone, 1938, architecture, gulf',
 "An iron cannon on a wooden carriage stands in front of a round tower with pointed battlements. This is Al Zubara Fort in northern Qatar. Sheikh Abdullah bin Jassim Al Thani had it built in 1938 to serve as a Coast Guard station. Its walls are a metre thick, made of coral rock and limestone with mud as mortar and coated in gypsum plaster.",
 [R('the iron cannon'),W('Al Zubara Fort','Al Zubara Fort was built by Sheikh [[Abdullah bin Jassim Al Thani]] in 1938 to serve as a Coast Guard station'),W('Al Zubara Fort','were built by stacking pieces of [[coral rock]] and [[limestone]] using mud as a mortar')],'Al Zubara Fort',by('Youssef.ma.o','CC BY-SA 4.0','building')+BS,' Photographed in December 2017.',SITE),
('c',31,'The Dutch Island (Nui, Tuvalu)','Het Nederlandsch Eiland','Q. M. R. Ver Huell','1829',1829,'Tuvalu (Nui)','Lithograph','','British Library, London',PR,IN,'SS','Yearning',152,
 'A soft grey lithograph of a low island crowded with palm trees, seen across choppy water. Small boats with pointed sails dot the sea and tiny figures stand along the beach, with birds in a wide pale sky. A caption in Dutch script sits below. Feel: distant, breezy, quiet.',
 'tuvalu, nui, nederlandsch eiland, dutch island, ellice islands, atoll, palms, island, sea, boats, voyage, troost, maria reigersberg, pollux, lithograph, 1825',
 "A low island thick with palms lies across the water, with small boats offshore and figures along the beach. The Dutch caption reads Het Nederlandsch Eiland. A Dutch expedition found Nui, now part of Tuvalu, on the morning of 14 June 1825 and gave its main island that name. The plate comes from page 297 of Pieter Troost's account of the voyage, printed in 1829.",
 [R('Image extracted from page 297 of'),R('|date = 1829'),W('Nui (atoll)','found Nui on the morning of 14 June 1825 and named the main island')],'Nui (atoll)',None," The scan is from the British Library's digitised copy of Troost's book (Mechanical Curator set on Commons, tagged PD-old-70-1923); the maker is as the file's Creator template gives it. A European voyage print, taken because nothing made in Tuvalu was within reach at a usable size.",None),
('c',36,'Ornament of Parrotfish Teeth and Shell, Nauru','','','By 1891',1891,'Nauru','Parrotfish dental plates and shell','','Museum Fünf Kontinente, Munich',CO,IN,'MG','Yearning',152,
 'A ring of ridged, bone-white pieces strung side by side like a row of teeth, with one large smooth orange shell hanging at the front. It lies on a bright red display mount with a plaited cord trailing off. Feel: bright, spiky, odd.',
 'nauru, ornament, necklace, parrotfish, teeth, dental plates, shell, micronesia, pacific, jewellery, 1891, munich',
 "A ring of ridged white pieces is strung side by side, with one large orange shell hanging at the front. The photographer's caption gives the white pieces as the dental plates of parrotfish. The ornament is from Nauru and is dated 1891, three years after Germany annexed the island. It is shown in the Oceania collection of the state ethnology museum in Munich.",
 [R('Ornament made of parrot fish dental plates and shell, Nauru, 1891.'),R('Exhibit in the Oceanic collection of the Staatlichen Museums für Völkerkunde München'),W('Nauru','Germany annexed Nauru in 1888')],None,'The ornament is in the public domain; the photograph is by Daderot, who released it into the public domain (Wikimedia Commons). Free to use.'," The caption's 1891 is taken as the latest date for the ornament. The museum is now called the Museum Fünf Kontinente.",None),
('c',37,'Ornamental Band of Frigate Bird Feathers, Nauru','','','By 1891',1891,'Nauru','Frigate bird feathers, spondylus disks, shell and shark teeth','','Museum Fünf Kontinente, Munich',CO,IN,'MG','Yearning',150,
 'Long, dark, curling feathers hang in three bunches from a thin plaited cord strung across a bright red wall. Small pale shell fittings and beads mark each end and the middle. Feel: light, dark-on-red, ceremonial.',
 'nauru, ornament, band, frigate bird, feathers, spondylus, shell, shark teeth, micronesia, pacific, 1891, munich',
 "Long dark feathers hang in three bunches from a plaited cord, with small pale fittings at each end. The band is made of frigate bird feathers, spondylus disks, shell and shark teeth. It is from Nauru and is dated 1891. It hangs in the Oceania collection of the state ethnology museum in Munich.",
 [R('Ornamental band made of frigate bird feathers, spondylus disks, shell, shark teeth, Nauru, 1891.'),R('Exhibit in the Oceanic collection of the Staatlichen Museums für Völkerkunde München')],None,'The band is in the public domain; the photograph is by Daderot, who released it into the public domain (Wikimedia Commons). Free to use.'," The caption's 1891 is taken as the latest date for the band. The museum is now called the Museum Fünf Kontinente.",None),
('c',39,'Malé Friday Mosque (Hukuru Miskiy)','','','1656–58',1658,'Maldives (Malé)','Coral stone','','',SC,NE,'GD','Sublime',156,
 'A low, square grey stone building on a moulded stepped platform, under a wide tiered roof of corrugated metal. Bands of small carved panels run along its base, and dark window openings flank a doorway with steps. Modern white buildings rise behind. Feel: old, squat, weathered.',
 'maldives, male, malé, friday mosque, hukuru miskiy, mosque, coral stone, carving, 17th century, architecture, islamic, indian ocean',
 "A low stone building stands on a moulded platform under a tiered metal roof, with carved panels along its base. This is the Friday Mosque in Malé. It was built between 1656 and 1658, during the reign of Ibrahim Iskandar I. The walls are interlocking blocks of coral. The coral is soft and easily cut when wet and makes sturdy blocks when dry.",
 [R('Friday Mosque, Malé, Maldives'),W('Malé Friday Mosque','Construction of the mosque commenced in 1656 and was concluded in 1658, during the reign of [[Ibrahim Iskandar I]]'),W('Malé Friday Mosque','is made of interlocking coral blocks'),W('Malé Friday Mosque','Although the coral is soft and easily cut to size when wet, it makes sturdy building blocks when dry.')],'Malé Friday Mosque',by('Zairon','CC BY-SA 4.0','building')+BS,' Photographed in November 2018.',SITE),
('c',43,'Coral Tombstones at the Friday Mosque, Malé','','','Undated',1700,'Maldives (Malé)','Carved coral stone','','',SC,NE,'GD','Melancholy',152,
 'Rows of dark, lichen-stained tombstones crowd a sunlit yard, shoulder to shoulder. Some have pointed tops like a flame and some are rounded, each with a raised border. White walls and green leaves show behind. Feel: crowded, mossy, solemn.',
 'maldives, male, malé, friday mosque, hukuru miskiy, cemetery, graveyard, tombstones, headstones, coral stone, carving, islamic',
 "Rows of dark, weathered tombstones crowd a walled yard, some with pointed tops and some rounded. They stand in the graveyard of the Friday Mosque in Malé and are carved from coral. Women's tombstones have rounded tops and men's have pointed tops. Inscriptions for royalty are gilt.",
 [R('Friday Mosque, Malé, Maldives'),W('Malé Friday Mosque','surrounded by a graveyard with carved coral tombstones'),W('Malé Friday Mosque',"Women's tombstones have rounded tops; men's have pointed tops, and inscriptions for royalty are [[Gilding|gilt]]")],'Malé Friday Mosque',by('Zairon','CC BY-SA 4.0','carved stones')+BS," The file gives no date for the stones: the timeline year is a placeholder near the mosque's own date (1658), not a sourced date. Photographed in November 2018.",SITE),
('c',47,'Beaded Bracelet of an Intore Dancer (Ubuyeye)','Ubuyeye : bracelet en perles de danseur Intore','','Before 1947',1940,'Burundi (Kayondo)','Beads','','AfricaMuseum, Tervuren',CO,IN,'MG','Resolve',154,
 'A curved band of beadwork on a dark display shelf: a red and white zigzag along the top, then blue and white stripes breaking into a long fringe of beaded strings tipped with red. Yellow cords hang from each end. Feel: bright, rhythmic, festive.',
 'burundi, kayondo, intore, dancer, bracelet, ubuyeye, beadwork, beads, zigzag, fringe, dance, costume, tervuren',
 "A curved band of red, white and blue beads carries a zigzag along the top and a fringe of beaded strings below. It is an ubuyeye, a bracelet worn by an Intore dancer, from Kayondo in Burundi. Intore is a traditional dance performed by men in Rwanda and Burundi. In pre-colonial times it was a war dance of the Tutsi military. The bracelet came to the museum as a gift in 1947.",
 [R("''Ubuyeye'' : bracelet en perles de danseur Intore"),R('Kayondo, Burundi, s.d.'),R("Don de l'ULB, 1947"),W('Intore','performed by men in [[Rwanda]] and [[Burundi]]'),W('Intore',"In pre-colonial times, ''intore'' was a war dance performed by the [[Tutsi]] military")],None,by('Ji-Elle','CC BY-SA 4.0','bracelet')+BS," Museum number EO.0.0.41933, undated in the caption; the 1947 gift is taken as the latest date. Photographed in September 2019.",None),
('c',53,'Headband of an Intore Dancer','Diadème de danseur Intore','','Before 1950',1945,'Burundi','Sheep hair','','AfricaMuseum, Tervuren',CO,IN,'MG','Resolve',152,
 'A ring-shaped band tied with a knotted cord, with long white hair fanning out all round it like a halo, shown against a black background. Feel: wild, soft, electric.',
 'burundi, intore, dancer, headband, diadem, headdress, sheep hair, white, dance, costume, mwambutsa, tervuren',
 "Long white hair fans out from a narrow band tied with a cord. It is a headband worn by an Intore dancer in Burundi, made of sheep hair. The mwami Mwambutsa IV gave it as a gift in 1950. It is kept in the AfricaMuseum in Tervuren.",
 [R('Diadème de danseur Intore'),R('Poils de mouton'),R("Cadeau du ''mwami'' Mwambutsa IV, 1950"),R('Africa Museum, Tervuren')],None,by('Ji-Elle','CC BY-SA 4.0','headband')+BS," Museum number EO.1950.27.19, undated in the caption; the 1950 gift is taken as the latest date. Photographed in September 2019.",None),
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
        rec=f'Commons file: {name}\n'+raw
        rights=rights or 'Public domain. Free to use.'; imf=f'{IMG}/c_{ref:02d}.jpg'
        how=f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px), whose page and licence tags were read ({sq(str(li))[:160]}). The picture is Commons' 960 px rendering and the full-size link is the original file." if inf['w']>960 else f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px, used whole), whose page and licence tags were read ({sq(str(li))[:160]})."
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
            src.append(f'From {wurl(e[1])} (fetched 15 Dec 2026):\n'+txt[max(0,k-300):k+len(sq(e[2]))+300]); ev.append(sq(e[2]))
    if len(note.split())>72: print('LONG',ref,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',ref,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',ref,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note+see,re.I): print('WORD',ref)
    w0={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else 'Full-Bleed Color','craftSpec':'','region':region,
       'medium':medium,'subjectShort':SUBJ.get(sj,sj),'emotionShort':emo,'macroRegion':mr,'macroMedium':mm,'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':museum,
       'iconicScore':score,'searchTags':(f"{tags}, {t.lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries13','mgHint':MG[mm] if not mg else mg,'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    w0.update(w); w=w0
    if crop: w['crop']=crop
    if dims: w['dimensions']=dims
    if torig and torig!=t: w['titleOriginal']=torig
    w['auditNote']=("One work for every nation, round thirteen, 15 Dec 2026: chosen by eye for a country the site held no artwork from. Label details from "+how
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
    with open('/home/claude/vis/desc/countries13.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
