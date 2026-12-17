# Maps and charts.
def pd(why): return f"Public domain: {why} (Wikimedia Commons: {{lic}}). Free to use."
D.update(mm=DI,mg='Map & Chart',kind='map, chart, cartography',mr=EU,gf='Full-Bleed Color')

E('C0','Figurative Map of the Losses of the French Army in the Russian Campaign, 1812–1813','Charles Joseph Minard','1869',1869,'',
  "A statistical chart on pale paper. A wide tan band runs left to right across a faint map and thins as it goes; a narrow black band doubles back beneath it. A line graph of temperatures runs along the bottom, joined to the black band by thin vertical lines. French captions.",
  "napoleon, russia 1812, moscow, retreat, flow map, statistics, infographic, data visualization, information design, army, winter, minard",
  "The width of the band is the size of Napoleon's army, at one millimetre for every ten thousand men. The pale band is the march into Russia in 1812 and the black band is the way back, with the temperature charted below. Minard had retired as an inspector general of bridges and roads in 1851. He published this in Paris on 20 November 1869.",
  [W('Charles Joseph Minard','at a rate of one millimeter for every ten thousand men'),W('Charles Joseph Minard','The red designates the men who enter Russia'),W('Charles Joseph Minard','He retired in 1851'),R('Published November 20, 1869')],
  'RW','Melancholy',250,region='France (Paris)',rights=pd('Charles Joseph Minard died in 1870'),orig="Carte figurative des pertes successives en hommes de l'Armée Française dans la campagne de Russie 1812–1813")

E('C1','Map of the Cholera Deaths around Broad Street, Soho','John Snow','1854',1854,'',
  "A black and white street map of part of London. Small black bars are stacked along the house fronts, thickest around one street at the centre. Street names are engraved along each road.",
  "cholera, london, soho, epidemic, disease map, epidemiology, public health, data visualization, statistics, pump, medicine",
  "Each black bar is a death from cholera in Soho in 1854, stacked at the house where it happened. The bars gather around the water pump on Broad Street. When the epidemic had passed, officials put the pump's handle back and rejected Snow's theory that the water carried the disease.",
  [R('Cholera cases are highlighted in black, showing the clusters of cholera cases (indicated by stacked rectangles)'),W('1854 Broad Street cholera outbreak','government officials replaced the Broad Street pump handle'),W('1854 Broad Street cholera outbreak',"afterwards they rejected Snow's theory")],
  'SD','Resolve',245,region='England (London)',gf='Line & Cut',rights=pd('John Snow died in 1858'))

E('C2','Leo Belgicus (The Low Countries as a Lion)','Claes Janszoon Visscher','1630',1630,'',
  "A hand-coloured engraved map in which the Low Countries fill the body of a lion, shown side-on with its tongue out and one paw raised. Towns, rivers and province borders cover its body. The title LEO BELGICUS runs across the top and ships sail the sea around it.",
  "netherlands, belgium, dutch, lion, map as animal, pictorial map, heraldry, eighty years' war, engraving, 17th century",
  "The Low Countries are drawn as a lion. The first map of this kind was drawn by Michaël Eytzinger in 1583, while the Netherlands were fighting the Eighty Years' War. The lion came from the coats of arms of several of the provinces. This is Visscher's version, in a printing of 1630.",
  [W('Leo Belgicus','The earliest Leo Belgicus was drawn by the [[Austria]]n [[cartographer]] [[Michaël Eytzinger]] in 1583'),W('Leo Belgicus','The motif was inspired by the heraldic figure of the lion'),R('Visscher C.J. - Gerritsz'),R('1630')],
  'DB','Resolve',215,region='Netherlands (Amsterdam)',rights=pd('a print of 1630'))

