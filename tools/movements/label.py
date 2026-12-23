#!/usr/bin/env python3
"""The movement line on the label (Paul, 7 Dec 2026: show it; everything that could have one should, and a work
without one must not look as if something is missing; then: be inclusive of other kinds of categories, groupings,
schools and movements, from around the world where they apply).

`movements` (movements.py, with world.py) is the wide, hidden list search reads. This writes `movement`, the one
line the label shows: at most a style or tradition, then a school, group, workshop or ware
("Rajput painting · Mewar school", "Ancient Greek art · Red-figure pottery", "Impressionism · Ten American Painters").

Rules:
 - Only names on the lists below are shown; anything else stays search-only.
 - STYLE is tried in order (the more specific first); if none fits, a FALLBACK period or civilisation is used
   (Ancient Egyptian, Islamic, Pre-Columbian, Medieval), never Gothic or Romanesque guessed from a date.
 - A broad European style shows only inside its years (LWIN), so a maker's late work does not carry his early style.
 - Mughal, Rajput, Pahari, Deccan and Kalighat painting show only when the word or a court is in the maker line,
   title, region or culture line; a Rajput or Pahari court school brings its tradition with it.
 - BYHAND sets the style for makers whose Wikidata list misleads or is missing (a string; '' for none, a list to
   limit the styles to some years). Their groups still apply.

Run from the repo root after movements.py: python3 tools/movements/label.py [--apply] [--list]
"""
import json, re, sys, collections
sys.path.insert(0, 'tools/movements'); import world
APPLY = '--apply' in sys.argv
P = 'data/works.js'; s = open(P, encoding='utf8').read(); a0, b0 = s.index('['), s.rindex(']') + 1; d = json.loads(s[a0:b0])

