# One work for every nation, round twelve (15 Dec 2026): the second batch, for 12 more of the nations the site had no artwork from.
# Pools: Rijksmuseum voyage prints, a postcard and a coin (rk) and Wikimedia Commons photographs of sites and museum objects (c).
# I holds the picks. Each note's evidence is a list of exact strings: R(...) from the holder's record or the Commons file page,
# W(article, string) from a fetched Wikipedia article saved in WORK/wk. The build writes w/src/<VAULT-id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint (the medium group) for tools/medgroup.py.
import json,re,sys,os,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
WORK='/home/claude/cr12'; IMG=WORK+'/im'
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
picks=json.load(open(WORK+'/picks2.json')); ii=json.load(open(WORK+'/ii2.json'))
rkrec=json.load(open(WORK+'/rk2.json')); rkcrop=json.load(open(WORK+'/rkcrop2.json')); rkinfo=json.load(open(WORK+'/rkinfo2.json'))
RKX={'200150613':"Montagnes volcaniques de Batouguédé (Timor). J.ques Arago fec. Lith. de Langlumé, r. de l'Abbaye N.4."}
sys.path.insert(0,'/home/user/artchive/tools/round/countries11/work'); import lic
def by(who,lic_,thing='work'): return f'The {thing} is in the public domain; the photograph is by {who}, {lic_} (Wikimedia Commons). Free to use with credit.'
BS=' Changed versions of the photograph must carry the same licence.'
SITE='Building & Site'
# kind, ref, title, titleOriginal, artist, dateLabel, year, region, medium, dims, museum, macroMedium, macroRegion, subject, mood, score, see, tags, note, evidence, noteSource article (or None = holder), rights (or None), extra audit, medium group (or None = from macroMedium)
I=[
('rk','200486525','The Dutch Camp on Mauritius, 1598','Kamp van de Nederlanders op Mauritius, 1598','','1600–49',1625,'Mauritius','Engraving','11.1 × 15.7 cm','',PR,IN,'SS','Yearning',158,
 'A crowded black-and-white engraving of a camp under palm trees: men haul a fishing net ashore, coopers and smiths work at a forge, a hull is being built, and a crowd sits before a preacher. Tortoises, bats and a dodo stand among the trees. A Latin caption runs along the top. Feel: busy, curious, storybook.',
 'mauritius, dodo, dutch camp, 1598, van warwyck, van neck, fishing net, tortoise, voyage, east indies, engraving, palm trees, shipbuilding',
 "Sailors haul a net ashore, work a forge and build a boat under palm trees. On the right a preacher speaks to a seated crowd, near tortoises and a dodo. The print copies a plate from the journal of the second Dutch voyage to the East Indies, 1598 to 1600. On that voyage Admiral Van Warwyck's ships landed and named the island after Prince Maurits.",
 [R('De bemanning houdt zich bezig met vissen, kuiperij, smeden, scheepsbouw. Rechts houdt predikant Philips Pietersen van Delft een preek. Rechts inheemse dieren en planten waaronder schildpadden en een dodo.'),R('Kopie naar de oorspronkelijke illustratie in het reisverslag van de Tweede Schipvaart naar Oost-Indië onder Jacob Cornelisz. van Nes en Wijbrant van Warwyck in 1598-1600.'),W('Dutch Mauritius','On 17 September, the five ships under the orders of Admiral Van Warwyck came into view of the island.'),W('Dutch Mauritius','They landed and decided to name the island "Prins Maurits van Nassaueiland", after [[Maurice, Prince of Orange|Prince Maurits]]')],None,None,'',None),
('rk','200279031','Pieter Both Mountain on the Island of Mauritius','Pieter Both-Berg op het eiland Mauritius','','1822–45',1835,'Mauritius','Lithograph','13.5 × 8.7 cm','',PR,IN,'SS','Sublime',152,
 'A grey lithograph of a thin, steep rock peak with a round boulder balanced on its tip. Birds circle it, and far below a small boat sits on flat water. Feel: precarious, still, strange.',
 'mauritius, pieter both, mountain, peak, boulder, rock, sea, boat, birds, lithograph, landscape',
 "A thin rock peak rises over the sea with a round boulder balanced on its tip. A boat lies on the water behind it and birds fly overhead. The Rijksmuseum names it as Pieter Both mountain on Mauritius and dates the lithograph between 1822 and 1845. The mountain is the second highest on the island and is named after the first Governor-General of the Dutch East Indies.",
 [R('Title: Pieter Both-Berg op het eiland Mauritius.'),R('Op het water achter de berg ligt een boot in het water. In de lucht enkele vogels.'),R('Date: 1822 - 1845.'),W('Pieter Both (mountain)','is the second highest mountain of [[Mauritius]]'),W('Pieter Both (mountain)','It is named after [[Pieter Both]], the first [[Governor-General of the Dutch East Indies]].')],None,None,'',None),
('rk','200166482','View of São Tomé, c. 1641','Gezicht op Sao Tomé, ca. 1641','Jan van Brosterhuyzen','1645–47',1646,'São Tomé and Príncipe','Etching and engraving','38.5 × 50.5 cm','',PR,IN,'SS','Yearning',154,
 'A wide, pale etching of an island seen from the sea: a long low coast with a town and hills under an empty sky, and open water filling the lower half. A winged banner with the title flies at top left, and a key of letters runs along the bottom. Feel: distant, calm, spare.',
 'sao tome, são tomé, island, coast, view, sea, dutch west india company, jol, barlaeus, blaeu, brazil, etching, 17th century',
 "A long island coast with a town and hills lies across calm water. A winged banner in the sky carries the title. The view shows São Tomé about 1641, the year a Dutch West India Company fleet under Cornelis Jol took the island. It was made for Caspar Barlaeus's history of Dutch Brazil, published by Blaeu in 1647. This early state lacks ships that the published plate shows.",
 [R('Het eiland is veroverd door een Nederlandse vloot van de WIC onder bevel van Cornelis Cornelisz Jol, alias Houtebeen op 11 oktober 1641.'),R('In de lucht een gevleugelde banderol met de titel versierd met twee rookhoorns.'),R('Amsterdam, uitgever Joannes Blaeu, 1647'),R('Op deze staat ontbreken een aantal schepen op de voorgrond die in de uitgave wel zijn weergegeven')],None,None,'',None),
('rk','200889426','The Circus, Basseterre, St. Kitts','The Circus, Basseterre, St. Kitts, W.I.','','c. 1906–c. 1925',1915,'Saint Kitts and Nevis (Basseterre)','Postcard','9 × 14 cm','',PH,AM,'MG','Yearning',146,
 'A grey-green postcard of a town square ringed with tall royal palms. A small clock-tower fountain stands in the middle, a horse cart crosses the road, a few people walk, and a garden fountain plays at lower left. White lettering names the place. Feel: sunny, slow, colonial.',
 'saint kitts, st kitts, basseterre, the circus, berkeley memorial, clock, fountain, palms, square, horse cart, postcard, caribbean, west indies',
 "Tall palms ring a town square with a clock-tower fountain in the middle. A horse cart crosses the road and a few people walk by. The printed caption names the place as the Circus in Basseterre, on Saint Kitts. The Rijksmuseum dates the postcard between about 1906 and 1925. The Circus was modelled on Piccadilly Circus, and its fountain was built in 1883.",
 [R('Title: The Circus, Basseterre, St. Kitts, W.I..'),R('Date: ca. 1906 - ca. 1925.'),W('Basseterre','The Circus was modelled after [[Piccadilly Circus]], and the fountain in the centre was built in 1883')],None,None,'',None),
('rk','200150613','Volcanic Mountains of Batugade, Timor','Vulkanisch gebergte van Timor','Jacques Arago','1822',1822,'Timor-Leste (Batugade)','Lithograph','27.5 × 35.6 cm','',PR,EA,'SS','Sublime',154,
 'A grey lithograph of dozens of needle-sharp peaks crowding up from a dark sea under heavy cloud, lit from the left so each one has a pale face. A French caption sits beneath. Feel: jagged, stormy, unreal.',
 'timor, timor-leste, east timor, batugade, mountains, peaks, volcanic, sea, clouds, arago, freycinet, uranie, voyage, lithograph',
 "Dozens of sharp peaks rise from a dark sea under heavy cloud. The French caption calls them the volcanic mountains of Batouguédé, Timor, and the print is signed by Jacques Arago. The Rijksmuseum dates it 1822 and links it to Arago's account of his voyage round the world on the Uranie, 1817 to 1820. Batugade is a village in Timor-Leste, on the road between Dili and Kupang.",
 [R('Inscription read from the print: Montagnes volcaniques de Batouguédé (Timor). J.ques Arago fec.'),R('Date: 1822.'),R("Prent mogelijk uit een album dat is uitgegeven bij: Arago, J.E.V. Promenade autour de monde pendant les années 1817, 1818, 1819 et 1820, sur les corvettes du roi l'Uranie et la Physicienne"),W('Batugade',"'''Batugade''' is a [[Sucos of Timor-Leste|suco]] (village) located in"),W('Batugade','Batugade is located on the main road between [[Dili]] and [[Kupang]]')],None,None," The holder's title says only Timor; Batugade is read from the caption printed under the picture, and the record says the print is possibly from Arago's album.",None),
('rk','200488708','Wild Fig Tree of the Island of Maio, and Aloes','Wilde vijgenboom van het eiland Maio (Kaapverdische eilanden) en aloë\'s, 1596-1597','','1597–98',1598,'Cabo Verde (Maio)','Etching and engraving','14.5 × 22 cm','',PR,IN,'MG','Yearning',150,
 'A black-and-white print of three plants in a row on bare ground: a twisting fig branch with round leaves and fruit, a spiky aloe with a thick ringed stem, and an aloe in flower. Latin names float above them and clouds streak the sky. Feel: botanical, crisp, odd.',
 'cape verde, cabo verde, maio, fig tree, sycomorus, aloe, sempervivum, plants, botanical, houtman, first dutch voyage, east indies, engraving',
 "A fig branch with round leaves and fruit grows beside two spiky aloes, one in flower. Latin names are lettered above them. The Rijksmuseum's record says the fig is the wild fig of Maio in the Cape Verde Islands. The plate illustrated the account of the first Dutch voyage to the East Indies under Cornelis de Houtman, 1595 to 1597. That account was first printed in Amsterdam in 1598.",
 [R("Wilde vijgenboom van het eiland Maio (Kaapverdische eilanden) en aloë's, 1596-1597."),R('het reisverslag van de Eerste Schipvaert van Cornelis de Houtman naar Oost-Indië in 1595-1597'),R('Cornelis Claes, Amsterdam 1598')],None,None,'',None),
('rk','200488794','The Five Ships off Praia, 1598','De vijf schepen voor Praia, 1598','','1617–19',1618,'Cabo Verde (Praia, Santiago)','Etching and engraving','14 × 18.1 cm','',PR,IN,'SS','Yearning',152,
 'A black-and-white print looking down on a bay between steep cliffs: five sailing ships ride the waves, a whale surfaces at left, and on the plateau above stands a walled town labelled Praia with soldiers drawn up beside it. Feel: lively, map-like, adventurous.',
 'cape verde, cabo verde, praia, santiago, ships, bay, cliffs, whale, 1598, mahu, de cordes, sebald de weert, voyage, strait of magellan, engraving',
 "Five ships ride in a bay between steep cliffs, with the town of Praia on the plateau above. The Rijksmuseum's record says it shows their fight with the Portuguese in the Cape Verde Islands on 3 September 1598. It names them: Het Geloof, De Liefde, De Trouw, De Hoop and De Blijde Boodschap. The print copies a plate from the account of that voyage.",
 [R('De vijf schepen voor Praia op de Kaapverdische eilanden en de gevechten met de Portugezen op 3 september 1598. De schepen waren genaamd: Het Geloof, De Liefde, De Trouw, De Hoop en De Blijde Boodschap.'),R('Kopieën naar de oorspronkelijke illustraties in het verslag van de Reis door de Straat van Magalhaes naar Oost-Indië door Sebald de Weert onder Mahu en De Cordes in 1598-1600.')],None,None,'',None),
('rk','200100077','One Cent of the Sultanate of Brunei','Sultanaat Brunei, cent,1304 [= 1886]','','1886 (AH 1304)',1886,'Brunei','Bronze','Diameter 2.9 cm','',CO,EA,'MG','Yearning',140,
 'Both faces of a dark bronze coin on grey: one has a five-pointed star in a hatched circle ringed with Arabic script, the other a large numeral 1 ringed with the words Sultanate of Brunei and the date 1304. Feel: small, worn, plain.',
 'brunei, coin, cent, star cent, duit bintang, 1886, 1304, sultan hashim, bronze, numismatics, borneo, arabic script',
 "Both sides of a bronze coin are shown. One has a five-pointed star in a hatched circle, ringed with Arabic lettering and the year 1304; the other has the figure 1. The Rijksmuseum reads the Islamic year as 1886. The coin is known as the star cent, after the star on its face. It was the last Brunei coin issued before Straits Settlements money came in.",
 [R('Voorzijde: binnen gearceerde cirkel vijfpuntige ster. In omschrift Arabische lettertekens en jaartal:1304. Keerzijde: binnen cirkel waarde-aanduiding: I .'),R('Title: Sultanaat Brunei, cent,1304 [= 1886].'),W('Brunei dollar',"The last coin to be issued before the introduction of the Straits Settlements currency was the 'Duit Bintang', otherwise known as the 'Star coin' or the 'Star Cent'."),W('Brunei dollar','It is called the Star coin because of the star imprinted on the obverse of the coin.')],None,None,' The Rijksmuseum holds the coin on loan from the Koninklijk Oudheidkundig Genootschap. Wikipedia says the star cent was minted in Birmingham in 1887 and calls it copper; the label keeps the museum\'s bronze and 1886.',None),
('c',1,'Wassu Stone Circles','','','Between the 3rd century BCE and the 16th century',1000,'Gambia (Wassu)','Laterite','','',SC,IN,'GD','Sublime',156,
 'Rust-red stone pillars stand in a ring on bare sandy ground, some upright and some fallen, with more circles of stones behind them across a dry plain under a pale blue sky. Small rocks are piled on the tops of the pillars. Feel: ancient, dry, silent.',
 'gambia, wassu, stone circles, senegambian stone circles, megaliths, monoliths, laterite, world heritage, archaeology, monument, red stone',
 "Red stone pillars stand in a ring on sandy ground, with more circles behind them. Small rocks are piled on their tops. These are the stone circles at Wassu in the Gambia. The stones were cut from laterite quarries with iron tools. Researchers are not certain when the circles were built; the accepted range runs from the 3rd century BCE to the 16th century CE.",
 [R('Wassu stone circles, Gambia'),W('Senegambian stone circles','The stones were extracted from laterite quarries using iron tools'),W('Senegambian stone circles','Researchers are not certain when these monuments were built, but the generally accepted range is between the 3rd century [[Common Era|BCE]] and the 16th century [[Common Era|CE]].')],'Senegambian stone circles',by('Radosław Botev for Fundacja Nomos','CC BY 3.0 PL','monument'),' Photographed in February 2007.',SITE),
('c',4,'Two Monoliths at Wassu','','','Between the 3rd century BCE and the 16th century',1000,'Gambia (Wassu)','Laterite','','',SC,IN,'GD','Sublime',154,
 'Two tall, pitted, rust-red stone pillars lean slightly apart, each with a handful of small rocks on its flat top and boulders at its foot. More pillars stand in dry grass behind. Feel: weathered, warm, monumental.',
 'gambia, wassu, monoliths, stone circles, senegambian stone circles, megaliths, laterite, pillars, archaeology, monument, red stone',
 "Two tall red stone pillars stand side by side, with small rocks placed on their tops. More pillars stand in the dry grass behind. They belong to the stone circles at Wassu in the Gambia. Pillars like these were made cylindrical or polygonal and average two metres high and seven tons. Burial mounds near Wassu have been dated to AD 927 to 1305.",
 [R('Two monolithes in Wassu/The Gambia'),W('Senegambian stone circles','identical pillars were made, either cylindrical or polygonal, with averages at two meters high and weighing seven tons'),W('Senegambian stone circles','Burial mounds near the Wassu complex have been dated to AD 927–1305')],'Senegambian stone circles',by('Ikiwaner','CC BY-SA 3.0','monument')+BS,' Photographed in March 2008.',SITE),
('c',6,'Painted Doorway of a House in Oualata','','','Photographed 2008',2008,'Mauritania (Oualata)','Painted earth plaster','','',PA,IN,'MG','Yearning',156,
 'A red-brown mud wall with a doorway framed in white plaster and fine dark red line patterns. On each side is a large round medallion painted in bright blue, green and yellow knotwork. Sand has drifted against the foot of the wall. Feel: bold, sunlit, handmade.',
 'mauritania, oualata, walata, doorway, door, house, wall painting, medallion, geometric, pattern, earth architecture, banco, sahara, red, blue',
 "A doorway in a red earth wall is framed in white plaster covered with fine line patterns. A large round medallion in blue, green and yellow is painted on each side. This is the entrance to a house in Oualata, Mauritania. The town's sandstone buildings are coated with banco, and some are decorated with geometric designs. Oualata became a UNESCO World Heritage Site in 1996.",
 [R('Entrance to a house in Oualata, Mauritania'),W('Oualata','The sandstone buildings are coated with [[banco (building material)|banco]] and some are decorated with geometric designs.'),W('Oualata','It was made a UNESCO World Heritage Site in 1996')],'Oualata',by('c.hug (Flickr)','CC BY-SA 2.0','house front')+BS,' The painting is undated and is renewed by the householders; the date on the label is the photograph\'s. Taken as traditional pattern work on a building, photographed under a free licence; flagged to Paul as the one kind of work in this round that is not old.',SITE),
('c',10,'Decorated Window Surround, Oualata','Oualata Decorative Secondary Entrance','','Photographed 2012',2012,'Mauritania (Oualata)','Moulded and painted earth plaster','','',PA,IN,'MG','Yearning',152,
 'A small wooden shutter with round metal studs, set in a red-brown mud wall and framed by a thick white plaster border of diamonds, topped with a curling openwork crest like a crown. Feel: crisp, warm, ornamental.',
 'mauritania, oualata, walata, window, shutter, door, plaster, ornament, crest, geometric, earth architecture, banco, sahara, red, white',
 "A wooden shutter with metal studs is set in a red earth wall. A white plaster border of diamonds frames it, with a curling crest on top. The photograph was taken in Oualata, Mauritania. The town is known for its decorated vernacular architecture. Its sandstone buildings are coated with banco.",
 [R('Oualata Decorative Secondary Entrance'),W('Oualata','is known for its highly decorative [[vernacular architecture]]'),W('Oualata','The sandstone buildings are coated with [[banco (building material)|banco]]')],'Oualata',by('Kurt Dundy','CC BY 3.0','house front'),' The decoration is undated; the date on the label is the upload of the photograph. The Commons title calls it a secondary entrance; it is described here from what the picture shows.',SITE),
('c',20,'Necklace of Sea Urchin Spines, Palau','','','1912',1912,'Palau','Sea urchin spines and cord','','Museum Fünf Kontinente, Munich',CO,IN,'MG','Yearning',150,
 'A ring of some sixty thick, tapered spines, striped tan and brown, strung side by side so they fan outward like rays, with a knot of twisted cord at the top. It hangs on an orange-red display panel. Feel: prickly, sunlike, tactile.',
 'palau, necklace, sea urchin spines, jewellery, adornment, micronesia, oceania, pacific, ethnographic, munich',
 "Dozens of thick striped spines are strung side by side so that they fan out in a ring. A knot of twisted cord closes it at the top. The necklace is made of sea urchin spines and comes from Palau. The museum's display dates it 1912. It was photographed in the Oceania galleries of the ethnological museum in Munich.",
 [R('Necklace made of sea urchin spines, Palau, 1912.'),R('Exhibit in the Oceanic collection of the Staatlichen Museums für Völkerkunde München')],None,by('Daderot','released to the public domain','object'),' The file names the museum by its former name, the Staatliches Museum für Völkerkunde München; it is now the Museum Fünf Kontinente.',None),
('c',21,'Toluk, Turtle-Shell Dish, Palau','Palau, belauan, ornamento femminile toluk, in guscio di tartaruga, 1890-1910 ca','','c. 1890–1910',1900,'Palau','Turtle shell','','',CO,IN,'MG','Yearning',150,
 'A shallow oval dish of translucent amber turtle shell mottled with dark brown patches, with small pointed lugs at its ends and sides. It is shown against a plain grey-brown wall. Feel: glossy, warm, quiet.',
 'palau, belau, toluk, turtle shell, tortoiseshell, dish, tray, women, micronesia, oceania, pacific',
 "A shallow oval dish of mottled amber and brown turtle shell has small pointed lugs at its ends. The photographer's caption calls it a toluk from Palau, a woman's ornament in turtle shell of about 1890 to 1910. It was photographed in November 2023 at a temporary exhibition in the National Museum of Qatar.",
 [R('Commons file: Palau, belauan, ornamento femminile toluk, in guscio di tartaruga, 1890-1910 ca.jpg'),R('Temporary exhibitions in the National Museum of Qatar'),R('date=2023-11-04')],None,by('Francesco Bini (Sailko)','CC BY-SA 4.0','object')+BS,' The file does not name the lender; the identification and date are the photographer\'s caption, in Italian.',None),
('c',26,'Engraved Calabash Bottle, Equatorial Guinea','Botella de calabaza, Guinea Ecuatorial','','Undated',1900,'Equatorial Guinea','Calabash, engraved','Height 26 cm, diameter 18 cm','Museo Nacional de Antropología, Madrid',CO,IN,'MG','Yearning',152,
 'A round-bellied gourd bottle with a tall straight neck, its yellow-tan skin engraved all over with bands of triangles, zigzags, cross-hatching and leaf shapes darkened in the cuts. It sits in a yellow-green display case. Feel: warm, patterned, handmade.',
 'equatorial guinea, calabash, gourd, bottle, engraved, geometric, pattern, vessel, madrid, anthropology',
 "A round gourd bottle with a tall neck is engraved all over with bands of triangles, zigzags and cross-hatching. The record calls it a calabash bottle from Equatorial Guinea. It is 26 centimetres high and is kept in the Museo Nacional de Antropología in Madrid, inventory CE11295. The file gives no date for it.",
 [R('Calabash bottle, Equatorial Guinea'),R('{{size|unit=cm|height=26|diameter=18}}'),R('accession number =CE11295'),R('Institution:Museo Nacional de Antropología (España)')],None,"The bottle is a traditional object; the photograph is its uploader's own work, released on Wikimedia Commons for any use with attribution (credit as shown on the file page).",' The object is undated in the file; the timeline year is a rough placing.',None),
('c',33,'Tais (Woven Cloth), East Timor','Textile, East Timor','','Undated',1900,'Timor-Leste','Woven cotton','','Museu do Oriente, Lisbon',TX,EA,'MG','Yearning',150,
 'A wide cloth hung from a rod against black, woven in narrow vertical stripes of gold, orange, red and pink with darker patterned bands and a knotted fringe along the bottom. Feel: glowing, dense, warm.',
 'timor-leste, east timor, tais, textile, weaving, cloth, stripes, ikat, fringe, museu do oriente, lisbon',
 "A wide cloth hangs from a rod, woven in narrow stripes of gold, orange and red with darker patterned bands. A knotted fringe runs along the bottom. It is a textile from East Timor shown in the Museu do Oriente in Lisbon. Tais is the traditional weaving made by the women of East Timor. The cloths are used for ceremonial dress, as gifts of respect and in the home.",
 [R('Exhibit in the Museu do Oriente - Lisbon, Portugal.'),R('[[Category:Tais]]'),W('Tais',"cloth is a form of traditional [[weaving]] created by the women of [[East Timor]]"),W('Tais','tais weavings are used for ceremonial adornment, sign of respect and appreciation towards guests, friends, relatives, home decor, and personal apparel')],None,by('Daderot','CC0','cloth'),' The file gives no date or fibre: "This work is old enough so that it is in the public domain." The medium is from the look of the cloth and the Tais article; the timeline year is a rough placing.',None),
('c',35,'Three Kabiyé Statues, Togo','Trois statues provenant du Togo','','c. 1910',1910,'Togo','Wood','','Musée africain de Lyon',SC,IN,'GD','Dread',154,
 'Three weathered wooden figures stand against a dark red wall: a tall, stooped man with a heavy cracked head and long hanging arms, and two smaller figures with round heads and narrow bodies, one a woman. The wood is grey and eroded. Feel: gaunt, watchful, old.',
 'togo, kabye, kabiye, kabré, statues, figures, wood, sculpture, lyon, west africa, weathered',
 "Three weathered wooden figures stand in a row, one tall and stooped with long arms, two smaller. The photographer's caption says they come from Togo and date from about 1910. It gives them to the Kabiyé but notes that their style recalls Lobi work. The Kabye live in the north central mountains and northern plains of Togo. The figures were photographed in the Musée africain in Lyon.",
 [R('Trois statues provenant du Togo, vers 1910. Elles appartiennent à la culture Kabiyé ( ou Kabyé ) mais leur style rappelle les oeuvres de la culture Lobi. Musée africain à Lyon.'),W('Kabye people','are a people living in the north central mountains and northern plains of [[Togo]]')],None,by('Vassil','released to the public domain','sculpture'),' The identification is the photographer\'s caption, not a museum record.',None),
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
       'iconicScore':score,'searchTags':(f"{tags}, {t.lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries12','mgHint':MG[mm] if not mg else mg,'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    w0.update(w); w=w0
    if crop: w['crop']=crop
    if dims: w['dimensions']=dims
    if torig and torig!=t: w['titleOriginal']=torig
    w['auditNote']=("One work for every nation, round twelve, 15 Dec 2026: chosen by eye for a country the site held no artwork from. Label details from "+how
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
    with open('/home/claude/vis/desc/countries12.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