E('C4','Kunyu Wanguo Quantu (Map of the Ten Thousand Countries of the Earth)','After Matteo Ricci, Zhong Wentao and Li Zhizao','about 1604',1604,'',
  "A very wide world map on an oval projection, painted in soft yellows, greens and pinks, with China near the centre and the Americas at the right. The seas are covered in fine wave lines and scattered with ships and sea creatures. Columns of Chinese text fill the margins.",
  "china, world map, jesuit, ming dynasty, japan, chinese characters, oval projection, impossible black tulip, wanli emperor, east asia",
  "This is a coloured Japanese copy of the world map that the Jesuit Matteo Ricci printed in Beijing in 1602 with Zhong Wentao and Li Zhizao. The Wanli Emperor had asked for it. The copy adds Japanese phonetic signs beside foreign place names, and two islands of gold and silver that Ricci's map does not have.",
  [R('copy of the 1602 map'),R('This digitalization of the map is of a Japanese export copy of the original Chinese version, with phonetic annotations'),R('have been added to Ricci\'s original'),W('Kunyu Wanguo Quantu','upon request of [[Wanli Emperor]] in Beijing, 1602'),W('Kunyu Wanguo Quantu','Zhong Wentao')],
  'GD','Sublime',235,region='Japan',mr=AS,rights=pd('a map of the early 1600s'))

E('C5','Cantino Planisphere','Maker unknown (Portuguese)','1502',1502,'',
  "A large hand-drawn sea chart of the world on vellum. Africa is at the centre with flags and a castle, Brazil at the left has green trees and red parrots, and a web of compass lines crosses the whole sheet. A blue vertical line runs down through the Atlantic.",
  "portugal, age of discovery, nautical chart, portolan, brazil, africa, tordesillas, world map, exploration, parrots, vellum",
  "A Portuguese chart of the world as it was known in 1502, with the newly reached coast of Brazil at the left. It is named after Alberto Cantino, an agent of the Duke of Ferrara, who smuggled it out of Portugal to Italy that year. It is 220 centimetres wide and is kept in Modena.",
  [W('Cantino planisphere',"who successfully smuggled it from [[Portugal]] to [[Italy]] in 1502"),W('Cantino planisphere','It measures {{cvt|220|x|105|cm}}'),R('Biblioteca Estense Universitaria, Modena, Italy')],
  'SS','Sublime',240,region='Portugal (Lisbon)',museum='Biblioteca Estense Universitaria, Modena',rights=pd('a map of 1502'))

E('C6','Plan of Rome (La Topografia di Roma, the small plan)','Giovanni Battista Nolli','1748',1748,'Engraving',
  "An engraved plan of Rome seen from directly above, the city a dense grey mass inside its walls with the Tiber winding through it. Around the plan are drawn ruins, a column, statues and scrolls carrying the title and the key.",
  "rome, city plan, figure ground, urban design, architecture, nolli map, ichnographic plan, 18th century, italy, engraving",
  "Nolli began surveying Rome in 1736 and published his plan in 1748 on twelve copper plates. This is the smaller version, on one sheet. The survey was commissioned by Pope Benedict XIV.",
  [W('Giambattista Nolli','which he began surveying in 1736 and engraved in 1748'),W('Giambattista Nolli','The map is composed of 12 copper plate engravings'),W('Giambattista Nolli','the commission of [[Pope Benedict XIV]] to survey Rome'),R('dalla maggiore in questa minor tavola')],
  'MG','Resolve',220,region='Italy (Rome)',gf='Line & Cut',museum='Bibliothèque nationale de France, Paris',dims='46 × 67 cm',rights=pd('Giovanni Battista Nolli died in 1756'))

E('C7','A Delineation of the Strata of England and Wales, with Part of Scotland','William Smith','1815',1815,'',
  "A tall map of England, Wales and southern Scotland, hand-coloured in bands of pink, brown, grey, yellow and green that sweep from north-east to south-west. Each colour is deepest along one edge and fades across the band.",
  "geology, strata, geological map, england, wales, rocks, science, hand coloured, earth science, 19th century",
  "This is the first geological map of Britain, published by William Smith in 1815. Each colour is a layer of rock. Smith had learned the order of the layers from coal mines and from the cuttings dug for canals. He was later ruined and spent time in a debtors' prison.",
  [R('The first geological map of Britain, published by William Smith in 1815'),W('William Smith (geologist)','observations of the strata exposed by canal excavations'),W('William Smith (geologist)',"Financially ruined, Smith spent time in [[debtors' prison]]")],
  'MG','Resolve',235,region='England',rights=pd('William Smith died in 1839'))