STYLE = ['Cubo-Futurism', 'Suprematism', 'Constructivism', 'Rayonism', 'Futurism', 'Dada', 'Surrealism', 'Orphism', 'Vorticism',
  'Precisionism', 'Cubism', 'Fauvism', 'Magic realism', 'Art Deco', 'Naïve art', 'Outsider art (Art Brut)', 'Neo-Impressionism',
  'Expressionism', 'Art Nouveau', 'Jugendstil', 'Catalan modernism', 'Post-Impressionism', 'Symbolism', 'Pointillism', 'Divisionism', 'Tonalism', 'Luminism',
  'American Impressionism', 'Amsterdam Impressionism', 'Impressionism', 'Pictorialism', 'Straight photography', 'Social realism',
  'American scene painting', 'Regionalism', 'American realism', 'Realism', 'Aestheticism', 'Academic art', 'Orientalism', 'Gothic Revival',
  'German Romanticism', 'Romanticism', 'Neoclassicism', 'Rococo', 'Flemish Baroque', 'Dutch Golden Age painting', 'Italian Baroque',
  'Spanish Baroque', 'Spanish Golden Age', 'Baroque', 'Northern Mannerism', 'Mannerism', 'High Renaissance', 'Early Renaissance',
  'Proto-Renaissance', 'German Renaissance', 'Spanish Renaissance', 'French Renaissance', 'Florentine Renaissance', 'Italian Renaissance',
  'Northern Renaissance', 'Dutch and Flemish Renaissance painting', 'Early Netherlandish painting', 'Renaissance', 'International Gothic',
  'Shin-hanga', 'Nihonga', 'Yōga', 'Ukiyo-e', 'Literati painting',
  # traditions and cultures (world.py)
  'Mughal painting', 'Rajput painting', 'Pahari painting', 'Deccan painting', 'Kalighat painting', 'Company painting', 'Jain painting',
  'Persian painting', 'Safavid art', 'Timurid art', 'Qajar art', 'Ilkhanid art', 'Ottoman art', 'Mamluk art', 'Nasrid art', 'Seljuk art',
  'Abbasid art', 'Umayyad art', 'Fatimid art', 'Sasanian art', 'Achaemenid art', 'Assyrian art', 'Sumerian art', 'Scythian art', 'Luristan bronzes',
  'Gandhara art', 'Mathura art', 'Gupta art', 'Pala art', 'Chola bronzes', 'Tibetan Buddhist art', 'Newar art',
  'Khmer art', 'Cham art', 'Dvaravati art', 'Lan Na art', 'Classical Javanese art',
  'Benin court art', 'Ife art', 'Igbo-Ukwu', 'Nok culture', 'Yoruba art', 'Akan art', 'Kongo art', 'Luba art', 'Kuba art', 'Chokwe art', 'Dogon art',
  'Bamana art', 'Senufo art', 'Fang art', 'Bamum art', 'Kota reliquary art', 'Djenné terracotta', 'Ethiopian art', 'Coptic art', 'Nubian art',
  'Olmec art', 'Maya art', 'Aztec art', 'Teotihuacan', 'Zapotec art', 'Mixtec art', 'Classic Veracruz', 'Huastec art', 'West Mexican shaft tomb art',
  'Chupícuaro culture', 'Tlatilco culture', 'Moche culture', 'Nazca culture', 'Paracas culture', 'Chavín culture', 'Wari culture', 'Tiwanaku',
  'Chimú culture', 'Sicán culture', 'Recuay culture', 'Chancay culture', 'Inca art', 'Coclé culture', 'Diquís culture', 'Nicoya culture',
  'Muisca art', 'Tolima culture', 'Sinú culture', 'Taíno art', 'Spanish colonial art',
  'Plains art', 'Eastern Woodlands art', 'Northwest Coast art', 'Mississippian culture', 'Ancestral Puebloan', 'Hopewell culture', 'American folk art',
  'Māori art', 'Rapa Nui art', 'Hawaiian art', 'Marquesan art', 'Sepik art', 'Aboriginal Australian art',
  'Paleolithic art', 'Cycladic art', 'Minoan art', 'Mycenaean art', 'Amarna art', 'Archaic Greek art', 'Hellenistic art', 'Etruscan art',
  'Russian icon painting', 'Byzantine art', 'Post-Byzantine art', 'Insular art', 'Carolingian art', 'Ottonian art', 'Mosan art', 'Romanesque art', 'Gothic art',
  'Armenian manuscript illumination', 'Russian icon painting']
