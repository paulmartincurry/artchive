# Top-up for nations at one to three (round fourteen, 16 Dec 2026): more works for countries the site held only one to three artworks from.
# Pools: Rijksmuseum photographs and voyage prints (rk) and Wikimedia Commons photographs of sites, museum objects and paintings (c).
# I holds the picks. Each note's evidence is a list of exact strings: R(...) from the holder's record or the Commons file page,
# W(article, string) from a fetched Wikipedia article saved in WORK/wk. The build writes w/src/<VAULT-id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint (the medium group) for tools/medgroup.py.
import json,re,sys,os,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
WORK='/home/claude/cr14'; IMG=WORK+'/im'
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
rkrec=json.load(open(WORK+'/rk.json')); rkcrop=json.load(open(WORK+'/rkcrop.json')); rkinfo=json.load(open(WORK+'/rkinfo.json'))
RKX={'200325073': '1082. P.Z. - MONACO', '200358972': "Monaco - La Façade de la Cour d'honneur", '200212253': 'Poulaho, koning der Vrienden Eilanden.', '200738614': 'Vaartuigen van de Vrienden-Eilanden.', '200822740': "Street View, Grant's Town. J. F. Coonley, Photo, Nassau.", '200738517': 'Der Marktplatz in Granada am Nicaragua-See.', '200825416': '414 Vorhalle der Begova Mosche Sarajevo.', '200287643': "Vue de Gracebay dans l'Isle d'Antigoa aux Indes occidentales. Dess. d'apr. nat. par L. Stobwasser.", '200201875': "Vue de l'Etablissement des missions à St. Johns dans l'Isle d'Antigoa aux Indes occidentales. Dess. d'apr. nat. par L. Stobwasser. gravé par F. Hegi.", '200212283': 'Gereedschap van de inwooneren van de Nieuwe Hebriden. 1. Versierzel dat door den neus gestooken wordt. 2. Een boog. 3. Eene pyl. 4. De punt van de pyl vergroot. 5. Fluitjens van riet.'}
sys.path.insert(0,'/home/user/artchive/tools/round/countries11/work'); import lic
def by(who,lic_,thing='work'): return f'The {thing} is in the public domain; the photograph is by {who}, {lic_} (Wikimedia Commons). Free to use with credit.'
BS=' Changed versions of the photograph must carry the same licence.'
SITE='Building & Site'
# kind, ref, title, titleOriginal, artist, dateLabel, year, region, medium, dims, museum, macroMedium, macroRegion, subject, mood, score, see, tags, note, evidence, noteSource article (or None = holder), rights (or None), extra audit, medium group (or None = from macroMedium)
I=[
# ---- Rijksmuseum ----
('rk','200325073','View of Monaco','Gezicht op Monaco','','1889–c. 1920',1900,'Monaco','Photomechanical print in colour','16.5 × 22.3 cm','',PH,EU,'SS','Sublime',154,
 'A colour view from a scrubby hillside down onto a coast: red-roofed houses crowd the shore, a flat-topped headland with a walled town juts into a pale blue sea, and hazy mountains run along the horizon. Feel: sunny, wide, postcard-bright.',
 'monaco, rock of monaco, monaco-ville, riviera, coast, sea, harbour, headland, town, red roofs, photochrom, view, mediterranean',
 "A hillside of scrub looks down on Monaco. Red-roofed houses fill the shore, and the old town sits on a flat-topped headland that juts into a pale blue sea. A caption in the corner reads 1082, P.Z., Monaco. The Rijksmuseum dates the colour print between 1889 and about 1920.",
 [R('Title: Gezicht op Monaco.'),R('Date: 1889 - ca. 1920.'),R('Inscription read from the print: 1082. P.Z. - MONACO')],None,None,'',None),
('rk','200358972',"Court of Honour of the Prince's Palace, Monaco",'Gezicht op de binnenplaats van het prinselijk paleis van Monaco','','1870–1900',1885,'Monaco','Albumen print','10.8 × 16.4 cm','',PH,EU,'MG','Resolve',150,
 'A sepia photograph of a palace courtyard: a white double staircase curves up in a horseshoe to a gallery of round arches with painted vaults, with lamps on the stair posts and rows of windows above. Feel: formal, symmetrical, grand.',
 "monaco, prince's palace, palais princier, court of honour, cour d'honneur, staircase, horseshoe staircase, arcade, gallery of hercules, courtyard, architecture, albumen print",
 "A double staircase curves up from a paved courtyard to a gallery of painted arches. The caption printed on the mount calls it the facade of the Cour d'honneur, Monaco. This is the court of honour of the Prince's Palace, where a horseshoe-shaped staircase leads up to the Gallery of Hercules. The Rijksmuseum dates the albumen print between 1870 and 1900.",
 [R('Title: Gezicht op de binnenplaats van het prinselijk paleis van Monaco.'),R('albuminedruk'),R('Date: 1870 - 1900.'),R("Inscription read from the print: Monaco - La Façade de la Cour d'honneur"),W("Prince's Palace of Monaco",'external horseshoe-shaped staircase which leads from the court of honour to the open gallery known as the Gallery of Hercules')],None,None,'',None),
('rk','200323827','Montenegrin Soldiers at Cetinje Monastery','Montenegrijnse militairen bij het klooster van Cetinje','','1880–1910',1895,'Montenegro (Cetinje)','Photograph on baryta paper','11 × 16.7 cm','',PH,EU,'RW','Resolve',150,
 'A faded sepia photograph: a long column of soldiers marches down a walled road toward the camera, and behind them a stone monastery with an arcaded wing and a square bell tower sits under a rocky, scrubby hillside. Feel: dusty, martial, old.',
 'montenegro, cetinje, cetinje monastery, soldiers, army, march, column, monastery, bell tower, hillside, balkans, photograph',
 "A column of soldiers marches down a walled road toward the camera. Behind them a stone monastery with an arcaded wing and a square bell tower stands under a rocky hillside. The Rijksmuseum titles the photograph Montenegrin soldiers at the monastery of Cetinje and dates it between 1880 and 1910. The monastery was wrecked in 1692 and rebuilt from 1701.",
 [R('Title: Montenegrijnse militairen bij het klooster van Cetinje.'),R('Date: 1880 - 1910.'),W('Cetinje Monastery','It was devastated in 1692, during the [[Morean War]], and rebuilt between 1701')],None,None,'',None),
('rk','200323825','Street in Cetinje','Straatgezicht in Cetinje','','1880–1910',1895,'Montenegro (Cetinje)','Photograph on baryta paper','11.4 × 16.3 cm','',PH,EU,'MG','Yearning',146,
 'A sepia photograph of a wide, empty dirt street running between rows of low plain houses toward bare hills. A few small figures walk in the road and a man in a long dark coat stands at the right edge; leafless trees rise behind the roofs. Feel: quiet, bare, provincial.',
 'montenegro, cetinje, street, main street, houses, town, hills, pedestrians, balkans, capital, photograph',
 "A wide unpaved street runs between rows of low houses toward bare hills. A few people walk in the road, and a man in a long dark coat stands at the right. The Rijksmuseum titles it a street view in Cetinje and dates the photograph between 1880 and 1910. Cetinje is the old royal capital of Montenegro.",
 [R('Title: Straatgezicht in Cetinje.'),R('Date: 1880 - 1910.'),W('Cetinje','Old Royal Capital')],None,None,'',None),
('rk','200212253','Poulaho, King of the Friendly Islands','Portret van Poulaho, koning van Tonga','','1795–1803',1799,'Tonga','Engraving and etching','22.7 × 15 cm','',PR,IN,'MG','Resolve',154,
 'A black-and-white engraved portrait, head and shoulders: a man with curling shoulder-length hair looks up and to the side from under a huge fan-shaped headdress, with strings of beads hanging over his bare chest. Feel: steady, regal, close.',
 'tonga, friendly islands, poulaho, paulaho, tui tonga, king, chief, portrait, headdress, feathers, james cook, third voyage, webber, engraving',
 "A man looks out from under a tall fan-shaped headdress. His hair curls to his shoulders and strings of beads hang over his bare chest. The Dutch caption names him Poulaho, king of the Friendly Islands. The plate comes from a Dutch edition of James Cook's voyages, printed between 1795 and 1803. Tonga became known as the Friendly Islands after its welcome of Cook in 1773.",
 [R('Title: Portret van Poulaho, koning van Tonga.'),R('De prent is gebruikt in: Cook, James. Reize rondom de Waereld'),R('Inscription read from the print: Poulaho, koning der Vrienden Eilanden.'),W('Tonga','Tonga became known in the West as the "Friendly Islands" because of the congenial reception accorded to Captain [[James Cook]] on his first visit in 1773')],None,None,'',None),
('rk','200738614','Boats of the Friendly Islands','Boten van de bewoners van de Vrienden Eilanden (Tonga Archipel)','','1799–1800',1800,'Tonga','Print','23 × 37.4 cm','',PR,IN,'SS','Yearning',152,
 'A grey engraving of sailing canoes on choppy water under a streaked sky: a large double canoe with a tall triangular sail and a hut on its deck in the middle, other sails at each side, and two men paddling a small canoe in front. Feel: breezy, busy, far away.',
 'tonga, friendly islands, canoes, sailing canoe, double canoe, boats, sea, sail, paddlers, james cook, voyage, engraving',
 "Sailing canoes with tall triangular sails cross choppy water, one with a hut on its deck. Two men paddle a small canoe in the foreground. The Dutch caption reads vessels of the Friendly Islands, the old European name for Tonga. The print comes from a Dutch edition of James Cook's voyages, published in 1799 and 1800.",
 [R('Title: Boten van de bewoners van de Vrienden Eilanden (Tonga Archipel).'),R('Prent uit: Cook, James. Reize rondom de Waereld'),R('1799-1800, dl. 6, p. 140.'),R('Inscription read from the print: Vaartuigen van de Vrienden-Eilanden.')],None,None,'',None),
('rk','200822740',"Street View, Grant's Town, the Bahamas",'Straatgezicht in Grant Town op het eiland Grand Bahama','Jacob Frank Coonley','1889–95',1892,'Bahamas','Albumen print','17.7 × 21.6 cm','',PH,AM,'MG','Yearning',150,
 'A brown-toned photograph of a sandy road running under a huge spreading tree, past wooden houses with shingled roofs. A man in a straw hat stands in the left foreground with his back turned, and a small figure walks far down the road. Feel: shady, hot, still.',
 "bahamas, nassau, grant's town, grants town, street, road, tree, wooden houses, straw hat, coonley, caribbean, albumen print, 19th century",
 "A sandy road runs under a huge spreading tree past wooden houses with shingled roofs. A man in a straw hat stands with his back to the camera, and a woman walks in the distance. The caption printed on the photograph reads Street View, Grant's Town, and credits Coonley of Nassau. The Rijksmuseum dates the albumen print between 1889 and 1895.",
 [R("Inscription read from the print: Street View, Grant's Town. J. F. Coonley, Photo, Nassau."),R('albuminedruk'),R('Date: 1889 - 1895.'),R('Maker: Jacob Frank Coonley (mentioned on object).')],None,None," The Rijksmuseum's title places Grant Town on Grand Bahama; the caption printed on the photograph names Grant's Town and Coonley's Nassau studio, so the label gives the Bahamas without an island.",None),
('rk','200887703','Barbados Made Pottery','','W. L. Johnson & Co.','c. 1906–c. 1920',1913,'Barbados','Postcard','9 × 14 cm','',PH,AM,'MG','Yearning',148,
 'A grey-toned postcard of a quayside covered with hundreds of dark clay jugs, pots, kettles and bowls set out on the ground. A woman in a straw hat, white blouse and long skirt stands among them holding a jug, and rowing boats are packed together on the water behind. Feel: busy, sunlit, everyday.',
 'barbados, pottery, pots, jugs, monkey jars, market, quay, careenage, boats, woman, straw hat, postcard, caribbean, west indies',
 "Hundreds of dark clay jugs, pots and bowls are spread across a quayside. A woman in a straw hat and long skirt stands among them holding a jug, and rowing boats crowd the water behind. The printed caption reads Barbados made Pottery. The Rijksmuseum dates the postcard between about 1906 and 1920.",
 [R('Title: Barbados made Pottery.'),R('Maker: W.L. Johnson & Co. Ltd., anonymous.'),R('Date: ca. 1906 - ca. 1920.')],None,None,'',None),
('rk','200887709','The Bearded Tree, Barbados',"The Bearded Tree from which Barbados derives it's name",'','c. 1900–06',1903,'Barbados','Hand-coloured collotype postcard','14 × 9 cm','',PH,AM,'MG','Sublime',150,
 'A hand-coloured upright postcard of a huge fig tree: a wall of thin grey trunks and hanging roots rising into dark green leaves, with a few small people standing at its foot among banana plants. Feel: towering, shady, strange.',
 'barbados, bearded fig tree, ficus citrifolia, tree, aerial roots, banana plants, people, hand-coloured, postcard, caribbean, west indies',
 "A wall of thin grey trunks and hanging roots rises into dark green leaves. A few people stand at its foot among banana plants. The caption calls it the bearded tree from which Barbados takes its name. That name comes from Portuguese or Spanish words meaning the bearded ones. The Rijksmuseum describes the card as a hand-coloured collotype made by 1906.",
 [R("Title: The Bearded Tree from which Barbados derives it's name."),R('lichtdruk, met de hand gekleurd'),R('Date: ca. 1900 - in of voor 1906.'),W('Barbados','both meaning "the bearded ones"')],None,None,'',None),
('rk','200738517','The Market Square in Granada, Nicaragua','Marktplein in Granada bij het meer van Nicaragua, Midden-Amerika','','c. 1835–c. 1863',1850,'Nicaragua (Granada)','Print','16.5 × 24.5 cm','',PR,AM,'MG','Yearning',150,
 'A grey engraving of a broad town square: open-sided market halls with big tiled roofs, a domed church tower and pale hills behind, small riders and walkers crossing the square, and a group sitting by a cart loaded with barrels in the shadowed foreground. Feel: calm, hazy, colonial.',
 'nicaragua, granada, market square, marketplace, lake nicaragua, church, market halls, cart, barrels, riders, central america, meyers universum, engraving',
 "Open-sided market halls with tiled roofs line a broad square, with a domed church tower and hills behind. People sit by a cart of barrels in the foreground and riders cross the square. The German caption reads the market place in Granada on Lake Nicaragua. The print appeared in Meyer's Universum, published at Hildburghausen between 1835 and 1863.",
 [R("Prent verschenen in: Meyer, Joseph. Meyer's Universum. Hildburghausen: Bibliographisches Institut, 1835-1863."),R('Inscription read from the print: Der Marktplatz in Granada am Nicaragua-See.')],None,None,'',None),
('rk','200825416',"Porch of the Bey's Mosque, Sarajevo",'Entree van de Begovamoskee te Sarajevo','','1870–1900',1885,'Bosnia and Herzegovina (Sarajevo)','Albumen print','18.1 × 24.2 cm','',PH,EU,'GD','Resolve',152,
 'A sepia photograph of a mosque porch seen at an angle: pointed arches of striped stone on slim columns, painted walls and a carved doorway behind them, a leafy tree at the left and a stone trough in the paved court. Feel: ornate, shaded, hushed.',
 "bosnia, sarajevo, gazi husrev-beg mosque, begova dzamija, bey's mosque, mosque, porch, portico, arches, columns, ottoman architecture, albumen print",
 "Striped pointed arches on stone columns front a porch with painted walls and a carved doorway. A tree stands at the left and a stone trough sits in the paved court. The printed caption reads porch of the Begova mosque, Sarajevo. The Gazi Husrev-beg Mosque was built in the 16th century and is the largest historical mosque in Bosnia and Herzegovina.",
 [R('Title: Entree van de Begovamoskee te Sarajevo.'),R('albuminedruk'),R('Inscription read from the print: 414 Vorhalle der Begova Mosche Sarajevo.'),W('Gazi Husrev-beg Mosque','Gazi Husrev-begova džamija'),W('Gazi Husrev-beg Mosque','Built in the 16th century, it is the largest historical mosque in Bosnia and Herzegovina')],None,None,'',None),
('rk','200287643','View of Gracebay on the Island of Antigua','Gezicht op de baai van het eiland Antigua','Johann Hürlimann','1803–50',1830,'Antigua and Barbuda','Print','25.6 × 33.7 cm','',PR,AM,'SS','Yearning',152,
 'A soft grey print of a tropical hillside: a man and a woman with a bundle on her head walk across a field in front, a cluster of white buildings sits on a rise beyond, and a bay ringed with rounded hills opens behind, framed by a big tree at the left and spiky agaves at the right. Feel: gentle, airy, distant.',
 'antigua, antigua and barbuda, gracebay, grace bay, moravian mission, bay, hills, mission station, figures, agave, caribbean, west indies, stobwasser, print',
 "A man and a woman with a bundle on her head walk across a hillside field. Beyond them white buildings stand on a rise above a bay ringed with hills. The French caption calls it a view of Gracebay on the island of Antigua, drawn from life by Stobwasser. Birmann & Fils published it in Basel to raise money for Protestant missions.",
 [R("Inscription read from the print: Vue de Gracebay dans l'Isle d'Antigoa aux Indes occidentales. Dess. d'apr. nat. par L. Stobwasser."),R('Gepubliceerd door de Zwisterse uitgever Birmann & Fils ten behoeve van de evangelische missies.'),R('Maker: Johann Hürlimann (mentioned on object).')],None,None,'',None),
('rk','200201875',"The Mission Settlement at St. John's, Antigua","Vue de l'Etablissement des missions à St. Johns dans l'Isle d'Antigoa",'Franz Hegi','1824–50',1835,"Antigua and Barbuda (St. John's)",'Print','24.8 × 32.8 cm','',PR,AM,'MG','Yearning',152,
 'A grey print of a paved yard under one enormous spreading tree: a group of people sits in its shade, wooden houses with shingled roofs and tall palms stand around, and a horse and two-wheeled cart wait at the right. Feel: shaded, orderly, quiet.',
 "antigua, antigua and barbuda, st john's, saint john's, moravian mission, mission settlement, tree, houses, palms, cart, caribbean, west indies, stobwasser, hegi, print",
 "A group of people sits in the shade of a huge tree in the middle of a paved yard. Wooden houses with shingled roofs and palm trees stand around it, and a horse and cart wait at the right. The French caption calls it the mission settlement at Saint John's on Antigua. It credits the drawing to Stobwasser and the engraving to Hegi.",
 [R("Inscription read from the print: Vue de l'Etablissement des missions à St. Johns dans l'Isle d'Antigoa aux Indes occidentales. Dess. d'apr. nat. par L. Stobwasser. gravé par F. Hegi."),R('Maker: Franz Hegi (mentioned on object).'),R('Date: 1824 - 1850.')],None,None,'',None),
('rk','200889439','Empire Day, St. Lucia','Empire Day, St. Lucia, West Indies','','c. 1906–17',1912,'Saint Lucia','Postcard, halftone with colour lithography','9 × 14 cm','',PH,AM,'RW','Resolve',148,
 'A colour postcard looking down a road between stone buildings and garden walls: a band and a column of people in white march toward the camera, crowds line the walls, green hills rise behind and a tall palm trunk stands at the right. Feel: festive, bright, crowded.',
 'saint lucia, st lucia, castries, empire day, parade, procession, band, crowd, palm, street, colonial, postcard, caribbean, west indies',
 "A parade in white marches along a road between stone buildings, led by a band. Crowds line the walls and a tall palm stands at the right. The caption reads Empire Day, St Lucia, West Indies. Empire Day was held on 24 May, Queen Victoria's birthday. The Rijksmuseum dates the card between about 1906 and 1917.",
 [R('Title: Empire Day, St. Lucia, West Indies.'),R('Date: ca. 1906 - in of voor 1917.'),R('sleutel in autotypie met kleurenlithografie'),W('Commonwealth Day',"Empire Day/Commonwealth Day was formerly held on 24 May, coinciding with Queen Victoria's birthdate")],None,None,'',None),
('rk','200889575','A Grog Mill, St. Vincent','A Grog Mill. St. Vincent, C.V.','','c. 1906–c. 1940',1920,'Saint Vincent and the Grenadines','Postcard','9 × 14 cm','',PH,AM,'MG','Resolve',148,
 'A grey postcard of a small wooden cane mill in a field: two oxen are yoked to a long curved pole that turns it, one man stands beside the animals and another sits at the mill, and cut cane lies scattered on the ground with hills behind. Feel: slow, rough, hardworking.',
 'saint vincent, st vincent, grenadines, grog mill, sugar mill, cane mill, sugar cane, oxen, rum, farm, labour, postcard, caribbean, west indies',
 "Two oxen are yoked to a long curved pole that turns a wooden mill. One man stands by the animals and another sits at the mill. Cane stalks litter the ground. The printed caption reads A Grog Mill, St Vincent. The Rijksmuseum dates the postcard between about 1906 and 1940.",
 [R('Title: A Grog Mill. St. Vincent, C.V..'),R('Date: ca. 1906 - ca. 1940.')],None,None,'',None),
('rk','200212283','Tools of the People of the New Hebrides','Gereedschap gemaakt door de oorspronkelijke bewoners van de Nieuwe Hebriden','','1795–1803',1799,'Vanuatu','Engraving and etching','23.7 × 15.5 cm','',PR,IN,'BD','Yearning',146,
 'A black-and-white plate of six objects on a blank ground inside a ruled border: a tall bow at the left, a club hung with a looped cord and tassel in the middle, a thin arrow and its enlarged point at the right, a set of panpipes and a small curved ornament, each with a number. Feel: neat, spare, catalogue-like.',
 'vanuatu, new hebrides, tools, weapons, bow, arrow, club, panpipes, pan flute, nose ornament, james cook, voyage, engraving, oceania',
 "Six objects are laid out on a blank page. They are a tall bow, a club hung with a cord and tassel, an arrow, its point drawn larger, panpipes and a small nose ornament. The Dutch caption lists them as things of the people of the New Hebrides. The plate comes from a Dutch edition of James Cook's voyages. Cook named the islands in 1774, and they are now Vanuatu.",
 [R('Inscription read from the print: Gereedschap van de inwooneren van de Nieuwe Hebriden. 1. Versierzel dat door den neus gestooken wordt. 2. Een boog. 3. Eene pyl. 4. De punt van de pyl vergroot. 5. Fluitjens van riet.'),R('De prent is gebruikt in: Cook, James. Reize rondom de Waereld'),W('New Hebrides','named after the [[Hebrides]] in [[Scotland]] by Captain [[James Cook]] in 1774, was the colonial name for the island group in the [[Pacific Ocean|South Pacific Ocean]] that is now [[Vanuatu]]')],None,None,'',None),
# ---- Wikimedia Commons ----
('c',2,'Qasr al-Farid, Hegra','','','1st century CE',50,'Saudi Arabia (Hegra)','Sandstone','','',SC,NE,'GD','Sublime',160,
 'A lone orange sandstone boulder in open desert with a tall tomb front carved into one side: flat columns, a small dark doorway and stepped battlements along the top. Wind-rippled sand fills the foreground under a blue sky with white clouds. Feel: solitary, monumental, golden.',
 "saudi arabia, hegra, mada'in salih, madain saleh, al-ula, qasr al-farid, lonely castle, nabataean, tomb, rock-cut, desert, sandstone, world heritage",
 "A tomb front is carved into one side of a lone sandstone boulder in open desert. Columns in relief flank a small doorway, and stepped battlements run along the top. Wind-rippled sand fills the foreground. This is Qasr al-Farid, the Lonely Castle, the largest tomb at Hegra. Most of the remains there date from the Nabataean Kingdom.",
 [R('A majority of the vestiges date from the Nabatean kingdom (1st century AD).'),W('Hegra',"File:Mada'in Saleh 2017.jpg|Qasr Al-Farid necropolis"),W('Hegra',"in Mada'in Salih is the largest tomb at the archaeological site"),W('Hegra','A majority of the remains date from the time of the [[Nabataean Kingdom]]')],'Hegra',by('Ahmad AlHasanat','CC BY-SA 4.0','monument')+BS,'',SITE),
('c',3,'Eagle over a Tomb Doorway, Hegra','','','1st century CE',50,'Saudi Arabia (Hegra)','Sandstone','','',SC,NE,'DB','Resolve',150,
 'A close view of smooth orange rock: a carved eagle with folded wings perches on the peak of a low triangular pediment above a small dark doorway, with rough chisel marks covering the rock face around it. Feel: warm, spare, watchful.',
 "saudi arabia, hegra, mada'in salih, qasr al-farid, nabataean, eagle, tomb, doorway, pediment, relief, rock-cut, sandstone",
 "A carved eagle perches above the triangular pediment of a doorway cut into orange sandstone. Chisel marks cover the rock face around it. The photographer's file places it at Qasr al-Farid in Hegra and dates the tomb to the 1st century CE. The site has more than 110 Nabataean tombs carved into sandstone outcrops.",
 [R('Commons file: Qasr al-Farid, Hegra (Madain Salih), 1st cent. CE, Saudi Arabia (10).jpg'),W('Hegra','The site features more than 110 well-preserved Nabataean tombs carved into sandstone outcrops.')],'Hegra',by('Richard Mortel (Flickr)','CC BY 2.0','monument'),'',SITE),
('c',7,'Mask of the Mask Temple, Lamanai','','','Ancient',500,'Belize (Lamanai)','Stone','','',SC,IN,'GD','Dread',158,
 'A giant grey stone face set in a temple wall: heavy lips, a broad nose, half-closed eyes and a tall banded headdress, framed on both sides by blocks carved with scrolls and streaked with green moss. Feel: massive, ancient, impassive.',
 'belize, lamanai, mask temple, maya, mask, stone face, temple, carving, archaeology, ruins, mesoamerica',
 "A huge stone face with heavy lips, a broad nose and a tall headdress looks out from a temple wall. Carved blocks frame it on both sides, and moss stains the stone green. It is a mask of the Mask Temple at Lamanai, a Maya site in Belize. The Mask Temple is among the larger structures that archaeologists there have restored.",
 [R('Mask of the Mask Temple (N9-56) in Lamanai, Belize'),W('Lamanai','Archaeological work has concentrated on the investigation and restoration of the larger structures, most notably the [[Mask Temple, Lamanai|Mask Temple]]'),W('Lamanai','[[Maya civilization]]')],'Lamanai',by('Tibor Marcinek','released to the public domain','monument'),' The file gives no date for the mask.',SITE),
('c',11,'Frieze of El Castillo, Xunantunich','','','Ancient',800,'Belize (Xunantunich)','Stucco on stone','','',SC,IN,'GD','Sublime',156,
 'The upper side of a dark stone pyramid against a blue sky with one white cloud: a long band of pale stucco carving runs across it, packed with masks, seated figures and square framed panels, with a ruined crest above. Feel: bright, intricate, towering.',
 'belize, xunantunich, el castillo, maya, frieze, stucco, pyramid, temple, carving, archaeology, ruins, mesoamerica',
 "A band of pale stucco carving runs across the upper side of a dark stone pyramid. It is filled with masks, figures and framed panels. The pyramid is El Castillo at Xunantunich, a Maya site in Belize. The stucco friezes sit on the pyramid's final stage. The northern and southern ones have eroded.",
 [R('Friese, El Castillo, Xunantunich'),W('Xunantunich','The fine stucco or "friezes" are located on the final stage. The northern and southern friezes have eroded'),W('Xunantunich','better known structures is the pyramid known as "El Castillo"'),W('Xunantunich','Maya')],'Xunantunich',by('cjuneau (Flickr)','CC BY 2.0','monument'),' The file gives no date for the frieze.',SITE),
('c',13,'Giraffes, Tsodilo Hills','','','Undated',1000,'Botswana (Tsodilo)','Pigment on rock','','',PA,IN,'DB','Yearning',156,
 'Dull red animal figures painted on a blue-grey rock face: four giraffes with long necks, the largest at the top, and a few stockier animals at the lower left, with white and pink streaks in the stone. Feel: ancient, cool, quiet.',
 'botswana, tsodilo, tsodilo hills, rock art, rock painting, giraffe, animals, san, kalahari, world heritage, prehistoric',
 "Four giraffes and several other animals are painted in dull red on a blue-grey rock face. The largest giraffe stands at the top with its neck stretched up. The photographer's caption calls it animal rock art at Tsodilo. Tsodilo is a UNESCO World Heritage Site in Botswana.",
 [R('Animal rock art at Tsodilo'),W('Tsodilo','UNESCO World Heritage Site in Botswana')],'Tsodilo',by('Oliver Vass','CC BY-SA 3.0','rock painting')+BS,' The file gives no date for the painting.',SITE),
('c',16,'Rhinoceros, Tsodilo Hills','','','Undated',1000,'Botswana (Tsodilo)','Pigment on rock','','',PA,IN,'DB','Resolve',154,
 'A stocky animal with two horns on its snout painted in solid orange-red on streaked grey rock, facing right, with a few pale blotches and smaller marks under its belly. Feel: bold, simple, old.',
 'botswana, tsodilo, tsodilo hills, rock art, rock painting, rhinoceros, rhino, animal, san, kalahari, world heritage, prehistoric',
 "A stocky animal with two horns on its snout is painted in orange-red on grey rock. Its body is filled in solid, and smaller marks sit under its belly. The file calls it one of the rock paintings in the Tsodilo Hills of Botswana. A South African writer first described the paintings in a 1958 book, The Lost World of the Kalahari.",
 [R('Rock paintings in Tsodilo Hills, Botswana'),W('Tsodilo',"the South African writer who first described the paintings in his 1958 book ''The Lost World of the Kalahari''")],'Tsodilo',by('Joachim Huber (Flickr)','CC BY-SA 2.0','rock painting')+BS,' The file gives no date for the painting.',SITE),
('c',17,'Two Rhinos, Tsodilo Hills','','','Undated',1000,'Botswana (Tsodilo)','Pigment on rock','','',PA,IN,'DB','Yearning',154,
 'Two rhinoceroses drawn in dark red outline, one above the other, on a pale buff rock wall beside a deep crack. Each has a round body, short legs and a long curved horn. Feel: delicate, spare, ancient.',
 'botswana, tsodilo, tsodilo hills, rock art, rock painting, rhinoceros, two rhino, animals, san, kalahari, world heritage, prehistoric',
 "Two rhinoceroses are drawn in dark red outline, one above the other, on a pale rock wall. Each has a round body, short legs and a long horn. The photographer's caption calls it the Two Rhino painting at Tsodilo. Tsodilo is a UNESCO World Heritage Site in Botswana.",
 [R("The 'Two Rhino' painting at Tsodilo."),W('Tsodilo','UNESCO World Heritage Site in Botswana')],'Tsodilo',by('Oliver Vass','CC BY-SA 3.0','rock painting')+BS,' The file gives no date for the painting.',SITE),
('c',19,'Flateyjarbók, Folio 5 Verso','','Jón Þórðarson and Magnús Þórhallsson','1387–94',1390,'Iceland','Ink and colour on vellum','','Árni Magnússon Institute for Icelandic Studies, Reykjavík',DW,EU,'GD','Resolve',160,
 'A worn vellum manuscript page with two columns of dense black script and red headings. A tall initial in red and green runs down the left margin with a small scene of figures inside it, and little figures and beasts are drawn along the bottom edge. Feel: dense, aged, storied.',
 'iceland, flateyjarbok, flateyjarbók, manuscript, saga, olaf tryggvason, illuminated initial, vellum, medieval, gks 1005, old norse, kings sagas',
 "Two columns of black script fill a vellum page, with red headings. A tall initial in red and green runs down the left margin with a small scene inside it. More figures and beasts are drawn along the bottom edge. The page is from Flateyjarbók, the largest medieval Icelandic manuscript. It holds the end of one saga and the start of the saga of Olaf Tryggvason.",
 [R("Page 5v of Flateyjarbók (GKS 1005), including the end of ''Eiríks saga víðförla'' and the start of ''Ólafs Saga Tryggvasonar''"),R('|author=Jón Þórðarson and Magnús Þórhallsson'),W('Flateyjarbók',"''Flateyjarbók'' is the largest medieval Icelandic manuscript, comprising 225 written and illustrated vellum leaves"),W('Flateyjarbók','They are preserved and studied by the [[Árni Magnússon Institute for Icelandic Studies]]')],'Flateyjarbók',None,'','Book & Manuscript'),
('c',20,'Flateyjarbók, Folio 76 Recto','','Jón Þórðarson and Magnús Þórhallsson','1387–94',1390,'Iceland','Ink and colour on vellum','','Árni Magnússon Institute for Icelandic Studies, Reykjavík',DW,EU,'GD','Resolve',158,
 'A browned vellum manuscript page with two columns of black script. At upper left a large initial in red, green and blue holds a small figure, and smaller red and green initials mark new sections down the page. Feel: dense, warm, medieval.',
 'iceland, flateyjarbok, flateyjarbók, manuscript, saga, harald fairhair, illuminated initial, vellum, medieval, gks 1005, old norse, kings sagas',
 "Two columns of black script cover the page. At upper left a large initial in red, green and blue holds a small figure. The page is from Flateyjarbók and holds the start of the tale of Harald Fairhair. Two priests, Jón Þórðarson and Magnús Þórhallsson, wrote the manuscript for Jón Hákonarson. It was given to the Danish king in 1656 and came back to Iceland in 1971.",
 [R('Page 76r of Flateyjarbók, showing the end of Hálfdanar þáttur svarta and the beginning of Haralds þáttur hárfagra'),W('Flateyjarbók','It was commissioned by the knight and lawspeaker, Jón Hákonarson, and produced by the priests and scribes Jón Þórðarson and [[Magnús Þórhallsson]]'),W('Flateyjarbók','The manuscript was given as a present from Bishop Brynjólfur to King Frederick III in 1656'),W('Flateyjarbók','were eventually repatriated to Iceland in 1971')],'Flateyjarbók',None,'','Book & Manuscript'),
('c',22,'Waterfall (Foss)','Foss','Þórarinn B. Þorláksson','1909',1909,'Iceland','','','',PA,EU,'SS','Sublime',152,
 'A close painting of white water pouring between dark, rounded boulders in three streams and foaming in a pool below, with mossy brown rocks in the lower right corner. Thick paint, strong contrast. Feel: loud, cold, forceful.',
 'iceland, waterfall, foss, river, rocks, boulders, white water, landscape, thorarinn thorlaksson, þórarinn þorláksson, icelandic painting',
 "White water pours between dark boulders in three streams and foams in a pool below. Mossy rocks fill the lower right corner. The file gives the title as Foss, Icelandic for waterfall, and the year as 1909. Þórarinn B. Þorláksson was the first Icelander to exhibit paintings in Iceland.",
 [R("'''''Foss''''' (''Waterfall'') by [[:en:Þórarinn B. Þorláksson|Þórarinn B. Þorláksson]] (1867-1924). Made in 1909."),W('Þórarinn B. Þorláksson','the first Icelander to exhibit paintings in Iceland')],'Þórarinn B. Þorláksson',None,' The file names no holder or medium, so the label gives none.',None),
('c',23,'Hekla from Laugardalur (Hekla úr Laugardal)','Hekla úr Laugardal','Þórarinn B. Þorláksson','1922',1922,'Iceland','','','',PA,EU,'SS','Sublime',154,
 'A wide evening landscape: a snow-covered mountain glowing pink above a band of blue hills and a dark plain with a winding river, with green slopes and low dark trees falling away in the foreground. Feel: still, vast, luminous.',
 'iceland, hekla, volcano, laugardalur, mountain, snow, evening, plain, river, landscape, thorarinn thorlaksson, þórarinn þorláksson, icelandic painting',
 "A snow-covered mountain glows pink above a band of blue hills and a wide dark plain with a river. Green slopes with low trees fall away in the foreground. The file titles it Hekla from Laugardalur and dates it 1922. Hekla is a volcano in the south of Iceland. Þórarinn had trained as a painter in Denmark.",
 [R("'''''Hekla úr Laugardal'''''"),R('Made in 1922.'),W('Hekla','Stratovolcano in South of Iceland'),W('Þórarinn B. Þorláksson','to study art in Denmark, and he trained there from 1895 to')],'Þórarinn B. Þorláksson',None,' The file names no holder or medium, so the label gives none.',None),
('c',24,'Sunset by Tjörnin (Sólarlag við Tjörnina)','Sólarlag við Tjörnina','Þórarinn B. Þorláksson','1905',1905,'Iceland (Reykjavík)','','','',PA,EU,'MG','Melancholy',156,
 'A sunset painting: a row of buildings and a church spire stand in black silhouette against a sky of orange, red and violet cloud, their shapes repeated in a strip of still water, with almost black land in front. Feel: fiery, hushed, dusk.',
 'iceland, reykjavik, reykjavík, tjornin, tjörnin, sunset, silhouette, church, spire, lake, reflection, evening, thorarinn thorlaksson, þórarinn þorláksson',
 "A row of buildings and a church spire stand black against an orange and red sky. Their shapes repeat in a strip of still water below, and the land in front is almost black. The file titles the painting Sunset by Tjörnin and dates it 1905. Tjörnin is a lake in Reykjavík.",
 [R("'''''Sólarlag við Tjörnina''''' (''Sunset by [[:en:Tjörnin|Tjörnin]]'')"),R('|Date           = 1905'),W('Tjörnin','Lake in Reykjavík, Iceland')],'Þórarinn B. Þorláksson',None,' The file names no holder or medium, so the label gives none.',None),
('c',25,'Summer Evening in Reykjavík (Sumarkvöld við Reykjavík)','Sumarkvöld við Reykjavík','Þórarinn B. Þorláksson','1904',1904,'Iceland (Reykjavík)','','','',PA,EU,'SS','Melancholy',156,
 'A twilight seascape: a lone figure sits on dark shore rocks looking out over a calm silver bay, under a violet-grey sky with thin streaks of pink at the horizon and low islands far out. Feel: lonely, calm, long northern dusk.',
 'iceland, reykjavik, reykjavík, summer evening, twilight, bay, sea, shore, rocks, figure, solitude, thorarinn thorlaksson, þórarinn þorláksson, icelandic painting',
 "A figure sits alone on dark shore rocks, looking out over a calm bay. The sky is violet-grey with thin streaks of pink at the horizon. The file titles it Summer Evening in Reykjavík and dates it 1904. Þórarinn first studied painting under Thóra Thoroddsen, an Icelandic woman trained in Copenhagen.",
 [R("''Sumarkvöld við Reykjavík'' (''Summer Evening in Reykjavík'')"),R('Made in 1904.'),W('Þórarinn B. Þorláksson','Þórarinn studied painting under a [[Copenhagen]]-trained Icelandic woman, [[Thóra Thoroddsen]]')],'Þórarinn B. Þorláksson',None,' The file names no holder or medium, so the label gives none.',None),
('c',27,'View of Monaco near Nice (Partie di Monaco bei Nizza)','Partie di Monaco bei Nizza','Albert Zimmermann','Before 1888',1870,'Monaco','Oil on panel','52 × 40 cm','',PA,EU,'SS','Sublime',152,
 'An upright coastal landscape in strong sun: two tall dark cypresses beside an ivy-covered wall, surf breaking along a curving beach far below, pale cliffs and mountains behind under a deep blue sky, and a small woman with a basket on her head on a path at the lower right. Feel: bright, warm, Mediterranean.',
 'monaco, riviera, nice, coast, cypress, sea, beach, cliffs, mediterranean, landscape, albert zimmermann, german painting, 19th century',
 "Two tall cypresses stand beside an ivy-covered wall above a sunlit coast. Surf breaks along a curving beach below, and pale cliffs rise behind. A woman with a basket on her head walks down the path at the lower right. The panel is signed and titled on the back as a view of Monaco near Nice. Albert Zimmermann was a German painter.",
 [R('"Partie di Monaco bei Nizza", rückseitig alt betitelt und bezeichnet, signiert Albert Zimmermann xxx, Öl auf Holz, 52 x 40 cm'),R('deathyear=1888'),W('Albert Zimmermann','German painter')],None,None," The file's source is the Dorotheum auction house; no holder is known.",None),
('c',28,'The Bay of Monaco (La Baie de Monaco)','La Baie de Monaco','Claude Monet','1884',1884,'Monaco','Oil on canvas','60 × 73 cm','Nouveau Musée National de Monaco',PA,EU,'SS','Sublime',158,
 'A hazy seascape in broken strokes: a two-masted steam yacht at anchor on water streaked with pink, yellow and blue, and behind it a blue headland with buildings along its top fading into a pale sky. Signed at lower right. Feel: shimmering, soft, sunlit.',
 'monaco, bay of monaco, claude monet, impressionism, yacht, steam yacht, sea, headland, rock of monaco, riviera, seascape, 1884',
 "A two-masted steam yacht lies at anchor in water streaked with pink, yellow and blue. Behind it a headland with buildings along its top fades into haze. The painting is filed as an 1884 seascape and belongs to the Nouveau Musée National de Monaco. In December 1883 Monet and Renoir had left Paris for a short painting trip along the Riviera.",
 [R('[[Category:1884 seascapes by Claude Monet]]'),R('[[Category:Nouveau musée national de Monaco]]'),R('[[Category:Paintings of Monaco]]'),W('Claude Monet','In December 1883 Claude Monet and Auguste Renoir left Paris by train for a short painting trip to Italy, along the Italian Riviera and to Genoa')],None,None,' The title, medium and size are from the Wikidata record the file points to (Q96097589: La Baie de Monaco, oil paint, canvas, 60 by 73 cm, 1884, catalogue number 891b).',None),
('c',31,'Monte Carlo, View from the Casino Terrace toward Monaco','Monte Carlo, Blick von der Terrasse des Casinos auf Monaco','Franz Alt','22 June 1884',1884,'Monaco (Monte Carlo)','Watercolour on paper','17 × 27 cm','',DW,EU,'MG','Yearning',150,
 'A light watercolour of a stone terrace with a balustrade and flower urns leading toward palms and garden trees. A woman in a dark dress walks with a child, and beyond the gardens a town sits on a long rock above a blue sea. Feel: airy, elegant, sunlit.',
 'monaco, monte carlo, casino, terrace, balustrade, palms, garden, rock of monaco, sea, riviera, franz alt, watercolour, 1884',
 "A stone terrace with a balustrade and flower urns leads toward palms and garden trees. A woman in a dark dress walks with a child, and beyond the gardens the old town sits on its rock above the sea. Franz Alt signed and dated the watercolour at Monte Carlo on 22 June 1884. He was an Austrian painter, born in Vienna in 1821.",
 [R('Monte Carlo, Blick von der Terrasse des Casinos auf Monaco, signiert, betitelt und datiert Franz Alt Monte Carlo 22. Juni 1884, Aquarell auf Papier, 17 x 27 cm'),W('Franz Alt (painter)',"'''Franz Alt''' (16 August 1821 in [[Vienna]]"),W('Franz Alt (painter)','Austrian painter')],None,None," The file's source is the Dorotheum auction house; no holder is known.",None),
('c',34,'Frescoes in a Chapel of Savina Monastery','','','Undated',1565,'Montenegro (Herceg Novi)','Fresco','','Savina Monastery, Herceg Novi',PA,EU,'GD','Resolve',150,
 'A dark church wall painted with a row of standing saints in red, gold and white robes, each with a gold halo and a name lettered beside him, on a deep blue ground under a red border. Plaster has fallen away along the bottom, and the top of a red chair shows at the lower left. Feel: dim, solemn, worn.',
 'montenegro, herceg novi, savina monastery, fresco, wall painting, saints, halo, orthodox, serbian orthodox, church, chapel, bay of kotor',
 "Saints in bishops' and monks' robes stand in a row on a dark blue wall. Each has a gold halo and a name lettered beside him. Plaster has fallen away along the bottom. The photographer's caption places the frescoes in a chapel of Savina Monastery at Herceg Novi. It is a Serbian Orthodox monastery in Montenegro.",
 [R('Savina Monastery in Herceg Novi, Montenegro - frescoes in a chapel'),W('Savina Monastery (Montenegro)','Serbian Orthodox monastery in Herceg Novi, Montenegro')],'Savina Monastery (Montenegro)',by('Mercy (Wikimedia Commons)','CC BY-SA 3.0','wall painting')+BS,' The file gives no date for the frescoes.',None),
('c',35,'Petroglyph, Ometepe','','','Undated',500,'Nicaragua (Ometepe)','Carved rock','','',SC,IN,'GD','Dread',152,
 'A close view of a dark boulder cut with deep, smooth grooves: a figure with a fan of rays above its head, surrounded by coiling spirals and loops, lit hard from the side. Feel: bold, mysterious, ancient.',
 'nicaragua, ometepe, petroglyph, rock carving, spiral, figure, maderas, pre-columbian, archaeology, rock art, lake nicaragua',
 "Deep grooves cut into a dark boulder form a figure with a fan of rays above its head and coiling spirals around its body. The photographer's caption places it on Ometepe, an island in Nicaragua. Petroglyphs and stone idols survive on the northern slopes of the island's Maderas volcano. The oldest date from 300 BC.",
 [R('Petroglyphs, Ometepe island, Nicaragua'),W('Ometepe','[[petroglyphs]] and stone [[idolatry|idols]] on the northern slopes of the Maderas volcano. The oldest date from 300 BC.')],'Ometepe',by('Claude Humbert','CC BY 3.0','carving'),' The file gives no date for the carving.',SITE),
('c',37,'Petroglyphs at Maderas, Ometepe','','','Undated',500,'Nicaragua (Ometepe)','Carved rock','','',SC,IN,'GD','Yearning',148,
 'Three grey boulders lying on bare brown earth at the foot of a tree. Two are carved with shallow spirals: a triple whorl on the upper one, and looping lines and circles on the lower right one. Feel: quiet, earthy, old.',
 'nicaragua, ometepe, maderas, petroglyphs, rock carving, spirals, boulders, pre-columbian, archaeology, rock art',
 "Three grey boulders lie on bare earth under a tree. Two are carved with spirals, a triple whorl on one and looping lines and circles on the other. The photographer's caption places them at Maderas on Ometepe Island in Nicaragua. The first known people of the island spoke Macro-Chibchan languages.",
 [R('Petroglyph in Maderas - Ometepe Island - Nicaragua.'),W('Ometepe','The first known inhabitants were speakers of [[Macro-Chibchan languages]].')],'Ometepe',by('BluesyPete','CC BY-SA 3.0','carvings')+BS,' The file gives no date for the carvings.',SITE),
('c',39,'Canoe Prow in the Form of a Frigate Bird, Vao','','','Undated',1880,'Vanuatu (Vao)','Wood','80 × 13 × 16 cm','Muséum de Toulouse',SC,IN,'DB','Resolve',154,
 'Four views of one reddish-brown wooden carving standing upright against black: a long hooked beak curls over the top like a crest, and narrow slots and holes are cut through the tapering body. Feel: sleek, sharp, bird-like.',
 'vanuatu, vao, malakula, malekula, canoe prow, frigate bird, bird, wood carving, canoe, oceania, melanesia, museum de toulouse',
 "Four views of one reddish wooden carving stand against black. A long hooked beak curls over the top and narrow slots are cut through the body. The Toulouse museum's caption calls it a canoe prow in the shape of a frigate bird, from Vao Island. It was lashed to the front of a canoe and had a protective role. Vao is an islet off the north-eastern coast of Malakula.",
 [R('Pacific canoe prow. This bow is a frigate bird. It is secured with ligatures to the front of the canoe. It has a protective function.'),R("'''Size''' : 80 x 13 x 16 cm"),W('Vao (island)',"'''Vao''' is an islet off the north-eastern coast of [[Malakula]] in [[Vanuatu]]")],None,by('Didier Descouens','CC BY-SA 4.0','object')+BS,' The file gives no date for the prow.',None),
('c',40,'Decorated Basket (Kato), Tonga','','','18th century',1775,'Tonga','Basketry with beads','','National Museum of Scotland, Edinburgh',CO,IN,'MG','Yearning',150,
 'A flat rectangular basket woven in diagonal stripes of black and tan, dotted with rows of small white beads, resting on a clear stand in a museum case with a cord and a carved toggle below it. Feel: crisp, patterned, handmade.',
 'tonga, basket, kato, kato mosi kaka, weaving, basketry, beads, stripes, 18th century, polynesia, oceania, national museum of scotland',
 "A flat rectangular basket is woven in diagonal stripes of black and tan, dotted with rows of small white beads. It sits on a clear stand in a museum case. The file names it a decorated basket, or kato, from Tonga, made in the 18th century. It was photographed at the National Museum of Scotland in Edinburgh.",
 [R('Commons file: Decorated basket, kato, Tonga, 18th century.JPG'),R('Photographed at the National Museum of Scotland, Edinburgh.')],None,by('Alf van Beem','released to the public domain','object'),'',None),
('c',41,'Whale-Tooth Figure, Haʻapai','','','Undated',1800,'Tonga (Haʻapai)','Whale tooth','','Bishop Museum, Honolulu',SC,IN,'GD','Resolve',154,
 'A small standing female figure carved from glossy yellowed ivory against a dark blue ground: a large flat face with heavy brows, broad shoulders, arms held straight at the sides and short bent legs. Feel: compact, glowing, solemn.',
 "tonga, ha'apai, haapai, whale tooth, ivory, figure, deity, female figure, otua fefine, carving, polynesia, oceania, bishop museum",
 "A small standing woman is carved from yellowed whale tooth. She has a large flat face, heavy brows, broad shoulders and arms held straight at her sides. The file names it a deity figure from the Haʻapai island group of Tonga, in the Bishop Museum. No date is given.",
 [R("Deity, whale tooth, Ha'apai island group, Tonga, Bishop Museum, accession 1986.278.001")],None,by('Hiart','CC0','object'),' The file gives no date for the figure.',None),
('c',43,'Tapa Cloth, Tonga','','','19th century',1850,'Tonga','Barkcloth with pigment','',"Musée d'Aquitaine, Bordeaux",TX,IN,'MG','Resolve',152,
 'A very long sheet of pale barkcloth hung on an orange museum wall, printed in dark brown with wreaths, crossed leaves and other emblems in big square panels, and rows of triangles along both ends. Feel: stately, intricate, earthy.',
 'tonga, tapa, ngatu, barkcloth, bark cloth, textile, pattern, wreath, triangles, 19th century, polynesia, oceania, musee d aquitaine',
 "A long sheet of barkcloth hangs on a museum wall, printed in dark brown on a pale ground. Wreaths, crossed leaves and rows of triangles repeat in square panels. The photographer's caption gives it to the Tonga islands and the 19th century. In Tonga this cloth is called ngatu.",
 [R("Tapa, des îles Tonga, XIXe siècle, Musée d'Aquitaine"),W('Tapa cloth',"In Tonga, the same cloth is known as ''ngatu''")],None,by('Tylwyth Eldar','CC BY-SA 4.0','cloth')+BS,'',None),
('c',46,'Dance Ornament of Cone Shells, Kiribati','','','1891',1891,'Kiribati','Conus shell and pandanus leaf string','','Museum Fünf Kontinente, Munich',CO,IN,'MG','Sublime',150,
 'More than a dozen round white shell discs, each drilled with a spiral of tiny holes, hanging from a plaited ring of dry leaf fibre and mounted on a bright red board. Feel: crisp, bright, rhythmic.',
 'kiribati, gilbert islands, dance ornament, shell, conus, cone shell, pandanus, necklace, jewellery, dance, micronesia, oceania, munich',
 "More than a dozen white shell discs, each drilled with a spiral of small holes, hang from a plaited ring of leaf fibre. They are mounted on a red board. The file calls it a dance ornament of conus shell and pandanus leaf string from Kiribati, dated 1891. It was photographed in the Oceanic collection of the Munich museum of ethnology.",
 [R('Dance ornament of conus shell and pandanus leaf string, Kiribati, 1891.'),R('Exhibit in the Oceanic collection of the Staatlichen Museums für Völkerkunde München')],None,by('Daderot','released to the public domain','object'),' The file names the museum by its former name, the Staatliches Museum für Völkerkunde; the label uses its present name, as round twelve did.',None),
('c',47,"Man's Dance Mat (Kabae), Fanning Island",'','','Early 20th century',1910,'Kiribati (Fanning Island)','Plaited pandanus','','Honolulu Museum of Art',TX,IN,'MG','Yearning',148,
 'A finely plaited pale straw-coloured mat wrapped around a dark dress form like a skirt, with a fringe of cut strips running across the middle and a twisted brown cord tied at the waist, against a grey-blue wall. Feel: light, crisp, elegant.',
 'kiribati, fanning island, tabuaeran, dance mat, kabae, mat, pandanus, plaiting, weaving, dance, costume, micronesia, oceania, honolulu museum of art',
 "A finely plaited pale mat is wrapped around a dark dress form like a skirt. A fringe of cut strips runs across the middle, and a twisted brown cord ties it at the waist. The file names it a kabae, a man's dance mat, from Fanning Island in Kiribati. It dates it to the early 20th century and gives the material as plaited pandanus.",
 [R("''Kabae'' (man's dance mat) from Fanning Island, Kiribati, early 20th century, pandanus (Pandanus tectorius), plaiting, Honolulu Museum of Art accession 2013")],None,by('Hiart','CC0','object'),'',None),
('c',48,'Shark-Tooth Swords, Gilbert Islands','','','Before c. 1850',1840,'Kiribati','Wood, shark teeth and fibre','','Historiska museet, Lund',CO,IN,'BD','Dread',154,
 'Two long dark wooden weapons hanging on a pale wall, their edges lined with rows of small white shark teeth. The larger one has two curved side prongs, also edged with teeth, like a trident; the other is a single straight blade. Feel: spiky, fierce, lean.',
 'kiribati, gilbert islands, shark tooth, shark teeth, sword, weapon, trident, te unun, warrior, micronesia, oceania, lund',
 "Two long wooden weapons hang on a pale wall, their edges lined with rows of small shark teeth. The larger one has two curved side prongs that are edged with teeth as well. The file gives them to Kiribati and the Gilbert Islands and dates them before about 1850. They are in the collections of the Historiska museet in Lund.",
 [R('Commons file: Kiribati, isole gilbert, spade con denti di squalo, ante 1850 ca.jpg'),R('Collections of Historiska Museet, Lund')],None,by('Francesco Bini (Sailko)','CC BY-SA 4.0','objects')+BS,'',None),
('c',55,'Siapo Mamanu (Tapa Cloth), Samoa','','','1890s',1895,'Samoa','Barkcloth with pigment','137 × 127.5 cm','Museum of New Zealand Te Papa Tongarewa, Wellington',TX,IN,'MG','Sublime',156,
 'A square of cream barkcloth on black, ruled into a grid of small panels painted freehand in brown, black and yellow: leaf sprays and star shapes alternate with blocks of triangles, stripes and hatching, with a jagged border at top and bottom. Feel: lively, hand-drawn, warm.',
 'samoa, siapo, siapo mamanu, tapa, barkcloth, bark cloth, textile, pattern, freehand, grid, polynesia, oceania, te papa, 1890s',
 "A square of barkcloth is ruled into a grid of small panels painted in brown, black and yellow. Leaf sprays, stars and blocks of triangles and stripes alternate from square to square. Te Papa's record calls it a siapo mamanu and dates it to the 1890s. Siapo is the Samoan word for this cloth.",
 [R('|title = Siapo mamanu (tapa cloth)'),R('|pretty_display_date = 1890s'),R('|collection_display_name = Te Papa'),R('|height = 1370'),R('|width = 1275'),W('Tapa cloth',"In Samoa, it is called ''siapo''")],None,None,'',None),
('c',56,'Throwing Knife, Banda','','','Late 19th–early 20th century',1900,'Central African Republic','Iron and plant fibre','',"Musée d'art et d'archéologie du Périgord, Périgueux",CO,IN,'BD','Dread',152,
 'A flat grey iron blade on a dark red ground, branching into three pointed wings like a bent letter F, with a short grip at the bottom. Feel: sharp, angular, stark.',
 'central african republic, banda, throwing knife, throwing blade, iron, weapon, currency, blade, blacksmith, africa, perigord',
 "A flat iron blade branches into three pointed wings against a dark red ground. A short grip sits at the bottom. The museum's file calls it a ritual throwing blade of the Banda people, used as trade currency. It dates it to the end of the 19th century or the start of the 20th.",
 [R('ritual throwing blade, used as trade currency'),R('end of 19th century, beginning XXth'),R('ethnie Banda'),R('Iron and fibers')],None,by('Jebulon','CC0','object'),'',None),
('c',57,'Yangere Slit Drum','','','19th century',1850,'Central African Republic','Wood','80 × 231 cm','Musée du Louvre, Paris',SC,IN,'DB','Resolve',156,
 'A long, smooth brown wooden drum carved as a four-legged animal seen from the side: a deep wedge-shaped body on short legs, a tail swept up at the left end and a small horned head at the right, on a plinth in a grey gallery. Feel: sleek, heavy, calm.',
 'central african republic, yangere, slit drum, drum, wood, animal, buffalo, antelope, sculpture, musical instrument, africa, louvre, brazza',
 "A long wooden drum is carved as a four-legged animal. It has a deep wedge-shaped body, a tail swept up at one end and a horned head at the other. The file calls it a Yangere slit drum of the 19th century, probably from the Central African Republic. Pierre Savorgnan de Brazza gave it to the Trocadéro ethnography museum in 1896.",
 [R('Yangere slit drum. Wood, 19th century, Central African Republic (?).'),R("Gift of Pierre Savorgnan de Brazza to the Musée d'ethnographie du Trocadéro, 1896"),R('H. 80 cm (31 ¼ in.), W. 231 cm (7 ft. 7 in.)')],None,by('Marie-Lan Nguyen (Jastrow)','released to the public domain','object'),' The file puts a question mark after the Central African Republic; the note says probably.',None),
('c',58,'Knife, Adio or Makaraka','','','Late 19th century',1890,'South Sudan','Iron and wood','','',CO,IN,'BD','Resolve',150,
 'A dark iron knife standing upright on a black base against a pale wall: a broad leaf-shaped blade points downward from a waisted handle that flares into a wide flat disc at the top. Feel: poised, heavy, dark.',
 'south sudan, sudan, adio, makaraka, zande, knife, blade, iron, weapon, blacksmith, africa, 19th century',
 "A broad leaf-shaped iron blade points downward from a waisted handle that flares into a wide disc at the top. The photographer's caption gives it to the Adio or Makaraka people of Sudan and dates it to the late 19th century. The Adio live in what is now South Sudan. It was lent from a private collection to a Paris exhibition on African blacksmiths.",
 [R('Population Adio ou Makaraka'),R('Fin du 19e siècle'),R('Collection privée'),R("Objet présenté lors de l'exposition ''Frapper le fer. L'art des forgerons africains'' au musée du quai Branly Jacques Chirac."),W('Adio people','popplace = [[South Sudan]]')],None,by('Ji-Elle','CC BY-SA 4.0','object')+BS,' The caption says Sudan; the label gives South Sudan, where the article on the Adio people places them.',None),
('c',59,'Bongo Funerary Post','','','18th century',1750,'South Sudan','Wood and shells','','Musée du quai Branly, Paris',SC,IN,'GD','Dread',156,
 'The top of a weathered reddish wooden post against black: a round head with a long flat nose, small pale shell eyes and jutting ears, above a body covered in rows of raised bumps. Feel: gaunt, silent, eroded.',
 'south sudan, sudan, bongo, funerary post, grave post, figure, wood, sculpture, shells, africa, quai branly, 18th century',
 "A weathered wooden post ends in a round head with a long flat nose, small shell eyes and jutting ears. Rows of raised bumps run down the body below. The photographer's caption calls it a Bongo funerary post of the 18th century, of wood and shells. The Bongo are an ethnic group in South Sudan.",
 [R('Bongo : poteau funéraire. Soudan. 18e s. Bois, coquillages. Musée du quai Branly'),W('Bongo people (South Sudan)','Ethnic group in South Sudan')],None,by('Ji-Elle','CC BY-SA 3.0','object')+BS,' The caption says Sudan; the label gives South Sudan, where the article on the Bongo places them.',None),
('c',62,'Vaduz, from the Rhine Series','Rheinfolge, Vaduz','Johann Ludwig Bleuler','After 1829',1835,'Liechtenstein (Vaduz)','Gouache','','Liechtensteinisches Landesmuseum, Vaduz',DW,EU,'MG','Sublime',154,
 'A finely detailed valley view in a grey mount: a castle on a wooded bluff above a village at the left, a river winding through a wide green plain toward blue mountains under a soft yellow sky, and a wooden barn and fenced yard in the foreground. Feel: clear, serene, alpine.',
 'liechtenstein, vaduz, vaduz castle, rhine, valley, alps, castle, village, landscape, bleuler, gouache, rhine series, 19th century',
 "A castle stands on a wooded bluff above a village, with the Rhine winding through a wide green valley to distant mountains. A wooden barn and a fenced yard fill the foreground. The file calls it a gouache from Johann Ludwig Bleuler's Rhine series, showing Vaduz and its castle. It hangs in the treasure chamber of the Liechtenstein national museum in Vaduz.",
 [R('A gouache paintings by Johann Ludwig Bleuler from the Rhine voyage series showing Vaduz and its castle hanging in the Schatzkammer of the Liechtensteiner Landesmuseum in Vaduz')],None,None,' The photograph shows the sheet in its grey mount.',None),
('c',67,'Bahla Fort','','','12th–15th century',1350,'Oman (Bahla)','Mud brick','','',SC,NE,'RW','Sublime',156,
 'A pale plastered fort on a rocky outcrop under a deep blue sky: a tall round tower with rows of small windows rises over thick walls and a smaller tower, with an arched gateway and steps at the lower right. Feel: massive, sunbaked, clean.',
 'oman, bahla, bahla fort, fort, fortress, tower, mud brick, adobe, banu nebhan, nabhani, world heritage, architecture, arabia',
 "A round tower with rows of small windows rises over pale plastered walls on a rocky outcrop. An arched gateway with steps stands at the lower right. This is Bahla Fort in Oman. It is believed to have been built between the 12th and 15th centuries by the Banu Nebhan. Its bricks are of mud and straw, which erosion damaged until repairs began.",
 [R('Bahla Fort, Oman'),W('Bahla Fort','The fort is believed to have been built between the 12th and 15th century by the [[Nabhani dynasty|Banu Nebhan]] tribe'),W('Bahla Fort','As the fort was built with bricks made of mud and straw, erosion damaged the structure until rehabilitation efforts were launched.')],'Bahla Fort',by('Richard Mortel (Flickr)','CC BY 2.0','building'),'',SITE),
('c',69,'Tower of Jabrin Castle','','','Late 17th century',1685,'Oman (Jabrin)','','','',SC,NE,'RW','Resolve',152,
 'A view down onto a sand-coloured round tower with a crown of rounded battlements at the corner of a castle. Broad steps climb to its door past a parapet with small arched openings, and date palms fill the ground behind. Feel: warm, tidy, sunlit.',
 'oman, jabrin, jabreen, jabrin castle, castle, tower, battlements, steps, date palms, yaruba, architecture, arabia',
 "A round tower with a crown of rounded battlements stands at the corner of a sand-coloured castle. Steps climb to its door, and date palms fill the ground behind. The photograph was taken at Jabrin Castle in Oman. The castle was built by the Yaruba imam Bil'arab bin Sultan, who ruled from 1679 to 1692.",
 [R('Jabreen Castle (Oman)'),W('Jabrin',"The town is known for its large castle, which was built by the [[Yaruba dynasty]] Imam [[Bil'arab bin Sultan]], who ruled from 1679 to 1692")],'Jabrin',by('Tristan (Flickr)','CC BY 2.0','building'),' The date on the label is from the reign of the imam who built the castle.',SITE),
('c',74,'Door with a Carved Crocodile, Sakalava','','','19th century',1880,'Madagascar','Wood','109 × 44 × 14 cm','Muséum de Toulouse',SC,IN,'DB','Resolve',156,
 'A tall weathered plank door against black with a crocodile carved in high relief down its length: a body cut with a grid of scales, a long tail, and four legs spread flat ending in clawed toes. Feel: rugged, graphic, sun-bleached.',
 'madagascar, sakalava, door, crocodile, wood carving, relief, reptile, africa, museum de toulouse, world exhibition 1900',
 "A crocodile is carved in high relief down the length of a weathered plank door. Its body is cut with a grid of scales and its four legs are spread flat. The Toulouse museum's caption gives the door to the Sakalava people of Madagascar. Aristide Maria collected it in the last quarter of the 19th century. It was shown at the World Exhibition in Paris in 1900.",
 [R('Door with a carved crocodile. It was exhibited at the World Exhibition in Paris in 1900.'),R("'''Collector and collection''': Aristide Maria"),R("'''Date of collection''': the nineteenth century (4th Quarter)"),R('109x44x14')],None,by('Didier Descouens','CC BY-SA 4.0','object')+BS,'',None),
('c',75,'Funerary Post (Aloalo), Mahafaly','','','Early 20th century',1910,'Madagascar','Wood','186 × 20 × 16.5 cm','Musée du quai Branly, Paris',SC,IN,'GD','Resolve',156,
 'A tall, thin brown wooden post in a pale gallery: a slender nude woman with a round cap of hair stands on top, and the post below her is cut into openwork diamonds and notched bands. Feel: slender, poised, quiet.',
 'madagascar, mahafaly, aloalo, funerary post, grave post, figure, woman, wood, sculpture, tomb, africa, quai branly',
 "A slender nude woman with a round cap of hair stands on top of a tall post. The post below her is cut into openwork diamonds and bands. The museum's file calls it an aloalo, a funerary post of the Mahafaly people, from the early 20th century. Aloalo are set on the tombs of important people in south-western Madagascar.",
 [R("Funerary post (''aloalo'') of the Mahafaly people. From Madagascar."),R('{{Size|cm|height=186|width=20|depth=16.5}}'),R('precision1=century|adj1=early'),W('Aloalo','is placed on the tombs of important people in the south-western region of [[Madagascar]]')],None,by('Marie-Lan Nguyen','CC BY 4.0','object'),'',None),
('c',76,'Two Sakalava Funerary Posts','','','Late 17th–early 18th century',1700,'Madagascar','Wood, pigments and iron nails','','',SC,IN,'GD','Dread',156,
 'Two tall grey weathered wooden posts side by side in a brown gallery, each topped by a pair of standing nude figures, a man and a woman, with a vessel shape above their heads. A crocodile climbs the shaft of the right-hand post. Feel: gaunt, ancient, solemn.',
 'madagascar, sakalava, funerary posts, grave posts, couple, figures, crocodile, wood, sculpture, tomb, africa, quai branly, metropolitan museum',
 "Two tall grey posts stand side by side, each topped by a standing nude man and woman. A crocodile climbs the right-hand post. The photographer's caption calls them Sakalava funerary posts of the late 17th or early 18th century. The left one belongs to the Metropolitan Museum of Art and the right one to the Musée du quai Branly.",
 [R('Poteaux funéraires de style Sakalava'),R('fin 17è - début 18è siècle'),R('Bois, pigments, clous en fer'),R('conservé au Metropolitan Museum of Art à New-York'),R('conservée au musée du quai Branly')],None,by('dalbera (Flickr)','CC BY 2.0','objects'),' The photograph was taken in the exhibition Madagascar at the Musée du quai Branly; the two posts have different holders, so the label names none.',None),
('c',77,'Combs with Rooster Feathers, Chuuk','','','1883',1883,'Micronesia (Chuuk)','Wood, coconut, glass beads, spondylus discs and rooster feathers','','Museum Fünf Kontinente, Munich',CO,IN,'MG','Yearning',148,
 'Two narrow wooden combs standing upright in a bright red display case, each topped with a long curving plume of glossy black feathers and bound with beads and small shell discs; a beaded belt lies in front. Feel: jaunty, dark on red, festive.',
 'micronesia, chuuk, truk, caroline islands, comb, combs, feathers, rooster, beads, ornament, hair, oceania, munich, 1883',
 "Two wooden combs stand upright in a red display case, each topped with a long plume of black feathers. Beads and small shell discs are bound around their handles. The file lists wood, coconut, glass beads, spondylus discs and rooster feathers, and gives them to Truk, 1883. Truk is the earlier name of Chuuk.",
 [R('Combs made of wood, coconut, glass beads, spondylus disks, rooster feathers, Truk, 1883.'),W('Chuuk Lagoon',"'''Chuuk Lagoon''', previously '''Truk Atoll''', is an [[atoll]] in the central [[Pacific Ocean]]")],None,by('Daderot','released to the public domain','objects'),' The file names the museum by its former name, the Staatliches Museum für Völkerkunde; the label uses its present name, as round twelve did.',None),
('c',79,'Basalt Wall at Nan Madol','','','From c. 1180',1200,'Micronesia (Pohnpei)','Columnar basalt','','',SC,IN,'GD','Sublime',158,
 'The corner of a high dark wall built from long six-sided stone columns laid in alternating directions like stacked logs, rising out of grass beside palm trees, with a small person at its foot for scale. Feel: massive, strange, overgrown.',
 'micronesia, pohnpei, nan madol, basalt, columnar basalt, wall, megalithic, ruins, saudeleur, archaeology, world heritage, oceania',
 "The corner of a high wall is built from long basalt columns laid in alternating directions, like stacked logs. Palms and a grass path run beside it, and a person at its foot shows the scale. The wall is at Nan Madol on Pohnpei. The megalithic building there began between 1180 and 1200. Nan Madol was the capital of the Saudeleur dynasty until about 1628.",
 [R('Nan Madol megalithic site, Pohnpei (Federated States of Micronesia) 12'),W('Nan Madol','with construction of the distinctive [[megalith|megalithic architecture]] beginning 1180–1200 AD'),W('Nan Madol','Nan Madol was the capital of the [[Saudeleur dynasty]] until about 1628.')],'Nan Madol',by('Patrick Nunn','CC BY-SA 4.0','monument')+BS,'',SITE),
('c',82,'Mask (Tapuanu), Caroline Islands','','','Undated',1890,'Micronesia (Caroline Islands)','Breadfruit wood, lime and charcoal','','Bishop Museum, Honolulu',SC,IN,'GD','Dread',154,
 'A tall white mask that narrows to a pointed chin: thin slit eyes under long black brows, a long straight nose and a small mouth, with a black rim around the edge and a dark knob at the top left, hung in a museum case. Feel: pale, severe, ghostly.',
 'micronesia, caroline islands, mortlock islands, tapuanu, mask, white mask, breadfruit wood, lime, face, oceania, bishop museum',
 "A tall white face narrows to a pointed chin, with thin slit eyes, a long straight nose and a small mouth. Black paint marks the brows and rims the edge, and a dark knob sits at the top left. The file calls it a tapuanu mask from the Caroline Islands. It is carved from breadfruit wood and painted with white lime and black charcoal.",
 [R("Mask (''tapuanu''), Caroline Islands, breadfruit wood, white lime and black charcoal, Bishop Museum, accession 5620"),R('[[Category:Masks of the Federated States of Micronesia]]')],None,by('Hiart','CC0','object'),' The file gives no date; it says Caroline Islands and is filed on Commons under masks of the Federated States of Micronesia, which the label follows.',None),
('c',85,'Rock Paintings at Terkei, Ennedi','','','Undated',1000,'Chad (Ennedi)','Pigment on rock','','',PA,IN,'DB','Resolve',156,
 'The pale, pitted ceiling of a rock shelter painted with dozens of small red figures: animals at full gallop with riders streaming across the upper part, and smaller people and animals lower down near the shadowed floor. Feel: rushing, faded, ancient.',
 'chad, ennedi, terkei, rock art, rock painting, horses, riders, gallop, sahara, shelter, prehistoric, world heritage',
 "Red animals at full gallop, some with riders, race across the pale ceiling of a rock shelter. Smaller people and animals are painted lower down. The photographer's caption places the paintings at the Terkei shelter in the Ennedi, in Chad. The Ennedi is known for its large collection of rock art, most of it showing cattle.",
 [R('Felsbildzeichnungen im Ennedi, Abri de Terkei'),W('Ennedi Plateau','The Ennedi area is also known for its large collection of rock art depicting mainly cattle')],'Ennedi Plateau',by('Sven Oehm','CC BY-SA 4.0','rock painting')+BS,' The file gives no date for the paintings.',SITE),
('c',86,'The Mount Rich Petroglyphs, Grenada','','Thomas Huckerby','1921',1921,'Grenada','Photograph','','',PH,AM,'GD','Dread',148,
 'A grainy black-and-white book plate of a large boulder in undergrowth, its carved lines showing white: round faces, some with rayed headdresses and stick bodies, scattered across the rock. A printed heading reads Huckerby, Grenada Petroglyphs, Pl. V. Feel: eerie, rough, archival.',
 'grenada, mount rich, mt rich, petroglyphs, rock carving, faces, boulder, amerindian, carib stone, archaeology, huckerby, 1921, caribbean',
 "A large boulder in undergrowth is carved with round faces, some with rayed headdresses and stick bodies. The carved lines show white against the dark rock. It is plate V of Thomas Huckerby's Petroglyphs of Grenada, published in New York in 1921 by the Museum of the American Indian. The file names the main boulder at Mount Rich.",
 [R('Photograph of the main boulder at Mt. Rich Petroglyphs in Grenada, W.I.'),R("Huckerby, Thomas (1921), ''Petroglyphs of Grenada and a recently discovered petroglyph in St. Vincent'', Indian Notes and Monographs v.1(3), Heye Foundation, Museum of the American Indian, New York.")],None,None,'',None),
('c',90,'Dilukai, Palau','','','19th–early 20th century',1890,'Palau','Wood and paint','','The Metropolitan Museum of Art, New York',SC,IN,'GD','Resolve',156,
 'A weathered wooden figure of a woman seated facing front with her legs spread wide and her hands on her thighs, painted yellow and black, with a long face and white-rimmed eyes, mounted on a grey wall. Feel: frontal, stark, bold.',
 'palau, belau, dilukai, caroline islands, figure, woman, wood, sculpture, bai, gable figure, micronesia, oceania, metropolitan museum',
 "A wooden woman sits facing front with her legs spread wide and her hands on her thighs. Her body is painted yellow and black, and her long face has white-rimmed eyes. Dilukai are figures of young women carved over the doorways of chiefs' houses in Palau. The file dates this one to the 19th or early 20th century and places it in the Metropolitan Museum of Art.",
 [R('Dilukai from the Caroline Islands, Belau (Palau), 19th-early 20th century, Metropolitan Museum of Art, accession 1978.412.1558 a-d'),W('Dilukai',"are wooden figures of young women carved over the doorways of chiefs' houses (''bai'') in the [[Palau|Palauan archipelago]]")],'Dilukai',by('Wmpearl','released to the public domain','object'),'',None),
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
            src.append(f'From {wurl(e[1])} (fetched 16 Dec 2026):\n'+txt[max(0,k-300):k+len(sq(e[2]))+300]); ev.append(sq(e[2]))
    if len(note.split())>72: print('LONG',ref,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',ref,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',ref,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note+see,re.I): print('WORD',ref)
    w0={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else 'Full-Bleed Color','craftSpec':'','region':region,
       'medium':medium,'subjectShort':SUBJ.get(sj,sj),'emotionShort':emo,'macroRegion':mr,'macroMedium':mm,'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':museum,
       'iconicScore':score,'searchTags':(f"{tags}, {t.lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries14','mgHint':MG[mm] if not mg else mg,'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    w0.update(w); w=w0
    if crop: w['crop']=crop
    if dims: w['dimensions']=dims
    if torig and torig!=t: w['titleOriginal']=torig
    w['auditNote']=("Top-up round (round fourteen), 16 Dec 2026: chosen by eye for a country the site held one to three artworks from. Label details from "+how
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
    with open('/home/claude/vis/desc/countries14.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