E('C9','Exports and Imports to and from Denmark and Norway from 1700 to 1780','William Playfair','1786',1786,'',
  "An engraved line graph with a grid. Two lines, one pink and one yellow, cross near the middle; the space between them is tinted and lettered BALANCE AGAINST on the left and BALANCE in FAVOUR of ENGLAND on the right. Years run along the bottom.",
  "line graph, chart, statistics, trade, economics, data visualization, infographic, time series, 18th century, england",
  "One line is England's imports from Denmark and Norway and the other its exports to them, year by year. It comes from the atlas of 1786 in which Playfair introduced the line chart, the area chart and the bar chart for economic data.",
  [R('William Playfair (1786)'),R('Time series graph of trade balances'),W('William Playfair','in 1786 he introduced the [[line chart|line]], [[area chart|area]] and [[bar chart]] of economic data')],
  'MG','Resolve',225,region='England (London)',rights=pd('William Playfair died in 1823'))

E('C10','A New Chart of History','Joseph Priestley','1769',1769,'',
  "A wide printed chart ruled with a time scale along the top and bottom. Horizontal coloured bands of different lengths, labelled with the names of empires and peoples, are stacked in rows; a broad green band lettered ROMAN EMPIRE crosses the middle.",
  "timeline, history, empires, infographic, chart, chronology, education, 18th century, data visualization, roman empire",
  "Each coloured band is an empire, and its length is how long it lasted. Priestley published the chart in 1769, four years after his Chart of Biography, as an aid for students. The printed dedication is to Benjamin Franklin.",
  [R('To Benjamin Franklin LLD. FRS. This Chart In Testimony'),W('A New Chart of History','In 1769, 18th-century British'),W('A New Chart of History',"''[[A Chart of Biography|Chart of Biography]]'' (1765)"),W('A New Chart of History','Priestley believed these charts would allow students')],
  'GD','Resolve',220,region='England',rights=pd('Joseph Priestley died in 1804'))

E('C12','Ebstorf Map','Maker unknown (German)','about 1235',1235,'Goatskin parchment',
  "A circular medieval world map crowded with small buildings, animals, rivers and red and black lettering on a parchment ground. A head appears at the top, hands at either side and feet at the bottom, as if a figure stood behind the world. Jerusalem is a gold square at the centre.",
  "mappa mundi, medieval map, world map, jerusalem, christ, middle ages, germany, convent, t and o map, lost artwork, parchment",
  "A world map centred on Jerusalem, with east at the top. The head of Christ is at the top, his hands at either side and his feet at the bottom. It was found in a convent at Ebstorf in northern Germany. The original was destroyed in 1943 in the bombing of Hanover, so it is known from copies and photographs.",
  [W('Ebstorf Map','centered on [[Jerusalem]] with east at the top'),W('Ebstorf Map','The head of Christ was depicted at the top of the map, with his hands on either side and his feet at the bottom'),W('Ebstorf Map','The map was found in a convent in [[Ebstorf]], northern Germany'),W('Ebstorf Map','The original was destroyed in 1943'),R('Ziegenpergament')],
  'GD','Sublime',235,region='Germany (Ebstorf)',rights=pd('a map of about 1235'),an="The picture shows a reconstruction, since the original was destroyed in 1943.")

E('C13','Psalter World Map','Maker unknown (English)','about 1265',1265,'',
  "A small painted page from a manuscript. Christ stands at the top holding an orb, flanked by two angels swinging censers, against a deep blue ground. Below him is a round green world packed with tiny buildings and names, with a red sea at the upper right and two dragons at the foot.",
  "mappa mundi, medieval map, world map, jerusalem, christ, angels, illuminated manuscript, psalter, england, middle ages, dragons",
  "A small world map painted in a book of psalms, now in the British Library. Jerusalem is at the centre and the Red Sea is coloured red at the upper right. Henry III had a large world map painted at Westminster Palace, and this may be a copy of one like it.",
  [W('Psalter world map','[[Jerusalem]] is at the centre of the map; the [[Red Sea]] can be seen coloured red at upper right'),W('Psalter world map',"is a small [[mappa mundi]] from the 13th century, now in the [[British Library]]"),W('Psalter world map','commissioned by [[Henry III of England|Henry III]]'),R('Probably a copy of the map that adorned King Henry III bed chamber')],
  'GD','Sublime',225,region='England (London)',museum='British Library, London',rights=pd('a manuscript of about 1265'))