FALLBACK = ['Ancient Egyptian art', 'Ancient Greek art', 'Ancient Roman art', 'Islamic art', 'Pre-Columbian art', 'Medieval art']
GROUP = ['Die Brücke (The Bridge)', 'Der Blaue Reiter (The Blue Rider)', 'Bauhaus', 'De Stijl', 'Vienna Secession', 'Wiener Werkstätte',
  'New Objectivity (Neue Sachlichkeit)', 'Cologne Progressives', 'Russian avant-garde', 'Section d\'Or', 'School of Paris', 'Photo-Secession',
  'Stieglitz circle', 'Harlem Renaissance', 'FSA photography', 'WPA Federal Art Project', 'Index of American Design', 'Official war artists (AEF)',
  'Bloomsbury Group', 'Camden Town', 'Scottish Colourists', 'Glasgow Boys', 'Glasgow Style', 'Newlyn School', 'Etaples art colony', 'Les XX',
  'Pont-Aven School', 'Nabis', 'Pre-Raphaelites', 'Arts and Crafts movement', 'Birmingham School', 'Prairie School', 'Golden Age of Illustration',
  'Pointillism', 'Brandywine School', 'Ashcan School', 'Ten American Painters', 'Boston School', 'Old Lyme Art Colony', 'Taos Society of Artists', 'Hoosier Group',
  'Group of Seven', 'Heidelberg School', 'Hudson River School', 'American Renaissance', 'Art of the American West', 'Group f/64',
  'German Expressionist cinema', "Trompe-l'œil", 'Barbizon school', 'Hague School', 'Tervuren School',
  'Dutch Luminism', 'Bergen School', 'Macchiaioli', 'Skagen Painters', 'Funen Painters', 'Varberg School', 'The Opponents (Konstnärsförbundet)',
  'Golden Age of Finnish Art', 'Peredvizhniki (The Wanderers)', 'Mir iskusstva', 'Jack of Diamonds', 'Young Poland', 'Polish Formists',
  'Nagybánya artists colony', 'The Eight (Hungary)', 'Hagenbund', 'Berlin Secession', 'Munich Secession', 'Worpswede artists',
  'Dachau artists colony', 'Darmstadt Artists Colony', 'École de Nancy', 'Decadent movement', 'Fairy painting', 'New Sculpture', 'Chicago School',
  'Etching revival', 'Nazarenes', 'Danish Golden Age', 'Biedermeier', 'Düsseldorf school of painting', 'Munich school', 'Norwich school of painters',
  'Ancients', 'Troubadour style', 'Neo-Grec', 'Neo-Pompeian', 'Leiden fijnschilders', 'Bamboccianti', 'Utrecht Caravaggisti', 'Caravaggisti',
  'Haarlem Mannerists', 'Delft school', 'Neapolitan school', 'Leonardeschi', 'Antwerp Mannerists', 'Danube School', 'School of Fontainebleau',
  'School of Avignon', 'Sienese school', 'Venetian school', 'Florentine School', 'Veronese school', 'School of Ferrara', 'Mantuan School',
  'Umbrian school', 'Bolognese school', 'Ghent-Bruges school', 'Cretan school', 'Novgorod school', 'Stroganov school',
  # China, Japan, Korea
  'Qing court painting', 'Orthodox School (Four Wangs)', 'Yushan School', 'Anhui School', 'Individualists', 'Yangzhou Eccentrics', 'Shanghai School', 'Lingnan School',
  'Nanjing School', 'Songjiang School', 'Four Masters of the Yuan', 'Ma-Xia School', 'Wu School', 'Zhe School',
  'Rinpa', 'Kōetsu-ryū', 'Kyō-Kanō School', 'Kanō school', 'Tosa school', 'Maruyama-Shijō school', 'Maruyama school', 'Shijō school', 'Hara school of painters',
  'Nanga (literati painting)', 'Zenga', 'Edo eccentrics', 'Soga school', 'Kei school', 'Kaigetsudō school', 'Utagawa school', 'Katsukawa school',
  'Torii school', 'Hishikawa school', 'Kamigata-e (Osaka prints)', 'Yokohama-e', 'Sōsaku-hanga', 'Unkoku school', 'Hasegawa school', 'Nanpin school',
  'Joseon genre painting', 'True-view landscape', 'Chaekgeori', 'Minhwa',
  # India, Persia
  'Nathdwara school', 'Mewar school', 'Bundi school', 'Kota school', 'Kishangarh school', 'Bikaner school', 'Amber and Jaipur school', 'Marwar school', 'Malwa school',
  'Sirohi school', 'Deogarh school', 'Kangra school', 'Basohli school', 'Guler school', 'Chamba school', 'Mandi school',
  'Nurpur school', 'Garhwal school', 'Kulu school', 'Bilaspur school', 'Mankot school', 'Jammu school', 'Golconda school', 'Bijapur school',
  'Amaravati school', 'Tabriz school', 'Herat school', 'Shiraz school', 'Isfahan school', 'Qazvin school', 'Bukhara school', 'Saz',
  # Africa, the Americas, Oceania
  'Gondarine', 'Cusco School', 'Quito School', 'New Mexican santos', 'Ledger art', 'Jaina figurines', 'Veraguas gold', 'Malagan',
  # ancient and medieval kinds
  'Apulian vase painting', 'Corinthian vase painting', 'Black-figure pottery', 'Red-figure pottery', 'White-ground technique', 'Geometric art', 'Apulian vase painting',
  'Fayum mummy portraits', 'Roman wall painting', 'Limoges enamel', 'Opus Anglicanum', 'Nottingham alabaster',
  # wares, textiles and techniques people search by name
  'Chinese ritual bronzes', 'Mingqi (tomb figures)', 'Tang sancai', 'Yue ware', 'Longquan celadon', 'Ding ware', 'Jun ware', 'Cizhou ware', 'Jian ware', 'Dehua porcelain', 'Yixing ware',
  'Famille rose', 'Famille verte', 'Kraak ware', 'Jingdezhen porcelain', 'Nabeshima ware', 'Blue-and-white porcelain', 'Kesi', 'Suzhou prints', 'Carved lacquer',
  'Goryeo celadon', 'Buncheong ware', 'Kakiemon', 'Kutani ware', 'Imari ware', 'Satsuma ware', 'Seto ware', 'Oribe ware',
  'Raku ware', 'Shino ware', 'Kyō ware', 'Negoro ware', 'Nanban art', 'Maki-e', 'Noh costume', 'Bingata', 'Ōtsu-e', 'Surimono', 'Netsuke',
  'Iznik ware', 'Kashan lustreware', "Mina'i ware", 'Hispano-Moresque ware', 'Ikat', 'Batik', 'Tapis', 'Diné weaving', 'Pueblo pottery',
  'Delftware', 'Maiolica', 'French faience', 'Meissen porcelain', 'Sèvres porcelain', 'Chelsea porcelain', 'Wedgwood', 'Staffordshire pottery',
  'Palissy ware', 'Rhenish stoneware', 'Venetian glass', 'Gobelins tapestry', 'Beauvais tapestry', 'Brussels tapestry', 'Millefleur tapestry',
  'Toile de Jouy', 'Chinoiserie', 'Boulle work', 'Pietra dura', 'Micromosaic', 'Cloisonné', 'American art pottery', 'Amish quilt',
  'Pennsylvania German folk art', 'Shaker', 'Photochrom', 'Japonisme']
