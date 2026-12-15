# One work for every nation, round eleven (15 Dec 2026): the first batch for the 39 countries the site had nothing from.
# Pools: Rijksmuseum photographs and postcards (rk), Cleveland (cma), Chicago (aic), the Met (met) and Wikimedia Commons (c:
# paintings by makers who lived in the country, antiquities by findspot, rock art, objects in museums photographed under a free licence).
# I holds the picks. Each note's evidence is a list of exact strings: R(...) lines come from the holder's record or the Commons
# file page, W(article, string) from a fetched Wikipedia article (or another fetched page saved in WORK/wk). The build writes
# w/src/<VAULT-id>.txt with the record and the passage around each string, and w/notes/m.json for tools/notes/apply.py.
import json,re,sys,os,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
WORK='/home/claude/cr11'; IMG=WORK+'/im'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sq=lambda t: re.sub(r'\s+',' ',t).strip()
PA,PH,CO,SC,TX,DW,PR='Painting','Photograph & Film','Craft & Object','Sculpture & Metalwork','Diagram, Cyanotype & Textile','Drawing & Watercolour','Print & Woodcut'
EU,AM,IN,NE,EA='Europe','Americas','Africa, Oceania & Indigenous Americas','Near East & South Asia','East & Inner Asia'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','BD':'Blades & Duels'}
WIKI={'hll_Nigg':'https://historisches-lexikon.li/Nigg,_Ferdinand_(1865%E2%80%931949)','ca_Sant Roma de les Bons':'https://ca.wikipedia.org/wiki/Sant_Rom%C3%A0_de_les_Bons'}
def wurl(n): return WIKI.get(n) or 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(n.replace(' ','_'))
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{WORK}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
def W(n,t): return ('W',n,t)
def R(t): return ('R',t)
picks=json.load(open(WORK+'/picks.json')); ii=json.load(open(WORK+'/ii.json'))
rkrec={}
for v in json.load(open(WORK+'/rk.json')).values():
    for r in v: rkrec[r['id']]=r