E('C14',"Fool's Cap Map of the World",'Maker unknown (signed Epichtonius Cosmopolites)','about 1580–1590',1585,'Engraving',
  "An engraving of a jester in a cap with bells and ass's ears, holding a staff topped with a ball. Where his face should be there is a map of the world. Latin mottoes are lettered on the cap, the shoulders and a row of medallions across his chest.",
  "jester, fool, world map, vanity, satire, folly, map as face, engraving, 16th century, memento, allegory, cartographic curiosity",
  "A jester's face has been replaced by a map of the world. Nobody knows who made it. It was engraved some time between 1580 and 1590 and carries only a made-up name.",
  [W("Fool's Cap Map of the World",'created by an unknown artist sometime between 1580 and 1590'),W("Fool's Cap Map of the World",'The engraving takes the form of a court jester with the face replac'),R('Epichtonius Cosmopolites (pseudonym)')],
  'GD','Dark Humor',235,region='Europe',museum='Bibliothèque nationale de France, Paris',dims='36 × 48 cm',rights=pd('a print of about 1580 to 1590'))

E('C15','Map of Tendre (Carte de Tendre)','Attributed to François Chauveau','1654',1654,'Engraving',
  "A hand-coloured engraved map of an invented country. A river runs up the middle between small towns and woods to a sea at the top; a lake lies at the right and a rough sea with rocks at the left. A few figures stand in the lower corner.",
  "love, allegory, imaginary map, map of the heart, précieuses, french literature, 17th century, salon, novel, romance, scudéry",
  "A map of an invented country called Tendre, which lays out the way to love. Its towns have names such as Tendre-sur-Inclination and Tendre-sur-Estime. The engraving appeared in the first part of Madeleine de Scudéry's novel Clélie, which came out from 1654.",
  [W('Map of Tendre',"It appeared as an engraving (attributed to [[François Chauveau]]) in the first part of [[Madeleine de Scudéry]]'s 1654-61 novel ''Clélie''"),W('Map of Tendre','The map represents the path towards love'),W('Map of Tendre',"''Tendre-sur-Inclination'', or ''Tendre-sur-Estime''")],
  'MG','Yearning',220,region='France (Paris)',museum='Bibliothèque nationale de France, Paris',rights=pd('François Chauveau died in 1676'))

E('C16','A New and Correct Chart Shewing the Variations of the Compass in the Western and Southern Oceans','Edmond Halley','1702',1702,'',
  "A hand-coloured sea chart of the Atlantic, with the Americas in yellow at the left and Africa in pink at the right. Curved lines sweep across the open ocean. Two decorated cartouches with figures and palm trees sit on the land.",
  "atlantic ocean, magnetism, compass, isogonic lines, navigation, sea chart, science, astronomy, halley, 18th century, thematic map",
  "The curved lines join the places where a compass needle is off true north by the same amount. Halley's chart of 1701 was the first to show such lines. This printing is from a sea atlas of 1702.",
  [R("''New and Correct Chart Shewing the Variations of the Compass'' (1701), the first chart to show lines of equal"),R('Plate 22 from Mount & Page\'s 1702 "Atlas Maritimus Novus, or the New Sea-Atlas."')],
  'SS','Resolve',215,region='England (London)',rights=pd('Edmond Halley died in 1742'))

E('C17','World Map from the Book of Roger','After Muhammad al-Idrisi','1456 copy of a map of 1154',1456,'',
  "A circular world map on cream paper. A dark blue sea rings the land and pushes into it in long gulfs; mountains are small coloured humps and a cluster of them at the top feeds branching rivers. South is at the top, so Africa fills the upper half.",
  "islamic cartography, arabic, world map, sicily, roger ii, medieval map, south up, al-idrisi, tabula rogeriana, manuscript",
  "South is at the top. The geographer al-Idrisi finished his atlas of the known world in 1154 for Roger II, the Norman king of Sicily, who had commissioned it in 1138. This copy was made by hand in 1456.",
  [W('Tabula Rogeriana','is an atlas commissioned by the Norman King [[Roger II of Sicily|Roger II]] in 1138'),W('Tabula Rogeriana','[[Muhammad al-Idrisi]] in 1154'),R('1456 A.D.')],
  'GD','Sublime',230,region='Sicily (Palermo)',mr=EU,rights=pd('a manuscript of 1456'))