RAJPUT = {'Mewar school', 'Bundi school', 'Kota school', 'Kishangarh school', 'Bikaner school', 'Amber and Jaipur school', 'Marwar school',
          'Malwa school', 'Sirohi school', 'Deogarh school', 'Nathdwara school'}
PAHARI = {'Kangra school', 'Basohli school', 'Guler school', 'Chamba school', 'Mandi school', 'Nurpur school', 'Garhwal school', 'Kulu school',
          'Bilaspur school', 'Mankot school', 'Jammu school'}
NEARTEST = {'Mughal painting': r'\bMughal\b|Akbar|Jahangir|Shah Jahan|Aurangzeb|Alamgir|Babur|Humayun|Hamza-?nama|Padshahnama|Razmnama|Imperial (Workshop|Studio)|Lahore|Agra|Delhi', 'Rajput painting': r'\bRajput|\bRajasthan|\bMewar|\bUdaipur|\bBundi\b|\bKota\b|\bJaipur|\bKishangarh|\bBikaner|\bMarwar|\bJodhpur|\bMalwa\b',
  'Pahari painting': r'\bPahari|\bKangra|\bBasohli|\bGuler|\bChamba\b|\bNurpur|\bGarhwal|\bMankot', 'Deccan painting': r'\bDeccan|\bGolconda|\bBijapur|Hyderabad|Ahmadnagar',
  'Kalighat painting': r'\bKalighat',
  # named only when the record says so, not guessed from a date; Wikidata's maker-wide genre tags only when the title fits
  'Gothic art': r'\bGothic\b', 'Romanesque art': r'Romanesque',
  'Fairy painting': r'(?i)fair(y|ies)|Titania|Oberon|\bPuck\b|Midsummer|\belf\b|elves|pixie|Yellow Sands|\bAriel\b',
  'Orientalism': r'(?i)harem|odalisque|\bTurk|\bArab|\bMoor|Cairo|Egypt|Algiers|Alg[eé]ri|Tangier|Morocc|Orient|Constantinople|Istanbul|bazaar|souk|Bedouin|sultan|pasha|mosque|minaret|Damascus|Jerusalem|Holy Land|Nubia|Sphinx|Pyramid|Persia|India|Syria|Tunis|Biskra|Kasbah|Nile|caravan|Bethlehem|Nazareth|Baalbek|Petra|Abu Simbel|Luxor|Karnak|Thebes|Ottoman|Albanian|Bashi|Janissar|Mamluk|Circassian|dervish|Sahara|desert|camel|Hindu|Benares|Delhi|Lahore|Agra|Taj|Japan|Chin(a|ese)|seraglio|almeh|Algiers|hookah|narghile|Smyrna|Greek',
  'Japonisme': r'(?i)japan|japon|kimono|geisha|\bfan\b|parasol|screen|ukiyo|Hokusai|Hiroshige'}