rkcrop=json.load(open(WORK+'/rkcrop.json')); rkinfo=json.load(open(WORK+'/rkinfo.json'))
sys.path.insert(0,WORK); import lic
LAM='G.R. Lambert & Co.'
BRU='Agostino Brunias'
SG='Singapore'; TWY='Twyfelfontein, Kunene Region, Namibia'; KEW='Marianne North Gallery, Royal Botanic Gardens, Kew'; YC='Yale Center for British Art, New Haven'
def by(who,lic_,thing='work'): return f'The {thing} is in the public domain; the photograph is by {who}, {lic_} (Wikimedia Commons). Free to use with credit.'
# kind, ref, title, titleOriginal, artist, dateLabel, year, region, medium, dims, museum, macroMedium, macroRegion, subject, mood, score, see, tags, note, evidence, noteSource article (or None = holder), rights (or None), extra audit
I=[
('rk','200324246','View over the Singapore River',"Gezicht over de Singapore River",'','1860–1900',1880,SG,'Albumen print','22.2 × 31.5 cm','',PH,EA,'SS','Yearning',152,
 'A sepia view down a river crowded with moored boats, with tiled-roof shophouses along the far bank and tall white buildings on the right. Covered barges fill the near corner. Feel: hazy, busy, still.',
 'singapore river, boat quay, boats, barges, shophouses, harbour, 19th century photograph, straits settlements, sepia',
 "Boats crowd a river lined with shophouses, and covered barges are moored in the foreground. The Rijksmuseum's title says this is the Singapore River. It dates the albumen print between 1860 and 1900 and names no photographer. Traffic on the river was heavy from 1819, as the town and its trade grew.",
 [R('Title: Gezicht over de Singapore River.'),R('Date: 1860 - 1900.'),W('Singapore River','From 1819, there was heavy traffic on the Singapore River due to rapid [[urbanization]] and expanding [[trade]].')],None,None,''),
('rk','200324480',"Johnston's Pier at Collyer Quay, Singapore","Gezicht op Johnsten's Pier aan Collyer Quay in Singapore",'','1860–1900',1880,SG,'Albumen print','23.5 × 31.5 cm','',PH,EA,'SS','Yearning',153,
 'A sepia waterfront: a sailing boat moored at a stone quay with chained bollards, arcaded buildings and a gas lamp on the left, and a long covered pier running out across the water. A man carries baskets on a shoulder pole. Feel: bright, salty, unhurried.',
 "johnston's pier, collyer quay, singapore, harbour, quay, boat, waterfront, 19th century photograph, straits settlements, sepia",
 "A boat is moored at a stone quay, and a long covered pier runs out into the harbour behind it. A man walks past with baskets on a shoulder pole. The Rijksmuseum's title names the pier as Johnston's Pier at Collyer Quay. The pier opened in 1856 and closed in 1933. It has since been demolished.",
 [R("Title: Gezicht op Johnsten's Pier aan Collyer Quay in Singapore."),W("Johnston's Pier",'| opened = {{Start date and age|df=y|1856|3|13}} | closed = {{End date and age|df=y|1933|6|3}} | listed = Demolished')],None,None,''),
('rk','200324481','Havelock Road in Singapore','','','1860–1900',1880,SG,'Albumen print','22.2 × 31.5 cm','',PH,EA,'MG','Yearning',151,
 'A wide dirt street between two-storey shophouses with shuttered windows and awnings. Carts, rickshaws and walkers are blurred by the long exposure; a man in the middle carries two buckets. White lettering at the bottom reads Havelock Road. Feel: dusty, everyday, ghostly.',
 'havelock road, singapore, street, shophouses, rickshaw, carts, 19th century photograph, straits settlements, sepia',
 "A wide street runs between two-storey shophouses. Carts and walkers are blurred by the long exposure, and a man in the middle carries two buckets. The caption in the negative reads Havelock Road. The Rijksmuseum's record notes a retouch at the bottom centre, where a person may once have stood. It dates the print between 1860 and 1900.",
 [R('Title: Havelock Road in Singapore.'),R('Middenonder in het beeld is een retouche aangebracht. Mogelijk stond hier een mens afgebeeld.'),R('Date: 1860 - 1900.')],None,None," The record's size line gives the print as upright (height 315, width 222 mm); the picture is a landscape, so the two are given the other way round."),
('rk','200324483','Street in Singapore with Mosques and Chinese Temples','Straat in Singapore met moskeeën en Chinese tempels',LAM,'1867–c. 1900',1885,SG,'Albumen print','23.5 × 31.5 cm','',PH,EA,'GD','Yearning',153,
 'A sepia street scene: on the right a mosque gate with two tall tiered towers, next to low houses with curved Chinese roofs; rickshaws and a carriage wait in the dirt road. Feel: quiet, ornate, sunlit.',
 'singapore, mosque, minaret, chinese temple, street, rickshaw, lambert, 19th century photograph, straits settlements, sepia',
 "A mosque gate with two tiered towers stands beside houses with curved Chinese roofs. Rickshaws and a carriage wait in the road. The caption in the negative reads Mohamedan & Chinese Temples. The Rijksmuseum credits the Lambert studio of Singapore, whose name is on the print. It dates the photograph between 1867 and about 1900.",
 [R('Title: Straat in Singapore met moskeeën en Chinese tempels.'),R('Maker: G.R. Lambert & Co. (mentioned on object).'),R('Date: 1867 - ca. 1900.')],None,None,''),
('rk','200324484','Chinese Houses in Singapore','Chinese woningen in Singapore','','1860–1900',1880,SG,'Albumen print','23.5 × 31.5 cm','',PH,EA,'MG','Yearning',153,
 'The front of a two-storey Chinese shophouse row covered in carved and painted ornament, with shuttered arched windows above, lanterns at the doors and a canvas awning with Chinese characters over a shop. Feel: ornate, frontal, still.',
 'singapore, chinese houses, shophouse, facade, ornament, lanterns, architecture, 19th century photograph, straits settlements, sepia',
 "The front of a two-storey row of houses is covered in carved and painted ornament. Lanterns hang at the doors, and a shop awning carries Chinese characters. A figure sits on the step at the far left. The Rijksmuseum titles the albumen print Chinese houses in Singapore and dates it between 1860 and 1900.",
 [R('Title: Chinese woningen in Singapore.'),R('Date: 1860 - 1900.'),R('albuminedruk')],None,None,''),
('rk','200335411','An Indian Nanny with a Pram and Baby, Singapore','Portret van een Indiase kinderjuffrouw met kinderwagen en baby te Singapore',LAM,'1867–1880',1873,SG,'Albumen print','8.5 × 5.2 cm','',PH,EA,'MG','Yearning',152,
 'A studio portrait: a woman wrapped in a white shawl stands with one hand on a pram where a baby in a bonnet lies on pillows; patterned floor, plain backdrop. Feel: formal, steady, tender.',
 'singapore, nanny, ayah, amah, pram, baby, studio portrait, carte de visite, lambert, indian, madras, 19th century photograph',
 "A woman in a white shawl stands with her hand on a pram, where a baby lies on pillows. It is a small studio portrait from an album. A handwritten German caption calls her a nanny from Madras, in Singapore. The Rijksmuseum credits the Lambert studio of Singapore. It dates the print between 1867 and 1880.",
 [R('Title: Portret van een Indiase kinderjuffrouw met kinderwagen en baby te Singapore.'),R('annotation: ‘1 Madras Kindermädchen/ Singapore’'),R('Deze foto maakt deel uit van een album.'),R('Date: 1867 - 1880.')],None,None,''),
('rk','200335412','A Bengali Soldier, Singapore','Portret van een Bengalese soldaat te Singapore',LAM,'1867–1880',1873,SG,'Albumen print','8.5 × 5.2 cm','',PH,EA,'RW','Resolve',151,
 'A studio portrait of a bearded man in a turban, white jacket and loose trousers, a sash across his chest and a cane under his arm, resting one hand on a cloth-covered table. Feel: proud, posed, steady.',
 'singapore, soldier, bengali, turban, studio portrait, carte de visite, lambert, 19th century photograph, sepoy',
 "A bearded man in a turban stands with a sash across his chest and a cane under his arm. One hand rests on a cloth-covered table. The Rijksmuseum titles the portrait a Bengali soldier in Singapore. The back of the card is printed with the name of the Lambert studio. The museum dates the print between 1867 and 1880.",
 [R('Title: Portret van een Bengalese soldaat te Singapore.'),R('opschrift, verso, gedrukt: ‘G.R. Lambert & Co./ Photographers/ Singapore’'),R('Date: 1867 - 1880.')],None,None,''),
('rk','200335426','A Poultry Seller, Singapore','Kippenboer te Singapore','','1850–1880',1870,SG,'Albumen print','8.5 × 5.2 cm','',PH,EA,'MG','Resolve',151,
 'A thin, bare-chested man stands on grass with a pole across his shoulders, a large open-weave basket of chickens hanging from each end. Feel: lean, direct, weathered.',
 'singapore, poultry seller, chicken seller, hawker, baskets, shoulder pole, carte de visite, 19th century photograph, chinese',
 "A bare-chested man carries a pole across his shoulders, with a large open-weave basket hanging from each end. A handwritten German caption calls him a Chinese chicken seller in Singapore. The photograph comes from an album. The Rijksmuseum dates it between 1850 and 1880 and names no photographer.",
 [R('Title: Kippenboer te Singapore.'),R('annotation: ‘1 Chin. Hühnerverkaufer, Singapore’'),R('Deze foto maakt deel uit van een album.'),R('Date: 1850 - 1880.')],None,None,''),
('rk','200335431','A Dancer, Singapore','Portret van een danseres te Singapore','','1850–1880',1870,SG,'Albumen print','8.5 × 5.2 cm','',PH,EA,'GD','Sublime',153,
 'A studio portrait of a dancer seated on the floor in a tall pointed crown, a jewelled costume with upturned shoulder pieces, and long curved finger extensions. Feel: glittering, poised, formal.',
 'singapore, dancer, crown, costume, finger nails, studio portrait, carte de visite, 19th century photograph, dance',
 "A dancer sits on the floor in a tall pointed crown and a costume with upturned shoulder pieces. Long curved extensions cover the fingertips. The Rijksmuseum titles the portrait a dancer in Singapore. A handwritten German caption on the album page calls her a Hindu dancer. The museum dates the print between 1850 and 1880.",
 [R('Title: Portret van een danseres te Singapore.'),R('annotation: ‘1 Hindoo Tanzerin/ Singapore’'),R('Date: 1850 - 1880.')],None,None," The album caption's \"Hindoo\" is the collector's word; the crown and finger extensions look like Thai or Malay court dance dress, which the note does not claim."),
('rk','200888894','Bellaire Dance, Dominica','Bellaire Dance, Dominica B.W.I.','','c. 1906–c. 1913',1910,'Dominica','Postcard','9 × 14 cm','',PH,AM,'MG','Sublime',152,
 'A black-and-white postcard: a crowd in a yard watches a man in white and a woman swinging her wide skirt dance facing each other, while a seated man plays a drum laid on its side. Feel: lively, rhythmic, communal.',
 'dominica, bele, belaire, bellaire dance, dance, drum, caribbean, west indies, postcard, creole, music',
 "A man in white and a woman swinging her skirt dance facing each other in a yard. A seated man plays a drum, and a crowd stands round them. The printed caption reads Bellaire Dance, Dominica. The bélé, which the French called Belaire, is a folk dance and drum music of Dominica and nearby islands. The Rijksmuseum dates the postcard between about 1906 and 1913.",
 [R('Title: Bellaire Dance, Dominica B.W.I..'),R('Date: ca. 1906 - ca. 1913.'),W('Bélé',"The '''bélé''' is a [[folk dance]], drum and [[folk music|music]] from [[Dominica]]"),W('Bélé','The French named the dance "Belaire," or good air, which shortened to bélé.')],None,None," Wikipedia marks its line on the name Belaire as needing a citation."),
('rk','200889543','A Street Scene at Vieux Fort, St. Lucia','A street scene at Vieuxfort, St. Lucia','','c. 1900–c. 1906',1903,'Saint Lucia','Postcard','9 × 14 cm','',PH,AM,'MG','Yearning',153,
 'A sepia postcard: four women in long dresses and tied headwraps walk arm in arm down a road between rows of small shingled wooden houses. One holds her hat against the wind. Feel: warm, sociable, breezy.',
 'saint lucia, st lucia, vieux fort, street, women, headwrap, madras, caribbean, west indies, postcard, creole dress',
 "Four women in long dresses and headwraps walk down a road between small shingled houses. One holds on to her wide hat. The printed caption places the street in Vieux Fort, a town near the southern tip of Saint Lucia. In the 18th and 19th centuries the town was a centre of the island's sugar industry. The Rijksmuseum dates the postcard between about 1900 and 1906.",
 [R('Title: A street scene at Vieuxfort, St. Lucia.'),R('Date: ca. 1900 - ca. 1906.'),W('Vieux Fort',"'''Vieux Fort''' is a town located near the southernmost point of [[Saint Lucia]]"),W('Vieux Fort','In the 18th and 19th centuries it was an important centre of the [[sugar industry]] in Saint Lucia')],None,None,''),
('rk','200889438','Canoes Racing in Castries Harbour, St. Lucia','','','c. 1906–c. 1930',1915,'Saint Lucia','Postcard, halftone with colour lithography','9 × 14 cm','',PH,AM,'SS','Yearning',150,
 'A hand-coloured postcard: small rowing boats and canoes scattered across a calm green harbour, below a wooded hill with a large house on top and a red building at the shore. Feel: calm, bright, leisurely.',
 'saint lucia, st lucia, castries, harbour, canoes, boat race, regatta, caribbean, west indies, postcard, colour',
 "Small boats and canoes are spread across a calm harbour below a wooded hill. A large house stands on the hilltop. The printed caption says canoes are racing in Castries Harbour. Castries is the capital of Saint Lucia. The Rijksmuseum's record describes a halftone printed with colour lithography and dates the card between about 1906 and 1930.",
 [R('Title: Canoes Racing in Castries Harbour, St. Lucia.'),R('sleutel in autotypie met kleurenlithografie'),R('Date: ca. 1906 - ca. 1930.'),W('Castries',"is the [[capital city|capital]] and largest city of [[Saint Lucia]]")],None,None,''),
('rk','200889043','Cutting Canes, Grenada','Cutting canes, Grenada','','c. 1906–1959',1910,'Grenada','Postcard','9 × 14 cm','',PH,AM,'MG','Resolve',150,
 'A sepia postcard: two men, a woman and children stand beside a donkey harnessed to a two-wheeled cart piled with cut sugar cane, in front of tall cane and wooded hills. Feel: hot, hardworking, still.',
 'grenada, sugar cane, cane cutting, donkey cart, harvest, plantation, caribbean, west indies, postcard',
 "A donkey stands harnessed to a two-wheeled cart piled with cut sugar cane. Two men, a woman and children pose beside it in front of the standing crop. The printed caption reads Cutting Canes, Grenada. The Rijksmuseum names no photographer and dates the postcard loosely, between about 1906 and 1959. It is 9 by 14 cm.",
 [R('Title: Cutting canes, Grenada.'),R('Date: ca. 1906 - 1959.'),R('height 90 mm x width 140 mm')],None,None," The holder's date is loose (about 1906 to 1959); the dress and the printing look like the earlier end, which is a guess, and the timeline year follows it. Flagged to Paul."),
('cma','2010.208','Beaded Figure, Lesotho','Figure (kgöngwana-tshingwana/Ngwana sehô)','Southern Sotho-style maker','1800s–1900s',1890,'Lesotho','Wood, glass beads, cloth, thread, and copper alloy','Overall: 25.4 cm (10 in.)','',SC,IN,'MG','Yearning',153,
 'A small cone-shaped figure covered in beadwork: white bands and triangles of green, orange and dark red, topped by a round metal disc for a face ringed with white beads. Feel: bright, compact, patterned.',
 'lesotho, sotho, basotho, beadwork, figure, doll, fertility figure, child figure, southern africa, beads, triangles',
 "A cone-shaped figure is covered in bands of white beads and triangles of green, orange and dark red. A round metal disc ringed with beads serves as its face. Cleveland's record says a man carved the wooden core and a woman covered it with cloth and beads. It links such figures to fertility in Sotho communities. The figure is 25.4 cm high.",
 [R('A man carved the wooden core, while a woman covered it with fabric and beads.'),R('were linked to fertility in Sotho communities.'),R("the round metal disc that functions as the figure's face"),R('Measurements: Overall: 25.4 cm (10 in.).')],None,None,''),
('cma','2010.202','Snuff Container, Lesotho','Snuff Container','South Sotho maker','1800s–1900s',1890,'Lesotho','Horn and wood','Overall: 10.3 x 4 x 3.5 cm (4 1/16 x 1 9/16 x 1 3/8 in.)','',SC,IN,'MG','Resolve',151,
 'A small dark horn vessel shaped as a standing figure: a flaring body, two rounded forms at the chest, a long neck and a small head with round ears, polished nearly black. Feel: sleek, dark, compact.',
 'lesotho, sotho, basotho, snuff container, snuff bottle, horn, figure, southern africa, tobacco, vessel',
 "A small dark vessel takes the form of a standing woman with her hands held to her chest. Cleveland's record says it was carved from cattle horn and held snuff. The shape follows the curve of the horn. The record gives it to a South Sotho maker in Lesotho. It is 10.3 cm high.",
 [R('This snuff container in the form of a human (female) figure was carved from cattle horn. The form of the image follows the curve of the horn, with arms and hands held to the chest.'),R('Culture: Africa, Southern Africa, Lesotho, South Sotho maker.'),R('Measurements: Overall: 10.3 x 4 x 3.5 cm')],None,None,''),
('cma','2010.203','Club (Knobkerrie), Eswatini','Club (Knobkerrie)','Swazi-style maker','1800s–1900s',1890,'Eswatini','Wood','Overall: 66 cm (26 in.)','',SC,IN,'BD','Resolve',150,
 'A slender wooden club standing upright against a pale ground: a long plain shaft topped by a head carved as a tight ridged whorl with a flat knob on each side. Feel: spare, elegant, hard.',
 'eswatini, swaziland, swazi, knobkerrie, club, weapon, wood carving, regalia, southern africa',
 "A long plain shaft ends in a head carved as a tight whorl with a ridge round the middle. Cleveland's record calls such short sticks knobkerries, historically used for hunting and fighting. It says many were rarely if ever used as weapons and served as display items or regalia. The record gives this one to a Swazi-style maker in the Kingdom of Eswatini.",
 [R('Relatively short sticks historically used for hunting and fighting are customarily called knobkerries.'),R('many of these precious objects were rarely if ever used as such.'),R('they instead functioned as ceremonial display items or regalia'),R('Culture: Africa, Southern Africa, Kingdom of Eswatini, Swazi-style maker.'),R('Type: Arms and Armor.')],None,None,''),
('aic','271708','Headrest (Isicamelo), Eswatini','Headrest (Isicamelo)','Swazi maker','19th century',1850,'Eswatini','Wood and pokerwork','20.4 × 62.3 × 12.7 cm (8 × 24 1/2 × 5 in.)','',SC,IN,'MG','Resolve',151,
 'A long, low wooden headrest: a gently curved bar resting on two wide fluted legs that flare out at the ends, with a small lug hanging from the middle. Feel: low, smooth, sturdy.',
 'eswatini, swaziland, swazi, headrest, isicamelo, wood carving, pokerwork, furniture, southern africa',
 "A long curved bar rests on two wide fluted legs, with a small lug at the centre. The Art Institute of Chicago calls it a headrest, isicamelo, by a Swazi maker in Eswatini, and dates it to the 19th century. It is wood decorated with pokerwork, and 62.3 cm long. The museum bought it through its African Decorative Arts Fund.",
 [R('Title: Headrest (Isicamelo).'),R('Maker: Swazi Eswatini.'),R('Date: 19th century.'),R('Medium: Wood and pokerwork.'),R('Dimensions: 20.4 × 62.3 × 12.7 cm'),R('Credit line: African Decorative Arts Fund.')],None,None,''),
('aic','79037','View on the River Roseau, Dominica','',BRU,'1770–80',1775,'Dominica','Oil on canvas','84.1 × 158 cm (33 1/8 × 62 3/16 in.)','',PA,AM,'MG','Sublime',157,
 'A wide green valley with a river running through it under a tall sky of pink-edged clouds. Small figures bathe, wash clothes and talk along the bank, with huts, forest and blue peaks behind. Feel: wide, lush, calm.',
 'brunias, dominica, roseau river, landscape, river, washing, caribbean, west indies, 18th century, colonial',
 "A river runs through a wide green valley on Dominica. Along the bank, small figures bathe, wash linens, talk and sell produce. Agostino Brunias was born in Rome and settled on the island. The Art Institute of Chicago says he painted such scenes for planters and for audiences abroad, and left out the conditions of slavery. He died on Dominica in 1796.",
 [R('In this expansive view of Dominica, people along the riverbank bathe, wash linens, converse, and sell produce.'),R('The Italian-born artist Agostino Brunias settled on the island, painting scenes of Caribbean life for his planter-class patrons as well as white audiences abroad. Eliding the brutal conditions of slavery'),W(BRU,'Brunias was born in [[Rome]]'),W(BRU,'Brunias spent most of his West Indian career on the island of [[Dominica]], where he would die in 1796.')],None,None,''),
('met','501419','Aje (Drum), Marshall Islands','Aje','','late 19th century',1875,'Marshall Islands','Wood, cord, skin','L. 67.3 (26-1/2 in.), Diam. base 20.3 cm (8 in.) and 22.9 cm (9 in.)','',CO,IN,'MG','Resolve',148,
 'An hourglass-shaped wooden drum standing upright, reddish brown, with a pale skin stretched over the top and torn at the edge. Feel: plain, worn, warm.',
 'marshall islands, micronesia, aje, drum, hourglass drum, musical instrument, pacific, oceania',
 "A wooden drum shaped like an hourglass stands upright, with a skin stretched over the top. The Met's record calls it an aje, from the Marshall Islands, and dates it to the late 19th century. It is wood, cord and skin, 67.3 cm long. It reached the Met in 1889 with the Crosby Brown Collection of Musical Instruments.",
 [R('Title: Aje.'),R('Culture: Micronesian (Marshall Islands).'),R('Date: late 19th century.'),R('Medium: Wood, cord, skin.'),R('Credit line: The Crosby Brown Collection of Musical Instruments, 1889.')],None,None,''),
('c',0,'Free West Indian Dominicans','',BRU,'c. 1770',1770,'Dominica','Oil on canvas','31.8 × 24.8 cm',YC,PA,AM,'MG','Sublime',158,
 'A man in a yellow striped coat, red breeches and a white headwrap stands with a cane beside two women in white dresses, one in a wide grey hat, under palms. Feel: elegant, poised, sunlit.',
 'brunias, dominica, free people of colour, caribbean, west indies, 18th century, dress, headwrap, creole, colonial',
 "A man in a striped coat and red breeches stands with a cane beside two women in white dresses. One woman wears a wide hat over her headwrap. The title calls them free West Indian Dominicans. Agostino Brunias came to the West Indies in the employ of Sir William Young. He settled in Roseau, Dominica's capital.",
 [R('title = Free West Indian Dominicans (Former title: Free Natives of Dominica)'),W(BRU,'under the employ of [[Sir William Young, 1st Baronet|Sir William Young]]'),W(BRU,"Following Sir William Young, Brunias settled in Dominica's capital, [[Roseau]].")],BRU,None,''),
('c',1,'Linen Market, Dominica','',BRU,'c. 1780',1780,'Dominica','Oil on canvas','49.8 × 68.6 cm',YC,PA,AM,'MG','Sublime',159,
 'A crowded seaside market: women in white dresses and bright headwraps sell cloth and fruit, a couple stroll under red and blue parasols, with wooden buildings and ships behind. Feel: busy, bright, sociable.',
 'brunias, dominica, linen market, market, caribbean, west indies, 18th century, headwrap, parasol, creole, colonial',
 "A crowd fills a market by the sea. Women in headwraps sell cloth and produce from the ground, and a woman in white walks under a red parasol. The title places the linen market on Dominica. Agostino Brunias spent most of his West Indian career on the island. Historians disagree about his pictures, and some say they romanticised the harshness of plantation life.",
 [R('title = Linen Market, Dominica'),W(BRU,'Brunias spent most of his West Indian career on the island of [[Dominica]]'),W(BRU,'while others claimed it romanticised the harshness of plantation life')],BRU,None,''),
('c',2,'Market Day, Roseau, Dominica','',BRU,'c. 1780',1780,'Dominica','Oil on canvas','35.6 × 46.4 cm',YC,PA,AM,'MG','Sublime',158,
 "Under a patched awning a seated woman in a striped jacket and white turban talks with a cloth seller, while a woman in white with a red scarf and feathered headwrap walks past on a man's arm; houses and palms behind. Feel: lively, elegant, warm.",
 'brunias, dominica, roseau, market day, market, caribbean, west indies, 18th century, headwrap, creole, colonial',
 "Under an awning, a seated woman in a white turban talks with a cloth seller. A woman in a feathered headwrap walks past on a man's arm, and a child sits on a box with a small drum. The title sets the scene on market day in Roseau, the capital of Dominica. Agostino Brunias settled in the town. The canvas is 35.6 by 46.4 cm.",
 [R('title = Market Day, Roseau, Dominica'),R('pretty_dimensions = w464 x h356 cm'),W(BRU,"Following Sir William Young, Brunias settled in Dominica's capital, [[Roseau]].")],BRU,None,''),
('c',5,'Sir William Young Conducting a Treaty with the Black Caribs on the Island of St Vincent, 1773','',BRU,'c. 1773',1773,'Saint Vincent and the Grenadines','Oil on canvas','56 × 61 cm','',PA,AM,'RW','Resolve',158,
 'Under a tent on the right, British officers in red coats sit and stand around a table as one reads from a paper; facing them stands a group of Carib men in loincloths and red headwraps, their muskets laid on the ground. Feel: tense, formal, historic.',
 'brunias, saint vincent, st vincent, black caribs, garifuna, chatoyer, treaty, 1773, first carib war, william young, caribbean, colonial',
 "British officers in red coats gather at a tent while one reads from a paper. A group of Black Carib men stands facing them, with muskets laid on the ground between. The title names the treaty of 1773 on Saint Vincent. The First Carib War, led by Joseph Chatoyer, forced the British to sign it. Agostino Brunias worked for Sir William Young, the man named in the title.",
 [R('title = Sir William Young Conducting a Treaty with the Black Caribs on the Island of St Vincent, 1773'),W('Joseph Chatoyer','Led by Chatoyer, the [[First Carib War]] forced the British to sign a treaty with them in 1773.'),W(BRU,'under the employ of [[Sir William Young, 1st Baronet|Sir William Young]]')],'Joseph Chatoyer',None," No holder on record: the photograph is from a 2024 Sotheby's sale, as the Commons page says."),
('c',6,'The Black Caribs of Saint Vincent','Les Caraïbes noirs de Saint-Vincent',BRU,'Late 18th century',1780,'Saint Vincent and the Grenadines','','',"Musée d'Aquitaine, Bordeaux",PA,AM,'MG','Resolve',155,
 'Two people stand in a forest clearing: a woman in a red skirt and headwrap with a white sash, and a man in a red cap and shoulder cloth; a third figure crouches with a wooden frame of goods. Palms rise behind. Feel: shaded, warm, watchful.',
 'brunias, saint vincent, st vincent, black caribs, garifuna, caribbean, west indies, 18th century, colonial',
 "A woman in a red skirt and a man in a red cap stand in a forest clearing. A third figure crouches beside a wooden frame for carrying goods. The Musée d'Aquitaine holds the painting as the Black Caribs of Saint Vincent, from the late 18th century. The Garifuna of Saint Vincent were long known to outsiders by that name.",
 [R("Les Caraïbes noirs de Saint-Vincent par Augustin Brunias, fin XVIIIe siècle. Musée d'Aquitaine"),W('Garifuna',"The Garifuna were historically known by the exonyms ''Caribs'', ''Black Caribs'', and ''Island Caribs''.")],None,by('Tylwyth Eldar','CC BY-SA 4.0','painting')," The medium is not on the Commons page, so the label leaves it out."),
('c',8,'The Barbadoes Mulatto Girl','',BRU,'c. 1779',1779,'Barbados','Stipple engraving and etching','',YC,PR,AM,'MG','Yearning',154,
 'An engraving: a young woman in a tall white headwrap and striped jacket stands between a woman with a basket, seen from behind, and a seated fruit seller who holds up a fruit; palms and a house behind, with an engraved title and dedication below. Feel: poised, graceful, formal.',
 'brunias, barbados, engraving, stipple, print, fruit seller, headwrap, caribbean, west indies, 18th century, colonial',
 "A young woman in a tall white headwrap stands between two fruit sellers, one seen from behind and one seated. The title and a dedication are engraved below. Agostino Brunias made his first sketches of the West Indies in Bridgetown in 1765, and one of them became this engraving. The plate is signed as painted and engraved by Brunias himself.",
 [R('medium = Stipple engraving and etching on moderately thick, moderately textured, beige wove paper'),W(BRU,"His first sketches of the West Indies were done in [[Bridgetown, Barbadoes|Bridgetown]] in 1765, one of which was turned into a popular engraving titled \"Barbados Mulatto Girl.\"")],BRU,'Public domain (Yale Center for British Art, CC0). Free to use.'," The date is read from the publication line engraved on the plate (1779), which is hard to read at this size: treat it as about right. The title is the period's own and is kept as the holder gives it."),
('c',9,'Apostles with the Virgin from Sant Romà de les Bons','','','c. 1164',1164,'Andorra (Les Bons, Encamp)','Fresco transferred to canvas','171.4 × 350.5 cm',"Museu Nacional d'Art de Catalunya, Barcelona",PA,EU,'GD','Sublime',157,
 'A fragment of wall painting: four haloed figures in dark blue and red robes stand in a row against bands of blue and ochre, with Latin letters between them and large areas of bare plaster where paint is lost. Feel: solemn, worn, ancient.',
 'andorra, romanesque, fresco, mural, apostles, virgin mary, sant roma de les bons, encamp, mnac, 12th century, medieval',
 "Four haloed figures in blue and red robes stand in a row, with letters painted between them. The title names them as apostles with the Virgin. The fresco comes from the church of Sant Romà in the village of Les Bons, Andorra. The church was consecrated on 23 January 1164. It was later moved onto canvas and is now in Barcelona.",
 [R('title = Apostles with the Virgin from Sant Romà de les Bons'),R('facet_medium = Fresco transferred to canvas'),R("collection_display_name = Museu Nacional d'Art de Catalunya - MNAC, Barcelona"),W('ca_Sant Roma de les Bons','immediatament abans de consagrar-se el 23 gener de [[1164]]')],'ca_Sant Roma de les Bons',None,''),
('c',10,'Agnus Dei, Church of Santa Coloma, Andorra','','','c. 1200',1200,'Andorra (Santa Coloma)','Fresco','','Church of Santa Coloma, Andorra la Vella',PA,EU,'GD','Sublime',155,
 'A wall painting above an arch: a white lamb with a cross-topped staff inside a red and blue circle held by two winged figures, over an arch painted in a chequer pattern of yellow, red and violet. Feel: ancient, glowing, quiet.',
 'andorra, romanesque, fresco, mural, agnus dei, lamb of god, santa coloma, angels, 12th century, medieval',
 "A white lamb with a cross stands inside a circle held up by two angels. It is painted above the arch that leads into the apse. Santa Coloma is Andorra's oldest church. Most of its 12th-century murals were removed in 1933 and were in Berlin until 2007. This is one of the remnants still in the church.",
 [R('Agnus Dei on the archway leading into the apse.'),W("Church of Santa Coloma d'Andorra","Andorra's oldest church."),W("Church of Santa Coloma d'Andorra",'In the church are visible remnants of murals made in the 12th century by the Master of Sant Coloma. Most of the murals were removed in 1933 and were in [[Berlin]] until 2007.')],"Church of Santa Coloma d'Andorra",'The fresco is in the public domain; the photograph is by Marie-Lan Nguyen, who released it to the public domain and asks for credit (Wikimedia Commons). Free to use with credit.',''),
('c',11,'Christ in Majesty, from the Apse of Santa Coloma, Andorra','','','c. 1200',1200,'Andorra (Santa Coloma)','Fresco','','Espai Columba, Andorra la Vella',PA,EU,'GD','Sublime',156,
 'A wall painting of a haloed, bearded Christ in pale robes, one hand raised, framed by an arched band of red, ochre and green; the plaster is worn and letters are painted at the side. Feel: faded, warm, solemn.',
 'andorra, romanesque, fresco, mural, christ in majesty, maiestas domini, santa coloma, espai columba, 12th century, medieval',
 "A bearded Christ with a large halo raises one hand inside an arched band of red and ochre. The painting comes from the apse of the church of Santa Coloma in Andorra. Most of the church's murals were removed in 1933 and were in Berlin until 2007. This one is now shown in Andorra, at the Espai Columba.",
 [R('Christ in Majesty, from the apse of the Santa Coloma church in Andorra la Vella.'),R('gallery = Espai Columba, Andorra'),W("Church of Santa Coloma d'Andorra",'Most of the murals were removed in 1933 and were in [[Berlin]] until 2007.')],"Church of Santa Coloma d'Andorra",'The fresco is in the public domain; the photograph is by Marie-Lan Nguyen, who released it to the public domain and asks for credit (Wikimedia Commons). Free to use with credit.',''),
('c',12,'Saint Marinus Raising the Republic','San Marino risolleva la Repubblica','Pompeo Batoni','1740',1740,'San Marino','Oil on canvas','234 × 160 cm','Museo di Stato, San Marino',PA,EU,'GD','Sublime',158,
 'An old bearded saint in gold vestments stands on a cloud and takes the hand of a woman in a red robe who sinks back against a fallen column base; a youth behind her holds a golden helmet, and towers crown a hill beyond. Feel: grand, warm, dramatic.',
 'batoni, san marino, saint marinus, republic, allegory, three towers, monte titano, baroque, 18th century, italy',
 "An old saint in gold vestments takes the hand of a woman in red and lifts her up. Towers stand on a hill behind them. The title says this is Saint Marinus raising the Republic. Tradition holds that Marinus was a stonemason, and that San Marino grew from the community he founded in 301. Pompeo Batoni painted the canvas in 1740.",
 [R("Title={{it|1=''San Marino risolleva la Repubblica''}}"),R('Year=1740'),R('Location={{en|1=Città di San Marino, Museo di Stato}}'),W('Saint Marinus','Tradition holds that he was a [[stonemason]] by trade'),W('Saint Marinus','was the founder of a chapel and monastery in 301 from whose initial community the state of [[San Marino]] later grew')],'Saint Marinus',None," Filed under San Marino: Batoni was from Lucca and worked in Rome, but the picture was made for the Republic, shows its founder and has stayed there."),
('c',14,'Statue of a Woman, Bijagós Archipelago','Statuette de femme, Archipel des Bijagos','','Collected in the first quarter of the 20th century',1910,'Guinea-Bissau (Bijagós Archipelago)','Wood, natural dyes','115 × 29 × 23 cm','Muséum de Toulouse',SC,IN,'MG','Resolve',154,
 'Two views, front and side, of a tall wooden statue of a standing woman with a dark cap of hair, a neck ornament, bare chest and a short striped skirt, hands on her hips, on a round base. Feel: upright, calm, strong.',
 'guinea-bissau, bijagos, bijago, bidjogo, statue, wood carving, woman, sculpture, west africa',
 "The photograph shows one wooden statue twice, from the front and from the side. A woman stands with her hands on her hips, in a short striped skirt and a neck ornament. The Muséum de Toulouse gives it to the Bijagós of Guinea-Bissau. It was collected in the first quarter of the 20th century. It is 115 cm tall, in wood coloured with natural dyes.",
 [R('Sculpture of a woman (Two views of the same object)'),R("'''Population''' : Bijagos (Guinea-Bissau)"),R("''' Materials''': Wood, natural dyes."),R("''' Size ''': 115 x 29 x 23 cm"),R("'''Date of collection''': First quarter of the twentieth century")],None,by('Didier Descouens','CC BY-SA 4.0','sculpture'),''),
('c',15,'Marshall Islands Stick Chart, Mattang Type','','','c. 1920s',1925,'Marshall Islands','Wood and shells','','Library of Congress, Geography and Map Division',CO,IN,'SS','Sublime',157,
 'A square lattice of thin pale sticks lashed together on a dark blue cloth, with straight lines, diagonals and long curves crossing at a centre point, and small white shells tied on at the joins. Feel: precise, airy, mysterious.',
 'marshall islands, stick chart, mattang, navigation, map, micronesia, wayfinding, ocean swells, pacific, oceania, shells',
 "Thin sticks are lashed into a square frame crossed by diagonals and long curves, with small shells tied at the joins. The Library of Congress label says this type was a training aid and maps no particular place. The shells stand for any island, and the sticks show how waves bend around it. Marshallese navigators studied such charts before a voyage and did not take them to sea.",
 [R('"This class of stick chart was used as a training aid and represents no particular geographical area.'),R('The shells represent any island and the pattern of waves are shown as they converge or are deflected from the island.'),W('Marshall Islands stick chart','were studied and memorized prior to a voyage and were not consulted during a trip')],None,'No known restrictions on publication (Library of Congress). Free to use.',''),
('c',16,'Marshall Islands Stick Chart, Rebbelib Type','','','c. 1920s',1925,'Marshall Islands','Wood, shells and paper','','Library of Congress, Geography and Map Division',CO,IN,'SS','Sublime',156,
 'A dense web of pale sticks on a dark blue cloth: straight and slanted lines crossing a square frame, a few curved pieces, and many small white shells tied along them. Feel: intricate, taut, exact.',
 'marshall islands, stick chart, rebbelib, navigation, map, micronesia, wayfinding, ratak, ralik, pacific, oceania, shells',
 "A dense web of straight and curved sticks fills a square frame, with shells tied along them. The Library of Congress says the shells mark the atolls and islands of both Marshall Island chains, Ratak and Ralik. Straight sticks stand for regular currents or waves, and curved ones for ocean swells. Island names are typed on paper strips glued to the sticks.",
 [R('Indicates sailing directions for atolls and islands in both the Ratak (eastern) and Ralik (western) chains of the Marshall Islands. Seashells depict the atoll and island locations. Atoll and island names are typed on strips of paper which are glued onto the wooden sticks. Each straight stick represents regular currents or waves around the low-lying atolls while the curved sticks depict ocean swells.')],None,'No known restrictions on publication (Library of Congress). Free to use.',''),
('c',17,'Stick Chart of the Ratak and Ralik Chains','Squared map of Ratak and Ralik','','c. 1900',1900,'Marshall Islands','','42 × 27 cm',"Musée d'ethnographie de Genève",CO,IN,'SS','Sublime',155,
 'A light stick chart against white: a four-sided frame of thin canes with crossbars, two long curved canes that cross near the middle, and a few shells and pieces of coral tied at the edges. Feel: light, spare, elegant.',
 'marshall islands, stick chart, navigation, map, micronesia, wayfinding, ratak, ralik, pacific, oceania, geneva',
 "A frame of thin canes holds crossbars and two long curves that cross near the middle. Shells and bits of coral are tied on at the edges. Wikidata's record for the Geneva museum calls it a squared navigation map of Ratak and Ralik, the two island chains of the Marshall Islands. The record says it was given in 1903. Most stick charts were made from the midribs of coconut fronds.",
 [R('Description: squared navigation map of Ratak and Ralik given in 1903 and purchased from Adolf Rittscher circa 1930.'),W('Marshall Islands stick chart','Most stick charts were made from the midribs of coconut fronds that were tied together to form an open framework.')],None,by('Rama','CC BY-SA 3.0 FR','chart')," Title, date (Wikidata's inception value, 1900 to century precision, with a description that says it was given in 1903) and size from Wikidata Q37979948 (Musée d'ethnographie de Genève, ETHOC 053477); the medium is left off the label."),
('c',18,'Bronze and Iron Dagger, Saruq Al Hadid','','','Iron Age',-900,'United Arab Emirates (Saruq Al Hadid, Dubai)','Bronze and iron','','',SC,NE,'BD','Resolve',154,
 'A dagger laid diagonally on a pale ground: a rough, rust-brown iron blade and a dark bronze hilt cast with coiled spirals and bands, ending in a round ornamented pommel. Feel: ancient, heavy, ornate.',
 'united arab emirates, uae, dubai, saruq al hadid, dagger, iron age, bronze, iron, weapon, arabia, archaeology',
 "A dagger has a corroded iron blade and a bronze hilt cast with spirals. It comes from Saruq Al Hadid, a desert site in Dubai. The site was a centre for smelting bronze, copper and iron, busiest between 1100 and 600 BCE. The ruler of Dubai spotted it while flying his helicopter across the desert. More than 12,000 objects have been dug up there.",
 [R('Bronze & Iron Alloy Dagger, Saruq Al Hadid (Image has been post processed to remove background)'),W('Saruq Al Hadid','when it was a major location for smelting bronze, copper and Iron.'),W('Saruq Al Hadid','as a metallurgical centre in the Iron Age II period (1100–600 BCE)'),W('Saruq Al Hadid','Sheikh [[Mohammed bin Rashid Al Maktoum]], while flying his helicopter across the desert'),W('Saruq Al Hadid','over 12,000 unique objects have been unearthed at the site')],'Saruq Al Hadid',by('Alexander McNabb','CC BY-SA 4.0','dagger')," The Commons page gives no date or holder for the dagger; the label says Iron Age from the site's main period and the timeline year (900 BCE) is a rough placing. The photographer removed the background."),
('c',19,'Bronze Incense Burner, Saruq Al Hadid','','','c. 1000 BCE',-1000,'United Arab Emirates (Saruq Al Hadid, Dubai)','Bronze','','',SC,NE,'GD','Resolve',153,
 'A dark bronze incense burner on a green plinth: a wide shallow dish with a ragged, toothed rim on a thin stem that branches at the top and stands on three bent legs. Feel: dark, spindly, ancient.',
 'united arab emirates, uae, dubai, saruq al hadid, incense burner, iron age, bronze, arabia, archaeology',
 "A wide shallow dish with a ragged rim sits on a thin stem with three legs. The photographer's caption calls it a bronze incense burner from Saruq Al Hadid in Dubai, of about 1000 BCE. People lived, traded and worked metal at the site from the third millennium BCE to the Iron Age. Its finds are shown in a museum of the same name in Dubai.",
 [R('Bronze Incense burner Saruq Al Hadid, Dubai, United Arab Emirates c. 1000 BCE Dubai Culture and Arts Authority'),W('Saruq Al Hadid','a centre of constant human habitation, trade and metallurgy from the [[Umm al-Nar culture|Umm Al Nar]] period (2600–2000 BCE) to the [[Iron Age in the United Arab Emirates|Iron Age]] (1,000 BCE)'),W('Saruq Al Hadid','Findings from the site are displayed in a museum with the same name in the city of [[Dubai]].')],'Saruq Al Hadid',by('Mnczubair','CC BY-SA 3.0','burner'),''),
('c',20,'Cylinder Vase with Spider Monkeys','','','650–750',700,'Belize or Guatemala (central Petén lowlands)','Earthenware with brown-black slip','','Gardiner Museum, Toronto',CO,IN,'DB','Yearning',155,
 'A tall clay cylinder vase with a black monkey striding across a ground of pale scale-like shapes, its long tail curling away, beneath a band of dark glyphs at the rim. Feel: lively, graphic, earthy.',
 'maya, belize, guatemala, peten, cylinder vase, spider monkey, monkey, ceramic, glyphs, mesoamerica, pre-columbian',
 "A black monkey with a long curling tail strides across a tall clay vase. A band of glyphs runs below the rim. The Gardiner Museum in Toronto labels it a Maya cylinder vase with spider monkeys, made between 650 and 750. It places it in the central Petén lowlands, in Belize or Guatemala. It is earthenware with a brown-black slip.",
 [R('Cylinder Vase with spider monkeys, 650-750 AD, Maya culture, central Peten lowlands, Belize or Guatemala, earthenware with brown-black slip - Gardiner Museum, Toronto'),R('Exhibit in the Gardiner Museum, Toronto, Ontario, Canada.')],None,'The vase is in the public domain; the photograph is by Daderot, released under CC0 (Wikimedia Commons). Free to use.'," Filed under Belize, the first place named. The label details are the museum's, as the photographer copied them into the file name."),
('c',21,'Maya Vase from Nim Li Punit, Belize','','','Maya Classic period',700,'Belize (Nim Li Punit)','Pottery','','Nim Li Punit site museum, Belize',CO,IN,'DB','Yearning',151,
 'A round-bodied orange clay pot with a wide flaring rim, painted with red line patterns and scallops, and a small modelled animal head projecting from its shoulder; it stands on little feet in a museum case. Feel: warm, rounded, lively.',
 'maya, belize, nim li punit, vase, pot, ceramic, pottery, mesoamerica, pre-columbian, toledo',
 "A round orange pot with a flaring rim is painted with red line patterns. A small modelled animal head sticks out from its shoulder. The photographer recorded it as Maya pottery found at Nim Li Punit and shown in the museum there. Nim Li Punit is a Maya site of the Classic period in Belize. Archaeologists began exploring it in 1976.",
 [R('Items from the museum at Nim Li Punit, Maya site in Belize. Maya pottery found at the site.'),W('Nim Li Punit','Nim Li Punit is a medium-sized site from the [[Maya Classic P'),W('Nim Li Punit','Archaeological exploration of Nim li Punit began in 1976')],'Nim Li Punit',by('Dennis Jarvis','CC BY-SA 2.0','vase')," The Commons page gives no date for the vase; the label and the timeline year (700) follow the site's period, a rough placing. A visitor's photograph through the case glass."),
('c',22,'Illustration for Sleeping Beauty','Illustration zu dem Märchen Dornröschen','Ferdinand Nigg','1898–99',1899,'Liechtenstein','Print, reproduced in Deutsche Kunst und Dekoration','','',PR,EU,'MG','Yearning',155,
 'A black-and-white Art Nouveau print: a crowned man with long hair leans over a sleeping woman wreathed in roses, inside a frame of thorny stems and leaves. Feel: dark, dreamy, decorative.',
 'nigg, liechtenstein, vaduz, sleeping beauty, dornroschen, fairy tale, jugendstil, art nouveau, illustration, black and white, briar rose',
 "A crowned man leans over a sleeping woman who wears a wreath of roses. Thorny stems and leaves frame them. Ferdinand Nigg drew it for the fairy tale Sleeping Beauty. It took second prize in a competition run by the magazine Deutsche Kunst und Dekoration in 1898 and 1899. Nigg was born in Vaduz in 1865 and worked in Berlin as a freelance graphic artist from 1898.",
 [R('Ferdinand Nigg, illustration zu dem märchen "Dornröschen". II. Preis im VII. Wettbewerbe der'),W('hll_Nigg','*27.11.1865 Vaduz, †10.5.1949 Vaduz'),W('hll_Nigg','1898–1903 in Berlin, freischaffend als Grafiker und Gestalter')],'hll_Nigg',None," Filed under Liechtenstein, the maker's country (born and died in Vaduz); the print was made while he worked in Germany. The Commons file is named Nigg Nightmare, which is the uploader's name for it, not the title. Nigg died in 1949, more than 70 years ago, and the print was published in 1899."),
('c',23,"A View on the Island of Antigua: the English Barracks and Saint John's Church Seen from the Hospital",'','Thomas Hearne','1770s',1775,'Antigua and Barbuda','Watercolour and black ink over graphite on laid paper','',YC,DW,AM,'MG','Sublime',156,
 'A wide watercolour view under a big clouded sky: a long, low barracks with arcades stretches across a plain, a church spire behind it; in the foreground a stone building, soldiers in red on a road, and a group of people resting by a wall. Feel: open, pale, calm.',
 "hearne, antigua, st john's, barracks, church, watercolour, landscape, caribbean, west indies, leeward islands, 18th century, colonial",
 "A long barracks with arcades stretches across a plain, with a church spire behind it. Soldiers in red walk a road in front. Thomas Hearne went to the Leeward Islands in 1771 after the governor, Sir Ralph Payne, ordered 20 large landscapes. Ten were of Antigua. Hearne stayed three and a half years, then spent two more in London painting from his sketches.",
 [R('medium = Watercolor and black ink over graphite on moderately thick, slightly textured, cream laid paper'),W('Thomas Hearne (artist)','In 1771 Hearne travelled to the [[Leeward Islands]] after newly appointed Governor-General, [[Ralph Payne, 1st Baron Lavington|Sir Ralph Payne]] commissioned 20 large landscapes (including ten of [[Antigua]]).'),W('Thomas Hearne (artist)','Hearne remained there for three-and-a-half years, making drawings of the characteristic features of the islands. This work also employed him for a further two years in London, painting [[watercolours]] from the sketches.')],'Thomas Hearne (artist)','Public domain (Yale Center for British Art, CC0). Free to use.'," The Commons page gives no date; the label says 1770s from Hearne's years in the islands and the two after, and the timeline year is a rough placing."),
('c',24,'Giraffe, Rock Engraving at Twyfelfontein','','','Within the last 6,000 years',-2000,'Namibia (Twyfelfontein)','Petroglyph on sandstone','',TWY,SC,IN,'DB','Sublime',156,
 'A giraffe pecked into dark red sandstone, its long neck stretched up and to the right, the body a pale rough patch against the smooth rock. Feel: ancient, warm, simple.',
 'namibia, twyfelfontein, rock art, rock engraving, petroglyph, giraffe, san, stone age, world heritage, damaraland, prehistoric',
 "A giraffe with a long outstretched neck is pecked into red sandstone. It is one of at least 2,500 rock carvings at Twyfelfontein in north-western Namibia. Hunter-gatherers have lived in the valley for about 6,000 years, and they made most of the engravings. In 2007 UNESCO made Twyfelfontein Namibia's first World Heritage Site.",
 [R('Giraffe, rock engraving in Twyfelfontein, Namibia'),W('Twyfelfontein','at least 2,500 items of rock carvings have been created'),W('Twyfelfontein','since approximately 6,000 years ago. They made most of the engravings and probably all the paintings.'),W('Twyfelfontein',"[[UNESCO]] approved Twyfelfontein as Namibia's first [[World Heritage Site]] in 2007.")],'Twyfelfontein',by('Schnobby','CC BY-SA 3.0','engraving'),''),
('c',25,'Dancing Kudu, Rock Engraving at Twyfelfontein','','','Within the last 6,000 years',-2000,'Namibia (Twyfelfontein)','Petroglyph on sandstone','',TWY,SC,IN,'DB','Sublime',155,
 'A dark rock slab engraved with an antelope whose long horns sweep back over its body, surrounded by rings and circles cut into the stone. Feel: dark, rhythmic, mysterious.',
 'namibia, twyfelfontein, rock art, rock engraving, petroglyph, dancing kudu, kudu, antelope, san, stone age, world heritage, prehistoric',
 "An antelope with long swept-back horns is cut into a dark slab, with rings and circles around it. The engraving is known as the Dancing Kudu. On a slab like this at the site, the animals are the older engravings and the circles were added over them. Twyfelfontein has one of the largest concentrations of rock engravings in Africa.",
 [R("'Dancing Kudu', petroglyph in Twyfelfontein, Namibia"),W('Twyfelfontein','The animals are the older engravings, overlaid by the circles.'),W('Twyfelfontein','Displaying one of the largest concentrations of rock [[petroglyph]]s in Africa')],'Twyfelfontein',by('Schnobby','CC BY-SA 3.0','engraving'),''),
('c',26,'Lion Plate, Twyfelfontein','','','Within the last 6,000 years',-2000,'Namibia (Twyfelfontein)','Petroglyph on sandstone','',TWY,SC,IN,'DB','Sublime',157,
 'A big tilted slab of orange sandstone covered with engraved animals: antelope, giraffes, rhinos and, low down, a lion with a long tail bent at a right angle. Feel: sunlit, crowded, ancient.',
 'namibia, twyfelfontein, rock art, rock engraving, petroglyph, lion plate, lion man, lion, giraffe, san, stone age, world heritage, prehistoric',
 "A tilted sandstone slab is covered with engraved animals, among them giraffes and antelope. Near the bottom is a lion whose long tail bends at a right angle. The slab is known as the Lion Plate. Hunter-gatherers and, later, Khoikhoi herders used Twyfelfontein as a place of worship. The carvings were made in the course of their rituals.",
 [R("Lion Plate at ''Twyfelfontein'' in Namibia (2014)"),W('Twyfelfontein','first by [[hunter-gatherer]]s and later by [[Khoikhoi]] herders. Both [[ethnic group]]s used it as a place of worship'),W('Twyfelfontein','In the process of these rituals at least 2,500 items of rock carvings have been created')],'Twyfelfontein',by('Olga Ernst','CC BY-SA 4.0','engraving'),''),
('c',27,'Giraffes and Other Animals, Rock Engraving at Twyfelfontein','','','Within the last 6,000 years',-2000,'Namibia (Twyfelfontein)','Petroglyph on sandstone','',TWY,SC,IN,'DB','Sublime',155,
 'A red rock face engraved with three tall giraffes side by side, with smaller antelope, rhinos and an ostrich scattered below and around them. Feel: warm, tall, ancient.',
 'namibia, twyfelfontein, rock art, rock engraving, petroglyph, giraffes, ostrich, rhino, san, stone age, world heritage, prehistoric',
 "Three tall giraffes stand side by side on a red rock face, with smaller animals cut below them. The engraving is at Twyfelfontein, a valley with a spring in north-western Namibia. The area gets very little rain. Europeans did not settle there until after the Second World War.",
 [R('Rock engraving, Twyfelfontein, Nabimia.'),W('Twyfelfontein','It consists of a spring in a valley flanked by the slopes of a sandstone [[Table (landform)|table mountain]] that receives very little [[rainfall]]'),W('Twyfelfontein','The area was uninhabited by Europeans until after [[World War II]]')],'Twyfelfontein',by('Digr','CC BY-SA 3.0','engraving'),''),
('c',28,'Life on the Coast of Praslin, Seychelles','','Marianne North','c. 1884',1884,'Seychelles (Praslin)','','',KEW,PA,IN,'SS','Sublime',156,
 'A small bay of green water ringed by pink granite boulders, with a white beach, palms and tall feathery trees behind. Crabs cling to the rocks in the foreground and birds perch on a boulder. Feel: bright, fresh, still.',
 'marianne north, seychelles, praslin, coast, beach, granite boulders, crabs, palms, tropical, indian ocean, kew',
 "Green water fills a small bay ringed by pink granite boulders. Crabs cling to the rocks in front, and palms line the beach behind. The title places the scene on Praslin, the second largest island of the Inner Seychelles. Marianne North worked in the Seychelles in the mid 1880s. Her paintings hang in the gallery she built for them at Kew.",
 [W('Praslin','is the second largest island (38.5&nbsp;km<sup>2</sup>) of the Inner [[Seychelles]]'),W('Marianne North','in 1884–85 North worked in the Seychelles and in Chile'),W('Marianne North','She offered to give the collection to the [[Royal Botanic Gardens, Kew|Royal Botanic Gardens at Kew]] and to erect a gallery to house them.')],'Marianne North',None,''),
('c',29,'Male Inflorescence and Ripe Nuts of the Coco de Mer, Seychelles','','Marianne North','c. 1884',1884,'Seychelles','','',KEW,PA,IN,'MG','Sublime',157,
 'A close view of a huge green double coconut cut open to show two white lobes, a dark husked nut beside it, and a long brown catkin studded with small yellow star-shaped flowers lying across green palm leaves. Feel: lush, strange, heavy.',
 'marianne north, seychelles, coco de mer, double coconut, lodoicea, palm, botanical, nut, catkin, tropical, indian ocean, kew',
 "A huge green nut is cut open to show two white lobes. A long brown catkin covered in small yellow flowers lies across it. The title names the plant as the coco de mer. The palm grows wild only on the islands of Praslin and Curieuse in the Seychelles. It has the largest seed in the plant kingdom.",
 [W('Lodoicea','is [[endemic (ecology)|endemic]] to the islands of [[Praslin]] and [[Curieuse]] in the [[Seychelles]]'),W('Lodoicea','The species has the largest seed in the plant kingdom.')],'Lodoicea',None,''),
('c',30,'Moon Reflected in a Turtle Pool, Seychelles','','Marianne North','c. 1884',1884,'Seychelles','','',KEW,PA,IN,'SS','Sublime',158,
 "A violet evening sea under a full moon, seen past the trunk and hanging nuts of a coconut palm; the moon's light runs down the water and shines again in a small walled pool at the shore, with a mountainous island on the horizon. Feel: hushed, violet, dreamlike.",
 'marianne north, seychelles, moon, moonlight, turtle pool, coconut palm, sea, night, tropical, indian ocean, kew',
 "A full moon hangs over a violet sea, framed by a coconut palm heavy with nuts. Its light shines again in a small walled pool at the water's edge. The title calls it a turtle pool. Marianne North was an English botanical artist known for her foreign travels. In 1884 and 1885 she worked in the Seychelles and in Chile.",
 [W('Marianne North','known for her plant and landscape paintings, extensive foreign travels'),W('Marianne North','in 1884–85 North worked in the Seychelles and in Chile')],'Marianne North',None,''),
('c',31,'Smelt-Fishing at Port Victoria, Mahé, Seychelles','','Marianne North','c. 1884',1884,'Seychelles (Mahé)','','',KEW,PA,IN,'SS','Sublime',155,
 'A shallow sandy bay with two dugout canoes and wading fishermen, pink boulders in the corner, a palm-covered shore with huts and a road, and a long purple cliff-faced mountain capped by cloud behind. Feel: wide, soft, tropical.',
 'marianne north, seychelles, mahe, port victoria, fishing, canoes, bay, mountain, palms, tropical, indian ocean, kew',
 "Fishermen wade and paddle two canoes across a shallow sandy bay. A palm-covered shore curves behind them under a long cliff-faced mountain. The title places the scene at Port Victoria on Mahé. North's gallery at Kew opened in 1882 with 800 paintings. An extra room was added in 1883.",
 [W('Marianne North','Her gallery at Kew was opened in 1882. On display for the opening of the gallery were 800 oil on cardboard paintings'),W('Marianne North','an additional room was opened at the Kew gallery')],'Marianne North',None,''),
('c',32,'The Seychelles Pitcher Plant in Blossom and Chamaeleon','','Marianne North','c. 1884',1884,'Seychelles','','',KEW,PA,IN,'MG','Sublime',157,
 'A pitcher plant painted close up: rosettes of long green leaves hung with yellow, red-rimmed pitchers and sprays of small flowers against dark ferns, and a spotted yellow-green lizard at the bottom. Feel: lush, intricate, glossy.',
 'marianne north, seychelles, pitcher plant, nepenthes pervillei, chameleon, carnivorous plant, botanical, tropical, indian ocean, kew',
 "Yellow pitchers with red rims hang from rosettes of long green leaves. A chameleon stands on the ground at the bottom right. The plant is the only pitcher plant found in the Seychelles. It grows on the islands of Mahé and Silhouette, in rocky places near granite summits. Its name honours Auguste Pervillé, a French plant collector.",
 [W('Nepenthes pervillei','after [[Auguste Pervillé]], French plant collector) is the only [[pitcher plant]] found in the [[Seychelles]], where it is [[endemism|endemic]] to the islands of [[Mahé, Seychelles|Mahé]] and [[Silhouette Island|Silhouette]]. It grows in rocky areas near [[granite|granitic]] mountain summits')],'Nepenthes pervillei',None,''),
('c',33,'Resting Gladiator, Mosaic from Leptis Magna','','','1st–2nd century',100,'Libya (Leptis Magna)','Mosaic','','Leptis Magna Museum, Libya',SC,IN,'BD','Melancholy',159,
 'A mosaic of a muscular gladiator sitting on the ground, knees drawn up and arms resting on them, staring ahead; his helmet lies behind him. Fine tesserae in browns, reds and blue-greens. Feel: exhausted, heavy, still.',
 'libya, leptis magna, roman mosaic, gladiator, wadi lebda, villa, roman africa, tripolitania, antiquity, arena',
 "A gladiator sits on the ground with his arms resting on his knees and stares ahead. His helmet lies behind him. The mosaic is one of five found in a Roman villa at Wadi Lebda in Leptis Magna. They lined the walls of a cold plunge pool and were made in the 1st or 2nd century. Their discovery in 2000 was kept secret at first, to avoid looting.",
 [W('Leptis Magna','a gladiator resting in a state of fatigue and staring at his slain opponent'),W('Leptis Magna','a 30[[Foot (length)|ft]] length of five colorful [[mosaic]]s created during the 1st or 2nd century'),W('Leptis Magna','The mosaics decorated the walls of a cold plunge pool in a \'\'balneae\'\' within a [[Roman villa]] at Wadi Lebda in Leptis Magna.'),W('Leptis Magna','The mosaics were originally discovered in the year 2000 but were kept secret in order to avoid looting. They are currently on display in the [[Leptis Magna Museum]].')],'Leptis Magna',None," The Commons page calls the figure a retiarius and gives pinterest.com as its source; the title here follows Wikipedia's account of the Wadi Lebda mosaics instead (a gladiator resting and staring at his slain opponent), which this panel matches by eye. A faithful photograph of a flat ancient work (PD-Art on Commons)."),
('c',34,'Bird on a Crocodile, Mosaic from Qasr Libya','','','6th century',540,'Libya (Qasr Libya, ancient Olbia)','Mosaic','','Qasr Libya Museum',SC,IN,'DB','Dark Humor',156,
 'A square floor mosaic panel: a plump bird stands on the back of a crocodile with scaly grey skin, between a large lotus flower and a bud, inside a red border. Feel: playful, earthy, ancient.',
 'libya, qasr libya, olbia, theodorias, byzantine mosaic, crocodile, bird, lotus, nile scene, cyrenaica, church floor',
 "A plump bird stands on the back of a crocodile, between a lotus flower and a bud. The panel comes from the floor of the eastern church at Qasr Libya, the ancient town of Olbia. The town was refounded in 539 as Theodorias. Its ruins were excavated in the 1950s. Fifty Byzantine mosaics are shown in the museum there.",
 [R('Bird atop a crocodile, mosaic in the eastern church, Olbia (Qasr Libya), Libya.'),W('Olbia Libya',"was refounded in 539 CE as ''polis nea'' (\"new city\") '''Theodorias'''"),W('Qasr Libya','the ruins of which were excavated in the 1950s. The town contains a museum with fifty [[Byzantine Empire|Byzantine]] mosaics.')],'Qasr Libya',None," The Commons page dates the panel only to the 1st millennium; the label says 6th century from the town's refounding in 539, when the church floors were laid according to Wikipedia's account of the mosaics, and the timeline year is a rough placing. A faithful photograph of a flat ancient work (PD-Art on Commons; the file came from the Association for Roman Archaeology)."),
('c',35,'Rock Paintings, Tadrart Acacus','','','Between 12,000 BCE and 100 CE',-3000,'Libya (Tadrart Acacus)','Pigment on rock','','Tadrart Acacus, Libya',PA,IN,'RW','Sublime',156,
 'Small red-brown painted figures run and stand in a line across a pale band of rock under an overhang: people with bows and sticks among horned animals. Feel: ancient, lively, sunbaked.',
 'libya, tadrart acacus, acacus, rock art, rock painting, sahara, prehistoric, hunters, cattle, world heritage, fezzan',
 "Small figures painted in red-brown run across a band of rock under an overhang. Some carry bows or sticks, and horned animals move among them. The paintings are in the Tadrart Acacus, in the Ghat district of Libya. UNESCO listed the area's rock art as a World Heritage Site in 1985. The paintings there date from 12,000 BCE to 100 CE.",
 [R('Rock paintings in Tadrart Acacus region of Libya dated from 12,000 BC to 100 AD.'),W('Acacus Mountains','location=[[Ghat District]], [[Libya]]'),W('Acacus Mountains','was inscribed as a [[UNESCO]] [[World Heritage Site]] in 1985'),W('Acacus Mountains','to 100&nbsp;CE')],'Acacus Mountains',by('Luca Galuzzi','CC BY-SA 2.5','painting')," The timeline year (3000 BCE) is a rough placing inside a very wide span."),
('c',39,'Elephant, Rock Engraving in the Tadrart Acacus','','','Between 12,000 BCE and 100 CE',-5000,'Libya (Tadrart Acacus)','Petroglyph on rock','','Tadrart Acacus, Libya',SC,IN,'DB','Sublime',156,
 'The outline of an elephant cut into dark brown rock, walking right, with a domed head, a curled trunk and striped bands on its legs. Feel: dark, bold, ancient.',
 'libya, tadrart acacus, acacus, rock art, petroglyph, rock engraving, elephant, sahara, prehistoric, world heritage, fezzan',
 "The outline of a walking elephant is cut into dark rock. The engraving is in the Tadrart Acacus mountains of Libya. The area has paintings and carvings of giraffes, elephants, ostriches and camels, from a time when its climate was different. UNESCO listed the rock-art sites as a World Heritage Site in 1985.",
 [R('Rock carving of elephants in Tadrart Acacus region of Libya reflecting the dramatic climatic changes in the area.'),W('Acacus Mountains','There are paintings and carvings of animals such as [[giraffe]]s, [[elephant]]s, [[ostrich]]es and [[camel]]s'),W('Acacus Mountains','was inscribed as a [[UNESCO]] [[World Heritage Site]] in 1985')],'Acacus Mountains',by('Luca Galuzzi','CC BY-SA 2.5','engraving')," The timeline year (5000 BCE) is a rough placing inside a very wide span."),
('c',36,'Asklepios, Marble Statue from Cyrene','','','2nd century',150,'Libya (Cyrene)','Marble','','National Museum of Scotland, Edinburgh',SC,IN,'GD','Sublime',155,
 'A marble statue of a youthful god standing with one hand on his hip, his cloak draped from the shoulder and wrapped around his hips, a thick snake coiled up a staff at his side. Feel: calm, weathered, classical.',
 'libya, cyrene, asklepios, asclepius, aesculapius, marble statue, roman sculpture, snake, staff, god of medicine, antiquity, cyrenaica',
 "A marble god stands with one hand on his hip and a cloak wrapped round his waist. A snake coils up the staff at his side. The file's title names him as Asklepios, the Greek god of medicine, whose sign is a staff with a serpent. It says the statue is Graeco-Roman, of the 2nd century, and comes from Cyrene in Libya.",
 [R('Asklepios, marble statue, Graeco-Roman, Cyrene (Libya), 2nd century AD'),W('Asclepius','god_of = God of medicine, healing, rejuvenation and physicians'),W('Asclepius','[[Rod of Asclepius|Serpent-entwined staff]]')],None,'The statue is in the public domain; the photograph is by Alf van Beem, who released it to the public domain (Wikimedia Commons). Free to use.',''),
('c',37,'Statue of Artemis from Cyrene','','','2nd century',150,'Libya (Cyrene)','Marble','','Istanbul Archaeology Museums',SC,IN,'GD','Sublime',155,
 'The upper half of a marble statue of a young woman with curled hair tied in a topknot, wearing a belted, finely pleated dress and a cloak, one hand on her hip, in a dark museum hall. Feel: graceful, cool, poised.',
 'libya, cyrene, artemis, diana, marble statue, roman sculpture, goddess, antiquity, cyrenaica, istanbul',
 "A marble woman with curled hair tied in a topknot stands with one hand on her hip. She wears a belted, pleated dress and a cloak. The photographer's file name records her as a statue of Artemis from Cyrene, of the 2nd century, in the Istanbul Archaeology Museum. Cyrene was an ancient city in what is now Libya. The photographer adds that he has no more information.",
 [R('Istanbul Archaeology Museum Statue of Artemis 2nd C CE Cyrene (Libya) 4349'),R('I have no more information than in the name of the file.'),W('Cyrene, Libya','location = [[Shahhat]], Jabal al Akhdar, [[Cyrenaica]], Libya')],None,by('Dosseman','CC BY-SA 4.0','statue')," The label details rest on the photographer's file name alone; the medium is by eye."),
('c',38,'Apollo with a Lyre, from the Temple of Apollo at Cyrene','Apollo Kitharoidos','','2nd century',150,'Libya (Cyrene)','Marble','Height 228 cm','The British Museum, London',SC,IN,'GD','Sublime',158,
 'A tall white marble Apollo, nude to the hips with drapery below, leans beside a large lyre set on a support wound with a snake; his raised right arm is broken off and his long curls fall on his shoulders. Feel: cool, graceful, monumental.',
 'libya, cyrene, apollo, apollo of cyrene, kitharoidos, lyre, marble statue, roman sculpture, british museum, antiquity, cyrenaica',
 "A marble Apollo stands beside a large lyre, his cloak slipped to his hips. A snake winds up the support below the lyre. The statue is Roman, of the 2nd century, and 228 cm high. It comes from the Temple of Apollo at Cyrene in Libya. Robert Murdoch Smith and Edwin Porcher excavated it in 1861, and it is now in the British Museum.",
 [R('Marble, Roman artwork, 2nd century CE'),R('From the Temple of Apollo at Cyrene (modern Libya).'),R('{{Size|cm|height=228}}'),R('{{ProvenanceEvent|type=excavation|newowner=[[:en:Robert Murdoch Smith|Sir Robert Murdoch Smith]] & Commander Edwin Augustus Porcher|date=1861}}'),R('{{Institution:British Museum}}')],None,'The statue is in the public domain; the photograph is by Marie-Lan Nguyen, who released it to the public domain (Wikimedia Commons). Free to use.',''),
]
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True);bad=0
for it in I:
    assert len(it)==23,(it[1],len(it))
    kind,ref,t,torig,artist,dl,y,region,medium,dims,museum,mm,mr,sj,emo,score,see,tags,note,evs,nsrc,rights,extra=it
    artist=artist or 'Maker unknown'; vid=f'VAULT-{nid}'; nid+=1; w={}
    crop=None
    if kind=='rk':
        r=rkrec[ref]; c=rkcrop[ref]; inf=rkinfo[ref]; base=inf['base']; reg='pct:'+','.join(str(x) for x in c)
        acc=r['accession']; url=f'https://www.rijksmuseum.nl/en/collection/{acc}' if '-' in acc else f'https://id.rijksmuseum.nl/{ref}'
        img=f"{base}/{reg}/{'960,' if inf['cw']>960 else 'max'}/0/default.jpg"; hi=f'{base}/{reg}/max/0/default.jpg'
        crop=[round(c[0]/100,4),round(c[1]/100,4),round((c[0]+c[2])/100,4),round((c[1]+c[3])/100,4)]
        w['rawImageUrl']=f'{base}/full/960,/0/default.jpg'; w['rawHighResUrl']=f'{base}/full/max/0/default.jpg'
        museum='Rijksmuseum, Amsterdam'; rights=rights or 'Public domain (Rijksmuseum). Free to use.'; imf=f'{IMG}/rk_{ref}.jpg'
        rec='\n'.join(f'{k}: {v}.' for k,v in [('Title',r['title']),('Maker',r['maker']),('Date',r['date']),('Medium',r['medium']),('Accession number',acc),('Credit line',r['credit']),('Rights',r['rights'])] if v)+'\n'+r['description']
        how=f"the Rijksmuseum's record ({'album page '+acc if '-' not in acc else acc}, marked public domain by the museum). The picture is cut from the museum's scan of the mounted print through its image server, so the mount is left out; the uncropped scan is kept in rawImageUrl. The crop is {inf['cw']} × {inf['ch']} px."
        hsrc=url
    elif kind=='cma':
        o=json.load(open(f"{WORK}/src/cma_{ {'2010.208':168429,'2010.202':168423,'2010.203':168424}[ref]}.json")); o=o.get('data',o)
        assert o['share_license_status']=='CC0' and o['accession_number']==ref
        url=o['url']; img=o['images']['web']['url']; hi=o['images']['print']['url']; museum='Cleveland Museum of Art'; rights=rights or 'Public domain. Free to use.'; imf=f'{IMG}/cma_{ref}.jpg'
        txt=lambda k: re.sub(r'<[^>]+>','',o.get(k) or '')
        rec='\n'.join(f'{k}: {v}.' for k,v in [('Title',o['title']),('Culture','; '.join(o['culture'])),('Date',o['creation_date']),('Medium',o['technique']),('Measurements',o['measurements']),('Type',o.get('type')),('Credit line',o['creditline']),('Accession number',ref),('Licence',o['share_license_status'])] if v)+'\n'+txt('description')+'\n'+txt('did_you_know')
        assert o['creation_date_earliest']<=y<=1959
        how=f"the Cleveland Museum of Art's open-access record ({ref}, CC0). The museum's date is loose ({o['creation_date']}); the timeline year ({y}) is a rough placing."
        hsrc=url
    elif kind=='aic':
        o=json.load(open(f'{WORK}/src/aic_{ref}.json')); o=o.get('data',o); assert o['is_public_domain']
        url=f'https://www.artic.edu/artworks/{ref}'; iid=o['image_id']; img=f'https://www.artic.edu/iiif/2/{iid}/full/843,/0/default.jpg'; hi=f'https://www.artic.edu/iiif/2/{iid}/full/2038,/0/default.jpg'
        museum='Art Institute of Chicago'; rights=rights or 'Public domain (Art Institute of Chicago, CC0). Free to use.'; imf=f"{IMG}/{'aic_271708' if ref=='271708' else 'c_03'}.jpg"
        rec='\n'.join(f'{k}: {v}.' for k,v in [('Title',o['title']),('Maker',sq(o['artist_display'])),('Place',o.get('place_of_origin')),('Date',o['date_display']),('Medium',o['medium_display']),('Dimensions',o['dimensions']),('Credit line',o['credit_line']),('Reference number',o['main_reference_number']),('Public domain',str(o['is_public_domain']))] if v)+'\n'+re.sub(r'<[^>]+>','',o.get('description') or '')+'\n'+(o.get('short_description') or '')
        assert o['date_start']<=y<=o['date_end']
        how=f"the Art Institute of Chicago's record ({o['main_reference_number']}, marked public domain, CC0)."
        hsrc=url
    elif kind=='met':
        o=json.load(open(f'{WORK}/mo/{ref}.json')); assert o['isPublicDomain'] and o['objectBeginDate']<=y<=o['objectEndDate']
        url=f'https://www.metmuseum.org/art/collection/search/{ref}'; img=o['primaryImageSmall']; hi=o['primaryImage']; museum='The Metropolitan Museum of Art, New York'
        rights='Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.'; imf=f'{IMG}/met_{ref}.jpg'
        rec='\n'.join(f'{k}: {v}.' for k,v in [('Title',o['title']),('Culture',o['culture']),('Date',o['objectDate']),('Medium',o['medium']),('Dimensions',sq(o['dimensions'])),('Geography',o['country']),('Credit line',o['creditLine']),('Accession number',o['accessionNumber']),('Public domain',str(o['isPublicDomain']))] if v)
        how=f"the Met's Open Access record ({o['accessionNumber']}, marked public domain, CC0)."
        hsrc=url
    else:
        ft=picks[ref]; inf=ii[ft]; name=ft[5:]; orig=inf['url'].split('?')[0]
        th=inf['thumb'].split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org')
        assert (inf['w']<=960 or '/960px-' in th) and orig.startswith('https://upload.wikimedia.org/wikipedia/commons/'),ft
        img=th if inf['w']>960 else orig; hi=orig; url='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(ft.replace(' ','_'),safe=':/(),\'!*')
        assert min(inf['w'],inf['h'])>=600,ft
        raw=lic.raw(ft) or ''; li=lic.info(ft) if hasattr(lic,'info') else ''
        rec=f'Commons file: {name}\n'+raw
        if ref==17:
            e=json.load(open(WORK+'/src/wd_Q37979948.json')); rec+=f"\nWikidata Q37979948. Label: {e['labels']['en']['value']}. Description: {e['descriptions']['en']['value']}. Inventory number: ETHOC 053477. Inception: 1900. Height 42 cm, width 27 cm."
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
    if len(ss)>6: print('SENTS',ref,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',ref,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note+see,re.I): print('WORD',ref)
    w0={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else 'Full-Bleed Color','craftSpec':'','region':region,
       'medium':medium,'subjectShort':SUBJ.get(sj,sj),'emotionShort':emo,'macroRegion':mr,'macroMedium':mm,'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':museum,
       'iconicScore':score,'searchTags':(f"{tags}, {t.lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries11','rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    w0.update(w); w=w0
    if crop: w['crop']=crop
    if dims: w['dimensions']=dims
    if torig and torig!=t: w['titleOriginal']=torig
    w['auditNote']=("One work for every nation, round eleven, 15 Dec 2026: chosen by eye for a country the site held nothing or almost nothing from. Label details from "+how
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
    with open('/home/claude/vis/desc/countries11.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