E('C18',"The Road from London to the Land's End (Britannia, Plate 1)",'John Ogilby','1675',1675,'Engraving',
  "An engraved road map drawn as six scrolls hanging side by side, each carrying a strip of road with its hills, bridges, towns and a compass rose. A cartouche at the top holds the title, with figures and surveying tools around it.",
  "road map, strip map, england, cornwall, travel, atlas, surveying, 17th century, engraving, wayfinding, route",
  "The road runs up each scroll in turn, from Cornhill in London towards Cornwall. It is from Britannia, the first road atlas of England and Wales to be based on survey and drawn to scale. The atlas has a hundred strip maps like this. Ogilby had earlier been a dancing master.",
  [R('Comencing at the Standard in Cornhill and Extending to Senan in Cornwall'),W('John Ogilby',"is the first [[road atlas]] of England and Wales to be based on surveys and measurements, and drawn to scal"),W('John Ogilby','The work contains 100 strip road maps'),W('John Ogilby','dancing master')],
  'MG','Resolve',215,region='England (London)',gf='Line & Cut',rights=pd('John Ogilby died in 1676'))

E('C19','Nautical Chart of West Africa (Atlas of 1571)','Fernão Vaz Dourado','1571',1571,'',
  "A painted sea chart of the bulge of West Africa in gold, with place names written at right angles to the coast. Shields with coats of arms and blue and red banners stand on the land, compass roses sit in the sea, and a decorated border frames the sheet.",
  "portolan, sea chart, africa, portugal, age of discovery, illuminated, heraldry, compass rose, navigation, atlas, goa",
  "A chart of the north-western coast of Africa from an atlas drawn in 1571, now in the Torre do Tombo national archive in Lisbon. Vaz Dourado was a Portuguese mapmaker born in Goa about 1520.",
  [R('integrante de um atlas desenhado em 1571, atualmente no Arquivo Nacional da Torre do Tombo (ANTT) em Lisboa'),W('Fernão Vaz Dourado','depicting the northwestern coast of Africa'),W('Fernão Vaz Dourado',"({{Circa|1520}} in [[Goa]]")],
  'SS','Sublime',215,region='Portugal',museum='Arquivo Nacional da Torre do Tombo, Lisbon',rights=pd('a chart of 1571'))

E('C23','London Underground Railways Map','Maker unknown','1908',1908,'',
  "A printed map of central London with the railway lines drawn in thick coloured strokes over a faint street plan: red, blue, green, yellow, brown and black. The word UNDERGROUND is lettered large across the top and a key to the lines sits in the upper left corner.",
  "tube map, london underground, subway map, transit map, metro, transport design, wayfinding, edwardian, railway, city",
  "A map of London's underground railways published in 1908 by the Underground Electric Railways Company together with four other companies. The lines follow their true routes over the streets. The first diagram of the system, by Harry Beck, was designed in 1931.",
  [W('Tube map','published in 1908 by the [[Underground Electric Railways Company of London]] (UERL) in conjunction with four other underground'),W('Tube map','The first schematic Tube map was designed by [[Harry Beck]] in 1931')],
  'MG','Resolve',225,region='England (London)',rights=pd('published in 1908 with no named maker'))

E('C24','The Pythagorean Theorem (The First Six Books of the Elements of Euclid, Book I, Proposition XLVII)','Oliver Byrne','1847',1847,'',
  "A two-page spread of a geometry book printed in black, red, yellow and blue. On the left a right-angled triangle carries a coloured square on each side. Small coloured shapes and lines stand in for letters inside the sentences of the proof.",
  "geometry, euclid, pythagoras, mathematics, primary colours, book design, diagram, victorian, typography, triangle, squares",
  "The proof of the Pythagorean theorem from Byrne's edition of Euclid, published in 1847. The squares on the sides of the triangle are printed in red, yellow, blue and black. The same colours replace the letters in the proof.",
  [R('Oliver Byrne 1847 The First Six Books of The Elements of Euclid'),R('Pythagoras')],
  'GD','Resolve',235,region='England (London)',rights=pd('Oliver Byrne died in 1880'))

E('C25','Diagram of the Causes of Mortality in the Army in the East','Florence Nightingale','1858',1858,'',
  "Two circular diagrams on a pale sheet, each made of twelve wedges of different lengths tinted blue, pink and grey. The right-hand one is much larger, and a dotted line joins the two. A block of explanatory text sits at the lower left.",
  "statistics, crimean war, nursing, rose diagram, coxcomb, polar area chart, data visualization, public health, infographic, hospital",
  "Each wedge is a month of the Crimean War, and its area is the number of soldiers who died. Nightingale published it in 1858. This kind of chart, a polar area diagram, is also called the Nightingale rose.",
  [R('This "Diagram of the causes of mortality in the army in the East" was published in'),R('Example of polar area diagram by {{w|Florence Nightingale}} (1820–1910)'),W('Florence Nightingale','also called the Nightingale rose diagram')],
  'SD','Resolve',245,region='England (London)',rights=pd('Florence Nightingale died in 1910'))