# Wikidata's names, put into the site's
SAME = {'Bikaner style of painting': 'Bikaner school', 'Orientalist painting': 'Orientalism', 'International Gothic art in Italy': 'International Gothic',
  'Baroque sculpture': 'Baroque', 'Belgian surrealism': 'Surrealism', 'Russian symbolism': 'Symbolism', 'Rococo painting': 'Rococo',
  'Troubadour style painting': 'Troubadour style', 'Neoclassical architecture': 'Neoclassicism', 'Brazilian academic art': 'Academic art',
  'The Blue Rider': 'Der Blaue Reiter (The Blue Rider)', 'Peredvizhniki': 'Peredvizhniki (The Wanderers)', 'Archaic Greek sculpture': 'Archaic Greek art',
  'Archaic Greece': 'Archaic Greek art', 'Art of the Paleolithic': 'Paleolithic art', 'Saz': 'Saz', 'Neo-Grec': 'Neo-Grec'}
SHOW = {'Italian Baroque': 'Baroque', 'Spanish Baroque': 'Baroque', 'Dutch Golden Age painting': 'Dutch Golden Age',
  'Dutch and Flemish Renaissance painting': 'Dutch and Flemish Renaissance', 'Early Netherlandish painting': 'Early Netherlandish',
  'Düsseldorf school of painting': 'Düsseldorf school', 'Norwich school of painters': 'Norwich school', 'Ancients': 'The Ancients',
  'Camden Town': 'Camden Town Group', 'Neo-Grec': 'Néo-Grec', 'Saz': 'Saz style', 'Hara school of painters': 'Hara school',
  'Official war artists (AEF)': 'Official AEF war artists', 'Kamigata-e (Osaka prints)': 'Kamigata-e', 'Nanga (literati painting)': 'Nanga'}
# groups that stand alone: a style beside them reads wrong or adds nothing
ALONE = {'Bauhaus', 'Ashcan School', 'Pre-Raphaelites', 'Arts and Crafts movement', 'Golden Age of Illustration', 'Nabis',
  'New Objectivity (Neue Sachlichkeit)', 'Birmingham School', 'De Stijl', 'Wiener Werkstätte', 'Nazarenes', 'Danish Golden Age', 'Biedermeier',
  'FSA photography', 'WPA Federal Art Project', 'Index of American Design', 'Official war artists (AEF)', 'Photochrom', 'School of Paris',
  'Harlem Renaissance', 'Qing court painting', 'Prairie School', 'Glasgow Style', 'Stieglitz circle'}
GWIN = {'Golden Age of Illustration': (1880, 1931)}
# Wikidata tags a few makers with a group they never belonged to; these groups count only for the named makers (world.py)
MAKERTEST = {'American Renaissance': r'Kenyon Cox|Mowbray|La Farge|Vedder|Saint-Gaudens|Chester French|Blashfield|Thayer|de Forest Brush|Hicok Low|MacMonnies|Dewing|Vincent Tack'}
BYHAND = {'Édouard Manet': 'Realism', 'Henri Fantin-Latour': 'Realism', 'Frederic Remington': '', 'Gustave Doré': 'Romanticism',
  'Jean-Auguste-Dominique Ingres': 'Neoclassicism', 'J. M. W. Turner': 'Romanticism', 'Eugène Delacroix': 'Romanticism',
  'Jacques-Louis David': 'Neoclassicism', 'Albrecht Dürer': 'German Renaissance', 'Henry Fuseli (Johann Heinrich Füssli)': 'Romanticism',
  'Benjamin West': 'Neoclassicism', 'Anthony van Dyck': 'Flemish Baroque', 'George Stubbs': '', 'John Trumbull': '', 'George Catlin': '',
  'Maurice Prendergast': 'Post-Impressionism', 'Rembrandt van Rijn': 'Dutch Golden Age', 'Canaletto': 'Venetian school',
  'Hendrick Goltzius': 'Northern Mannerism', 'Gerrit van Honthorst': 'Utrecht Caravaggisti', 'Cornelis Cornelisz. van Haarlem': 'Northern Mannerism',
  'John Singer Sargent': '', 'Joaquín Sorolla y Bastida': 'Impressionism', 'Thomas Gainsborough': 'Rococo',
  'Wassily Kandinsky': [('Expressionism', 1905, 1914)], 'Paul Klee': [('Expressionism', 1905, 1920)],
  'Marsden Hartley': [('Expressionism', 1913, 1916)], 'Ferdinand Hodler': 'Symbolism', 'Walker Evans': 'Straight photography', 'Dorothea Lange': 'Social realism',
  'George Henry Hall': '', 'Richard Parkes Bonington': 'Romanticism', 'Paulus Potter': 'Dutch Golden Age', 'Arthur Wesley Dow': 'Arts and Crafts movement',
  'Henri Rivière': '', 'John Constable': 'Romanticism', 'Giovanni Bellini': 'Venetian school', 'George Romney': '', 'Gilbert Stuart': '',
  'Thomas Sully': '', 'Carl Rottmann': '', 'Sir Henry Raeburn': '', 'Jan van Eyck': 'Early Netherlandish',
  'Henri Matisse': [('Fauvism', 1904, 1909)], 'Robert Delaunay': [('Neo-Impressionism', 1905, 1908), ('Cubism', 1909, 1911), ('Orphism', 1912, 1930)], 'Albert Besnard': '', 'Muhammad ibn Ahmad ibn Yasin': '', 'Pablo Picasso': [('Cubism', 1907, 1921)], 'Kazimir Malevich': [('Cubo-Futurism', 1912, 1914), ('Suprematism', 1915, 1930)],
  # makers Wikidata leaves blank or fits badly (7 Dec 2026, second pass); a list sets the style by the work's year
  'Paul Cézanne': [('Impressionism', 1872, 1883), ('Post-Impressionism', 1884, 1906)], 'Georges Seurat': [('Neo-Impressionism', 1884, 1891)],
  'Camille Pissarro': [('Impressionism', 1860, 1885), ('Neo-Impressionism', 1886, 1890), ('Impressionism', 1891, 1903)],
  'Käthe Kollwitz': [('Realism', 1890, 1904), ('Expressionism', 1905, 1945)], 'Jean Siméon Chardin': 'Rococo', 'Antoine Watteau': 'Rococo',
  'Nicolas Lancret': 'Rococo', 'Jean-Baptiste Oudry': 'Rococo', 'Giovanni Domenico Tiepolo': 'Rococo', 'Nicolas Poussin': 'Baroque',
  'Claude Lorrain': 'Baroque', 'Jacques Callot': 'Baroque', 'Adam Elsheimer': 'Baroque', 'Giuseppe Maria Crespi': 'Baroque',
  'Meindert Hobbema': 'Dutch Golden Age', 'Nicolaes Maes': 'Dutch Golden Age', 'Adriaen Coorte': 'Dutch Golden Age', 'Jan Davidsz. de Heem': 'Dutch Golden Age',
  'Hendrick Avercamp': 'Dutch Golden Age', 'Adriaen van Ostade': 'Dutch Golden Age', 'Willem van de Velde the Younger': 'Dutch Golden Age',
  "Melchior d'Hondecoeter": 'Dutch Golden Age', 'Jan Weenix': 'Dutch Golden Age', 'Abraham Mignon': 'Dutch Golden Age',
  'Martin Schongauer': 'Northern Renaissance', 'Bernhard Strigel': 'German Renaissance', 'Joos van Cleve': 'Northern Renaissance',
  'Jan Gossaert': 'Northern Renaissance', 'Juan de Flandes': 'Early Netherlandish', 'Lieven van Lathem': 'Early Netherlandish',
  'Vittore Carpaccio': 'Early Renaissance', 'Carlo Crivelli': 'Early Renaissance', 'Taddeo Crivelli': 'Early Renaissance',
  'Piero di Cosimo': 'Italian Renaissance', 'Giovanni Girolamo Savoldo': 'High Renaissance', 'Giovanni Battista Moroni': 'Italian Renaissance',
  'Carl Blechen': 'Romanticism', 'Antoine-Louis Barye': 'Romanticism', 'Carl Spitzweg': 'Biedermeier', 'Edward S. Curtis': 'Pictorialism',
  'Ansel Adams': 'Straight photography', 'E. A. Séguy': [('Art Nouveau', 1890, 1919), ('Art Deco', 1920, 1935)], 'George Barbier': 'Art Deco',
  'Charles Marion Russell': '', 'Charles M. Russell': '',
  # design collection, round two (19 Dec 2026): from the English Wikipedia articles on Plakatstil and on each maker
  'Hans Rudi Erdt': 'Plakatstil', 'Ludwig Hohlwein': 'Plakatstil', 'Julius Klinger': 'Plakatstil', 'Paul Scheurich': 'Plakatstil',
  'Henri Privat-Livemont': 'Art Nouveau', 'Paul Berthon': 'Art Nouveau', 'Georges de Feure': 'Art Nouveau', 'Gustav Klutsis': 'Constructivism',
  'Maurice Pillard Verneuil': 'Art Nouveau', 'Anton Seder': 'Jugendstil', 'Giovanni Maria Mataloni': 'Art Nouveau',
  # Vienna round (23 Dec 2026): from the German and English Wikipedia articles on each maker
  'Josef Maria Auchentaller': 'Jugendstil', 'Leopold Forstner': 'Jugendstil', 'Hans Unger': 'Jugendstil', 'Hans Müller-Dachau': 'Jugendstil',
  'Julius Diez': 'Jugendstil', 'Heinrich Lefler': 'Jugendstil', 'Maximilian Liebenwein': 'Jugendstil', 'Adolf Hohenstein': 'Art Nouveau', 'Georges Gaudy': 'Art Nouveau'}