E('C26','Americae Nova Tabula','Willem Janszoon Blaeu','1617',1617,'Engraving, hand-coloured',
  "A hand-coloured engraved map of North and South America. A row of small city views runs along the top and columns of costumed figures stand down both sides. Ships and sea monsters fill the oceans.",
  "america, new world, dutch golden age, atlas, engraving, ships, sea monsters, hudson bay, costume figures, 17th century",
  "Blaeu's map of the Americas on a single sheet, which went into his atlases from 1617 onward with few corrections. It was one of the first popular maps to show the bay where Henry Hudson was cast adrift in 1611.",
  [R('it regularly appeared in Blaeu atlases from 1617 onward with few corrections'),R('The map was one of the first popular maps to show the bay where Henry Hudson was cast adrift in 1611')],
  'SS','Sublime',215,region='Netherlands (Amsterdam)',museum='University of Texas at Arlington Libraries',dims='36 × 46 cm',rights=pd('Willem Janszoon Blaeu died in 1638'))

E('C28','Map of Juan de la Cosa','Juan de la Cosa','1500',1500,'Ink and colour on parchment',
  "A hand-drawn world chart on a hide-shaped sheet of parchment. Europe, Africa and Asia are ochre, dotted with kings, tents, flags and compass roses; at the narrow end a deep green landmass curves around the sea.",
  "columbus, new world, americas, age of discovery, nautical chart, spain, portolan, parchment, exploration, caribbean, first map of america",
  "A chart of the world made in 1500 on two sheets of parchment joined together. It is 96 centimetres high and 183 wide. The green coast at the narrow end is the Americas. It is in the Naval Museum in Madrid.",
  [W('Map of Juan de la Cosa','World map made in 1500'),W('Map of Juan de la Cosa','drawn on two joined sheets of [[parchment]]'),W('Map of Juan de la Cosa','It measures 96 cm high by 183 cm wide'),W('Map of Juan de la Cosa','[[Museo Naval de Madrid|Naval Museum]] in Madrid')],
  'SS','Sublime',235,region='Spain',museum='Museo Naval, Madrid',dims='96 × 183 cm',rights=pd('Juan de la Cosa died in 1510'))

E('C29','World Map on a Double Heart-Shaped Projection','Oronce Finé','1531',1531,'Woodcut',
  "A black and white woodcut world map split into two heart-shaped halves that meet at the centre, one for the northern hemisphere and one for the southern. Leaf ornament fills the corners and a tablet of text sits at the bottom.",
  "cordiform projection, heart shaped map, world map, renaissance, woodcut, france, magellan, map projection, 16th century",
  "The world is drawn as two hearts, one for each hemisphere. Finé first published the map in 1531. It is the first to name the Strait of Magellan.",
  [R('Doppelherzförmige Weltkarte zuerst 1531'),R('und die Magellanstraße beschriftet')],
  'GD','Sublime',215,region='France (Paris)',gf='Line & Cut',rights=pd('Oronce Finé died in 1555'))

E('C35','Hollow Rhombicuboctahedron (De divina proportione)','After Leonardo da Vinci','1509',1509,'Woodcut',
  "A woodcut of a geometric solid built like an open frame of square and triangular faces, shaded so that the bars look like wood. It hangs from a short cord at the top of the page.",
  "geometry, polyhedron, leonardo da vinci, luca pacioli, mathematics, renaissance, golden ratio, solid, woodcut, divine proportion",
  "One of the solids that Leonardo da Vinci drew for Luca Pacioli's book De divina proportione, here from the edition printed in 1509. It has twenty-six faces and is drawn as an open frame so that the far side can be seen.",
  [R('Illustrations by Leonardo da Vinci, from Luca Pacioli\'s "De divina proportione", 1509 edition'),R('Vigintisex Basium Planum Vacuum')],
  'GD','Sublime',230,region='Italy (Venice)',gf='Line & Cut',rights=pd('a book of 1509'))