LWIN = {'Rococo': (1700, 1795), 'Neoclassicism': (1750, 1860), 'Romanticism': (1770, 1880), 'German Romanticism': (1790, 1860),
  'Realism': (1830, 1915), 'Symbolism': (1860, 1930), 'Academic art': (1780, 1930), 'Baroque': (1580, 1770), 'Flemish Baroque': (1580, 1770),
  'Italian Baroque': (1580, 1770), 'Spanish Baroque': (1580, 1770), 'Dutch Golden Age painting': (1580, 1720), 'Mannerism': (1515, 1620),
  'Northern Mannerism': (1515, 1620), 'High Renaissance': (1480, 1535), 'Early Renaissance': (1400, 1500), 'Nihonga': (1870, 1960),
  'Art Deco': (1910, 1940), 'Orientalism': (1790, 1930), 'Aestheticism': (1860, 1900)}
WORLDGROUPS = set(GROUP)


def year(w):
    try: return float(w.get('yearNum'))
    except (TypeError, ValueError): return None


def line(w):
    tags = [SAME.get(t, t) for t in (w.get('movements') or '').split(', ') if t]
    y = year(w)
    ok = [t for t in tags if t not in LWIN or y is None or LWIN[t][0] <= y <= LWIN[t][1]]
    near = world.rcblob(w) + ' | ' + str(w.get('title') or '') + ' | ' + str(w.get('medium') or '')
    ok = [t for t in ok if t not in NEARTEST or re.search(NEARTEST[t], near)]
    ok = [t for t in ok if t not in GWIN or (y is not None and GWIN[t][0] <= y <= GWIN[t][1])]
    if any(t in PAHARI for t in ok): ok = [t for t in ok if t != 'Rajput painting']
    if 'Mughal painting' in ok: ok = [t for t in ok if t not in world.CITY]
    if any(t in RAJPUT for t in ok) and 'Rajput painting' not in ok: ok.append('Rajput painting')
    if any(t in PAHARI for t in ok) and 'Pahari painting' not in ok: ok.append('Pahari painting')
    if any(t in ('Golconda school', 'Bijapur school') for t in ok) and 'Deccan painting' not in ok: ok.append('Deccan painting')
    # Jugendstil is the German and Austrian name for Art Nouveau: use it for work made there (7 Dec 2026)
    if 'Jugendstil' in ok and 'Art Nouveau' in ok and re.search(r'German|Austria|Vienna|Munich|Berlin|Darmstadt|Dresden|Weimar|Hamburg|Prague|Bohemia|Hungar|Budapest', (w.get('region') or '') + ' ' + world.rcblob(w)): ok.remove('Art Nouveau')
    hand = BYHAND.get(w.get('artist'))
    hit = None
    if isinstance(hand, list):
        hit = next((st for st, a, b in hand if y is not None and a <= y <= b), None)
        ok = [t for t in ok if t not in {x[0] for x in hand}]
    ok = [t for t in ok if t not in MAKERTEST or re.search(MAKERTEST[t], w.get('artist') or '')]
    gr = next((t for t in GROUP if t in ok), None)
    if isinstance(hand, str): st = hand or None
    else:
        st = hit or next((t for t in STYLE if t in ok), None) or next((t for t in FALLBACK if t in ok), None)
    if st == 'Medieval art' and gr: st = None
    if st == 'Islamic art' and (w.get('place') or '') == 'South Asia': st = None
    if gr in ALONE: st = None
    if st == 'Shin-hanga' and gr in ('Shijō school', 'Maruyama-Shijō school'): gr = None
    if st and gr and SHOW.get(st, st) == SHOW.get(gr, gr): gr = None
    bits = [SHOW.get(x, x) for x in (st, gr) if x]
    return ' · '.join(bits)


out = {}; c = collections.Counter()
for w in d:
    if w.get('itemType') != 'art': continue
    l = line(w)
    if l: out[w['id']] = l; c[l] += 1
art = sum(1 for w in d if w.get('itemType') == 'art')
print('label movement on', len(out), 'of', art, 'artworks;', len(c), 'distinct lines')
if '--list' in sys.argv:
    for k, v in c.most_common(): print(f'{v:5d} {k}')
if APPLY:
    for w in d:
        if w['id'] in out: w['movement'] = out[w['id']]
        else: w.pop('movement', None)
    open(P, 'w', encoding='utf8').write(s[:a0] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b0:]); print('applied')
else:
    json.dump(out, open('/tmp/movement_label.json', 'w'), ensure_ascii=False)
