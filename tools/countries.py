"""Give every work a `country`: where its place is today (13 Dec 2026, Paul: make regions country-specific).

Read from the work's own `region` line (the holder's wording, which stays on the label). Historic places go to
the country that holds the spot today: Flanders -> Belgium, Attic -> Greece, Persia -> Iran, Bohemia -> Czechia,
Mesopotamia -> Iraq, Byzantium/Constantinople -> Turkey. England, Scotland, Wales and Northern Ireland stay
separate (how people search); Tibet stays its own entry. When a line names two places, the first named wins,
as in places.py. A line too vague to place (Europe, Roman Empire, Near East, At sea) gets no country: the work
keeps its map region only. Never guess.

Where places.py could only guess the map region (`place`), it is taken from the country instead.

    python3 tools/countries.py            # report: counts, unplaced lines, region changes
    python3 tools/countries.py --apply    # write country (and place) into data/works.js
Run after any merge, before build_pages; build_pages carries `country` to the site."""
import json, re, sys
from collections import Counter
sys.path.insert(0, 'tools'); import places

P = 'data/works.js'
NA, LA, EU, ME, AF, SA, CA, EA, SE, OC = ('North America', 'Latin America & Caribbean', 'Europe', 'Middle East & North Africa',
                                          'Africa', 'South Asia', 'Central Asia', 'East Asia', 'Southeast Asia', 'Oceania')
US_STATES = (r'Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia \(US|Hawai|Idaho|Illinois|Indiana|Iowa|'
             r'Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|'
             r'New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|'
             r'South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|Wisconsin|Wyoming|Carolina|Dakota|New England')
US_CITIES = (r'Chicago|Boston|Philadelphia|Cleveland|San Francisco|Los Angeles|New Orleans|Baltimore|Pittsburgh|Detroit|St\.? Louis|Cincinnati|'
             r'Brooklyn|Manhattan|Harlem|Hollywood|Concord|Amherst|Hartford|Salem|Nantucket|Cape Cod|Seattle|Yosemite|Yellowstone|Grand Canyon|'
             r'Hudson River|Niagara|Mississippi|Great Lakes|Indiana Territory|Hoboken|Camden|Gettysburg|Savannah|Charleston|Key West|Prouts Neck')
US_NATIONS = (r'Ojibwe|Kiowa|Nez Perce|Navajo|Diné|Lakota|Sioux|Cheyenne|Cherokee|Hopi|Zuni|Zuñi|Pueblo|Tlingit|Apache|Shoshone|Arapaho|'
              r'Pawnee|Apsáalooke|Apsaroke|Crow \(|Blackfeet|Iroquois|Haudenosaunee|Mohawk|Seneca|Chilkat|Nakota|Ohlone|Comanche|Osage|'
              r'Acoma|Santa Clara|San Ildefonso|Tewa|Mandan|Hidatsa|Absaroka|Chiricahua|Seminole|Choctaw|Muscogee|Creek \(|Pomo|Yokuts|Hupa|'
              r'Karuk|Washoe|Paiute|Ute\b|Plains|American Southwest|Native North America|Indigenous North America|Native American')
# (country, region, pattern). Earliest match in the line wins; on a tie, the earlier rule.
C = [
 # --- places that beat the country that ruled them ---
 ('Puerto Rico', LA, r'Puerto Ric'), ('Martinique', LA, r'Martinique'), ('Guadeloupe', LA, r'Guadeloupe'),
 ('French Polynesia', OC, r'Tahiti|French Polynesia|Marquesas|Rurutu|Austral Archipelago|Polynesia \(Marquesas'), ('Greenland', NA, r'Greenland'),
 ('Hong Kong', EA, r'Hong Kong'), ('Macau', EA, r'Maca[ou]\b'),
 # --- Europe ---
 ('England', EU, r'England|English|London|Lake District|Staffordshire|Yorkshire|Kent\b|Sussex|Surrey|Cornwall|Devon|Oxford|Cambridge|'
                 r'Bath\b|Bristol|Liverpool|Manchester|Birmingham|Norfolk|Suffolk|Essex|Northumbria|Mercia|Wessex|Canterbury|Winchester|'
                 r'York\b(?! ?City| Harbor)|Whitby|Dorset|Somerset|Wiltshire|Hampshire|Cumbria|Derbyshire|Lancashire|Anglo-Saxon|Stonehenge|Brighton|Hastings|Dover|Windsor|Durham|Lindisfarne|Chelsea|Hampstead'),
 ('Scotland', EU, r'Scotland|Scottish|Edinburgh|Glasgow|Hebrides|Orkney|Scottish Highlands|Aberdeen|Iona'),
 ('Wales', EU, r'Wales|Welsh|Cardiff|Snowdon'),
 ('Northern Ireland', EU, r'Northern Ireland|Belfast|Ulster|Antrim'),
 ('United Kingdom', EU, r'Britain|British Isles|United Kingdom|\bUK\b|Great Britain'),
 ('Ireland', EU, r'Ireland|Irish|Dublin|Cork|Galway|Kells|Hibernia'),
 ('France', EU, r'France|French|Paris|Gaul|Lascaux|Chauvet|Normandy|Brittany|Provence|Burgundy|Lyon|Marseille|Rouen|Reims|Chartres|'
                r'Avignon|Bordeaux|Toulouse|Arles|Giverny|Fontainebleau|Barbizon|Versailles|Limoges|Sèvres|Strasbourg|Alsace|Lorraine|'
                r'Aquitaine|Auvergne|Champagne|Picardy|Loire|Tours\b|Nancy|Nice\b|Corsica|Pont-Aven|Étretat|Le Havre|Montmartre|Auvers|Merovingian|Frankish|Saint-Denis|Amiens|Languedoc|Vendée|Angoulême|Dordogne|Bordelais|Anglo-Norman|Beauvais|Aix\b|Cluny|Moissac|Vézelay|Autun|Bayeux|Brest|Nantes|Lille|Calais|Dijon|Besançon|Grenoble|Chantilly|Orléans|Mont Saint'),
 ('Belgium', EU, r'Belgi|Flanders|Flemish|Brussels|Antwerp|Bruges|Ghent|Liège|Mosan|Tournai|Mechelen|Malines|Leuven|Louvain|Ostend|Brabant|Wallonia|Spa\b|Hainaut|Southern Netherlands|Spanish Netherlands'),
 ('Netherlands', EU, r'Netherlands|Dutch|Holland|Amsterdam|Delft|Haarlem|Leiden|Utrecht|Rotterdam|The Hague|\'s-Hertogenbosch|Dordrecht|Deventer|Zwolle|Middelburg|Zeeland|Friesland|Groningen|Hoorn|Gouda|Nijmegen|Maastricht|Limburg|Arnhem(?! Land)'),
 ('Luxembourg', EU, r'Luxembourg'),
 ('Germany', EU, r'German|Berlin|Munich|Hamburg|Nuremberg|Nürnberg|Dresden|Weimar|Bavaria|Prussia|Saxony|Cologne|Köln|Frankfurt|Augsburg|'
                 r'Rhine|Westphalia|Westerwald|Swabia|Franconia|Thuringia|Hanover|Hannover|Bremen|Lübeck|Leipzig|Düsseldorf|Stuttgart|Mainz|'
                 r'Trier|Aachen|Worms|Speyer|Regensburg|Ulm|Würzburg|Bamberg|Heidelberg|Worpswede|Dessau|Bauhaus|Meissen|Potsdam|Hildesheim|Fulda|Reichenau|Hesse|Holstein|Schleswig|Pomerania|Brandenburg|Mecklenburg|Bonn|Freiburg|Eichstätt|Constance|Konstanz|Kassel|Darmstadt|Karlsruhe|Mannheim|Ottonian'),
 ('Austria', EU, r'Austria|Vienna|Wien|Salzburg|Tyrol|Tirol|Innsbruck|Graz|Linz|Habsburg'),
 ('Switzerland', EU, r'Switzerland|Swiss|Zurich|Zürich|Basel|Geneva|Bern\b|Lucerne|Lausanne|St\.? Gall|Alps \(Swiss'),
 ('Italy', EU, r'Ital|Rome\b|Roman (Italy|Republic)|Florence|Firenze|Venice|Venetian(?! Crete)|Milan|Naples|Neapolitan|Genoa|Siena|Bologna|'
               r'Padua|Ferrara|Mantua|Urbino|Pompeii|Herculaneum|Etrusc|Etruria|Tuscany|Umbria|Lombardy|Piedmont|Sicily|Sicilian|Sardinia|'
               r'Verona|Turin|Torino|Ravenna|Pisa|Lucca|Perugia|Assisi|Parma|Modena|Cremona|Bergamo|Brescia|Vicenza|Murano|Capri|Campania|'
               r'Lazio|Latium|Apulia|Puglia|Calabria|Magna Graecia|Paestum|Tarquinia|Cerveteri|Vulci|Chiusi|Arezzo|Orvieto|Ostia|Tivoli|Vatican|Leonardeschi|Bamboccianti|Liguria|Friuli|Trieste|Emilia|Marche|Abruzzo|Calabria|Piacenza|Rimini|Pesaro|Faenza|Deruta|Gubbio|Castelli|Trento|Bolzano|Lake Como|Como\b|Vaglia|Vicarello|Locri|Tarentum|Taranto|South Italian|Canosa|Amalfi'),
 ('Vatican City', EU, r'^Vatican City'),
 ('San Marino', EU, r'San Marino'), ('Andorra', EU, r'Andorra'), ('Liechtenstein', EU, r'Liechtenstein'), ('Monaco', EU, r'Monaco'),
 ('Isle of Man', EU, r'Isle of Man'), ('Jersey', EU, r'Jersey(?!, Plem| City)|^Channel Islands'), ('Guernsey', EU, r'Guernsey'),
 ('Malta', EU, r'Malta|Maltese'),
 ('Spain', EU, r'Spain|Spanish(?! Netherlands)|Madrid|Seville|Sevilla|Toledo|Barcelona|Catalonia|Catalan|Castile|Castilian|Andalusia|'
               r'Andalus|Granada|Córdoba|Cordoba|Valencia|Aragon|Navarre|León|Galicia|Basque|Bilbao|Salamanca|Segovia|Zaragoza|Majorca|Mallorca|Altamira|Asturias|Visigoth|Nasrid'),
 ('Portugal', EU, r'Portugal|Portuguese|Lisbon|Porto\b|Oporto'),
 ('Greece', EU, r'Gree[ck]|Athens|Athenian|Attic\b|Attica|Crete|Cretan|Minoan|Mycen|Cyclad|Corinth|Sparta|Laconia|Boeotia|Euboea|Delphi|'
                r'Olympia|Rhodes|Samos|Thessaly|Macedonia(?!n Republic)|Thessaloniki|Salonica|Mount Athos|Argos|Patmos|Piraeus|Kríti|Lesbos|Knossos|Santorini|Thera|Delos|Aegina|Naxos|Paros|Lesbos|Chios|Ionian Islands|Corfu|Peloponnes|Thebes \(Greece'),
 ('Cyprus', ME, r'Cypr'),
 ('Denmark', EU, r'Denmark|Danish|Copenhagen|Jutland|Skagen|Funen|Faroe'),
 ('Sweden', EU, r'Swed|Stockholm|Gotland|Uppsala|Gothenburg'),
 ('Norway', EU, r'Norw|Oslo|Christiania|Bergen|Lofoten'),
 ('Finland', EU, r'Finland|Finnish|Helsinki|Karelia'),
 ('Iceland', EU, r'Iceland'),
 ('Estonia', EU, r'Estonia|Tallinn'), ('Latvia', EU, r'Latvia|Riga'), ('Lithuania', EU, r'Lithuania|Vilnius|Vilna'),
 ('Poland', EU, r'Poland|Polish|Krak[oó]w|Cracow|Warsaw|Gdańsk|Danzig|Wrocław|Breslau|Silesia|Lublin|Poznań|Łódź|Zakopane'),
 ('Czechia', EU, r'Czech|Bohemia|Moravia|Prague|Praha|Brno|Pilsen'),
 ('Slovakia', EU, r'Slovak|Bratislava|Pressburg|Košice'),
 ('Hungary', EU, r'Hungar|Budapest|Nagybánya(?! \(Romania)'),
 ('Romania', EU, r'Romania|Transylvania|Wallachia|Moldavia|Bucharest|Cluj|Sibiu|Baia Mare'),
 ('Moldova', EU, r'Moldova\b'),
 ('Bulgaria', EU, r'Bulgaria|Sofia|Thrace'),
 ('Serbia', EU, r'Serbia|Belgrade'), ('Croatia', EU, r'Croatia|Zagreb|Dalmatia|Split\b|Dubrovnik|Ragusa'),
 ('Slovenia', EU, r'Sloven|Ljubljana'), ('Bosnia and Herzegovina', EU, r'Bosnia|Sarajevo|Herzegovina'),
 ('Montenegro', EU, r'Montenegr'), ('North Macedonia', EU, r'North Macedonia|Skopje|Ohrid'), ('Albania', EU, r'Albania|Scutari'),
 ('Kosovo', EU, r'Kosovo|Prizren'),
 ('Ukraine', EU, r'Ukrain|Kyiv|Kiev|Odesa|Odessa|Crimea|Lviv|Lemberg'),
 ('Belarus', EU, r'Belarus|Minsk'),
 ('Russia', EU, r'Russia|Soviet|USSR|Moscow|St\.? Petersburg|Petrograd|Leningrad|Novgorod|Siberia|Kazan|Vladimir|Yaroslavl|Pskov|Tver|Rostov|Muscovy|Smolensk'),
 ('Georgia', EU, r'Georgia(?! \(US)|Tbilisi|Tiflis'), ('Armenia', ME, r'Armenia|Yerevan'), ('Azerbaijan', ME, r'Azerbaijan|Baku|Shirvan|Karabagh|Karabakh'),
 # --- Middle East & North Africa ---
 ('Turkey', ME, r'Turkey|Türkiye|Turkish|Ottoman|Istanbul|Constantinople|Byzanti|Anatolia|Asia Minor|Iznik|Bursa|Ephesus|Smyrna|Izmir|Pergamon|'
                r'Troy\b|Hittite|Lydia|Phrygia|Cappadocia|Caria|Ionia|Konya|Milesian|Uşak|Ushak|Ladik|Ghiordes|Kula\b|Halicarnassus|Bodrum|Sardis|Miletus|Aphrodisias|Antioch|Edessa|Urfa|Trebizond|Nicaea|Ankara'),
 ('Egypt', ME, r'Egypt|Cairo|Luxor|Karnak|Amarna|Giza|Memphis \(Egypt|Saqqara|Alexandria|Sinai|Fayum|Faiyum|Coptic|Abydos|Aswan|Nile\b|Mamluk|Fatimid|Ptolemaic|Pharao|Dendera|Edfu|Deir el|Hermopolis|Akhmim|Antinoopolis|Oxyrhynchus|Naukratis'),
 ('South Sudan', AF, r'South Sudan'),
 ('Sudan', AF, r'Sudan|Nubia|Kush|Meroë|Meroe|Kerma|Napata'),
 ('Libya', ME, r'Libya|Cyrene|Tripoli|Leptis'), ('Tunisia', ME, r'Tunis|Carthage|Kairouan|El Djem'),
 ('Algeria', ME, r'Algeri|Constantine \(Alg|Hippo Regius'), ('Morocco', ME, r'Morocc|Marrakesh|Marrakech|Fez\b|Fès|Tangier|Rabat|Meknes'),
 ('Israel', ME, r'Israel|Jerusalem|Galilee|Judea|Judaea|Nazareth|Tel Aviv|Jaffa|Caesarea|Masada|Megiddo|Tiberias|Hebrew Bible|Hebrew'),
 ('Palestine', ME, r'Palestin|Bethlehem|Gaza|Jericho(?!, Vermont)|Hebron|Nablus|Ramallah|West Bank'),
 ('Jordan', ME, r'Jordan|Petra|Amman|Transjordan|Moab|Jerash|Nabataea'),
 ('Lebanon', ME, r'Leban|Beirut|Tyre|Sidon|Byblos|Baalbek|Phoenicia'),
 ('Syria', ME, r'Syria|Damascus|Aleppo|Palmyra|Dura-Europos|Ugarit|Raqqa|Hama\b|Homs|Mari\b'),
 ('Iraq', ME, r'Iraq|Baghdad|Mesopotamia|Babylon|Assyria|Sumer|Akkad|\bUr\b|Nineveh|Nimrud|Uruk|Nippur|Lagash|Kish\b|Samarra|Mosul|Basra|Kufa|Abbasid|Khorsabad|Tello|Girsu|Eshnunna|Khafaje|Ctesiphon|Hatra|Kirkuk'),
 ('Iran', ME, r'Iran|Persia|Isfahan|Esfahan|Tabriz|Shiraz|Kashan|Nishapur|Rayy|Ray\b|Qazvin|Mashhad|Tehran|Teheran|Safavid|Qajar|Ilkhanid|'
              r'Achaemenid|Sasanian|Sassanian|Parthia|Elam|Susa|Persepolis|Luristan|Lorestan|Marlik|Hasanlu|Sultanabad|Kerman|Hamadan|Yazd|Gilan|Mazandaran|Khorasan|Kurdistan \(Iran|Sistan'),
 ('Saudi Arabia', ME, r'Saudi|Mecca|Makkah|Medina|Hejaz|Hijaz|Najd'),
 ('Yemen', ME, r'Yemen|Sana\'a|Saba\b|Sheba|Hadhramaut|Aden'), ('Oman', ME, r'Oman|Muscat'), ('Kuwait', ME, r'Kuwait'),
 ('Qatar', ME, r'Qatar'), ('Bahrain', ME, r'Bahrain|Dilmun'), ('United Arab Emirates', ME, r'Emirates|Dubai|Abu Dhabi|Sharjah'),
 # --- Africa ---
 ('Nigeria', AF, r'Nigeria|Yoruba|Ife\b|Igbo|Nok\b|Hausa|Lagos|Benin City|Kingdom of Benin|Benin Kingdom|Edo peoples|Edo \(Nigeria|Court of Benin|Benin \(Nigeria|Owo|Oyo|Ijo|Ijaw|Calabar|Ekoi|Ejagham|Kano|Tiv\b|Jukun|Mumuye|Urhobo|Igala'),
 ('Benin', AF, r'Republic of Benin|Dahomey|Fon\b|Abomey|Porto-Novo|Benin\b'),
 ('Ghana', AF, r'Ghana|Gold Coast|Asante|Ashanti|Akan|Ewe\b|Kumasi|Fante'),
 ('Togo', AF, r'Togo'), ('Central African Republic', AF, r'Central African Republic'), ('Cabo Verde', AF, r'Cabo Verde|Cape Verde'), ('Comoros', AF, r'Comoro'), ('Seychelles', AF, r'Seychelles'), ('São Tomé and Príncipe', AF, r'São Tomé|Sao Tome'), ('Côte d\'Ivoire', AF, r'Côte d|Ivory Coast|Baule|Baoulé|Senufo|Dan\b|Guro|Lobi|We \(|Abidjan'),
 ('Mali', AF, r'Mali|Dogon|Bamana|Bambara|Djenné|Jenne|Timbuktu|Marka'),
 ('Burkina Faso', AF, r'Burkina|Mossi|Bwa\b|Upper Volta'),
 ('Niger', AF, r'Niger\b(?!ia)'), ('Senegal', AF, r'Senegal|Dakar|Wolof'), ('Guinea', AF, r'Guinea(?!-Bissau| Bissau|, New| \(New|-Conakry)|Baga\b|Conakry'),
 ('Guinea-Bissau', AF, r'Guinea-Bissau|Bijagos'), ('Sierra Leone', AF, r'Sierra Leone|Mende|Sherbro|Temne'),
 ('Liberia', AF, r'Liberia'), ('Gambia', AF, r'Gambia'), ('Mauritania', AF, r'Mauritania'), ('Chad', AF, r'Chad\b|Sao\b'),
 ('Cameroon', AF, r'Cameroon|Bamileke|Bamum|Bamoun|Grassfields|Bangwa|Duala|Douala|Kom\b|Tikar'),
 ('Gabon', AF, r'Gabon|Fang\b|Kota\b(?! \(Raj)|Punu|Mahongwe|Tsogo'),
 ('Equatorial Guinea', AF, r'Equatorial Guinea|Bioko|Fernando Po'),
 ('Republic of the Congo', AF, r'Republic of the Congo|Congo-Brazzaville|Brazzaville|Vili\b|Teke\b|Bembe'),
 ('DR Congo', AF, r'Democratic Republic of the Congo|DR Congo|DRC\b|Zaire|Belgian Congo|Congo Free State|Congo|Kongo|Kuba|Luba|Songye|Chokwe(?! \(Angola)|Lega|Hemba|Pende|Yaka|Mangbetu|Bushoong|Kinshasa|Lulua|Tabwa|Salampasu|Suku|Zande|Azande|Mbole|Ngbaka|Ngbandi|Kasai|Katanga'),
 ('Angola', AF, r'Angola|Chokwe \(Angola|Ovimbundu|Luanda|Mbundu'),
 ('Zambia', AF, r'Zambia|Northern Rhodesia|Lozi'), ('Zimbabwe', AF, r'Zimbabwe|Southern Rhodesia|Rhodesia|Shona|Ndebele \(Zim'),
 ('Malawi', AF, r'Malawi|Nyasaland|Chewa'), ('Mozambique', AF, r'Mozambique|Makonde'), ('Madagascar', AF, r'Madagascar|Malagasy|Sakalava'),
 ('South Africa', AF, r'South Africa|Zulu|Xhosa|Cape Colony|Cape Town|Karoo|Transvaal|Natal|Johannesburg|Sotho|Ndebele(?! \(Zim)|Tsonga|Nguni|Mapungubwe'),
 ('Lesotho', AF, r'Lesotho|Basutoland'), ('Eswatini', AF, r'Eswatini|Swaziland'), ('Botswana', AF, r'Botswana|Bechuanaland'),
 ('Namibia', AF, r'Namibia|South West Africa'),
 ('Kenya', AF, r'Kenya|Kikuyu|Maasai|Masai|Mombasa|Lamu|Nairobi|Turkana'), ('Tanzania', AF, r'Tanzania|Tanganyika|Zanzibar|Makonde \(Tan|Nyamwezi|Swahili Coast|Kilwa'),
 ('Uganda', AF, r'Uganda|Buganda'), ('Rwanda', AF, r'Rwanda'), ('Burundi', AF, r'Burundi'),
 ('Mauritius', AF, r'Mauritius'),
 ('Ethiopia', AF, r'Ethiopia|Abyssinia|Aksum|Axum|Gondar|Lalibela|Amhara|Tigray|Ge\'ez|Maqdala|Magdala'),
 ('Eritrea', AF, r'Eritrea'), ('Somalia', AF, r'Somali'), ('Djibouti', AF, r'Djibouti'),
 # --- South & Central Asia ---
 ('Tibet', SA, r'Tibet|Lhasa|Shigatse|Tsang|Ladakh \(Tibet'),
 ('Nepal', SA, r'Nepal|Kathmandu|Newar|Bhaktapur|Patan'), ('Bhutan', SA, r'Bhutan'),
 ('Pakistan', SA, r'Pakistan|Lahore|Gandhara|Indus|Harappa|Mohenjo|Taxila|Peshawar|Sindh|Sind\b|Multan|Swat'),
 ('Bangladesh', SA, r'Bangladesh|Dhaka|Dacca|East Bengal'),
 ('Sri Lanka', SA, r'Sri Lanka|Ceylon|Kandy|Anuradhapura|Polonnaruwa'),
 ('India', SA, r'India(?!n Ocean| Ocean|na)|Mughal|Rajasthan|Rajput|Pahari|Kangra|Mewar|Udaipur|Kota\b|Bundi|Deccan|Golconda|Bijapur|Ahmadnagar|'
               r'Bengal|Kalighat|Delhi|Agra|Punjab|Gujarat|Ahmadabad|Ahmedabad|Kashmir|Tamil|Chola|Kerala|Mysore|Hyderabad|Lucknow|Awadh|Oudh|'
               r'Bihar|Patna|Odisha|Orissa|Madhya|Mathura|Hindustan|Mandi|Basohli|Guler|Chamba|Jaipur|Amber\b|Ajmer|Mandu|Malwa|Bikaner|Jodhpur|Marwar|Kishangarh|'
               r'Bombay|Mumbai|Calcutta|Kolkata|Madras|Chennai|Murshidabad|Benares|Varanasi|Tanjore|Thanjavur|Madurai|Karnataka|Andhra|Telangana|'
               r'Maharashtra|Goa\b|Uttar Pradesh|Himachal|Assam|Manipur|Nagaland|Kutch|Kachchh|Sanchi|Ajanta|Ellora|Khajuraho|Hampi|Vijayanagara|Pala\b|Gupta|Maurya|Kushan|Mathura|Amaravati|Company School|Jain'),
 ('Sri Lanka', SA, r'Sinhal'),
 ('Afghanistan', CA, r'Afghan|Kabul|Herat|Bamiyan|Ghazni|Hadda|Begram|Bactria'),
 ('Uzbekistan', CA, r'Uzbek|Samarkand|Samarqand|Bukhara|Tashkent|Khiva|Sogdia|Ferghana|Fergana'),
 ('Turkmenistan', CA, r'Turkmen|Merv'), ('Kazakhstan', CA, r'Kazakh'), ('Kyrgyzstan', CA, r'Kyrgyz'), ('Tajikistan', CA, r'Tajik|Panjikent|Penjikent'),
 ('Mongolia', CA, r'Mongol|Ulaanbaatar|Urga'),
 # --- East Asia ---
 ('Japan', EA, r'Japan|Edo\b|Kyoto|Kyōto|Tokyo|Tōkyō|Osaka|Ōsaka|Nara\b|Heian|Kamakura|Muromachi|Momoyama|Meiji|Taish|Shōwa|Showa|Ainu|Okinawa|Ryukyu|Ryūkyū|'
               r'Nagasaki|Hiroshima|Arita|Imari|Kutani|Seto\b|Hokkaido|Fuji\b|Kamigata|Yokohama|Nikko|Nikkō|Asuka|Jōmon|Jomon|Yayoi|Kofun|Hizen|Satsuma|Kaga|Owari|Mino\b|Shigaraki|Bizen|Kanazawa|Nagoya|Kobe|Sendai'),
 ('Korea', EA, r'Korea|Joseon|Chosŏn|Choson|Goryeo|Koryŏ|Koryo|Silla|Baekje|Paekche|Goguryeo|Seoul|Gyeongju|Kaesong'),
 ('Taiwan', EA, r'Taiwan|Formosa|Taipei'),
 ('China', EA, r'China|Chinese|Tang\b|Song\b|Ming\b|Qing\b|Han\b|Yuan\b|Zhou\b|Shang\b|Jin\b|Liao\b|Sui\b|Wei\b|Beijing|Peking|Canton|Guangzhou|'
               r'Shanghai|Suzhou|Hangzhou|Nanjing|Nanking|Sichuan|Szechuan|Yunnan|Jiangxi|Jingdezhen|Fujian|Dehua|Zhejiang|Jiangsu|Anhui|Shaanxi|'
               r'Shanxi|Henan|Hebei|Shandong|Hunan|Hubei|Guangdong|Guangxi|Gansu|Xinjiang|Dunhuang|Turfan|Xi\'an|Chang\'an|Luoyang|Kaifeng|Yangzhou|'
               r'Manchu|Manchuria|Inner Mongolia|Longquan|Jun ware|Ding ware|Cizhou|Yixing|Ili valley|Jiujiang|Xunyang'),
 # --- Southeast Asia ---
 ('Indonesia', SE, r'Indonesia|Java|Bali|Sumatra|Dutch East Indies|Borneo \(Indonesia|Kalimantan|Sulawesi|Celebes|Moluccas|Maluku|Flores|Timor\b|Lombok|Batak|Dayak|Toraja|Majapahit|Borobudur|Yogyakarta|Surakarta|Batavia|Jakarta|Asmat|Papua \(Indonesia|West Papua'),
 ('Malaysia', SE, r'Malaysia|Malaya|Malay(?!ali)|Malacca|Melaka|Penang|Sarawak|Sabah|Borneo'),
 ('Singapore', SE, r'Singapore'), ('Maldives', SA, r'Maldiv'), ('Brunei', SE, r'Brunei'),
 ('Thailand', SE, r'Thai|Siam|Bangkok|Ayutthaya|Sukhothai|Chiang Mai|Lan Na|Lanna|Ban Chiang|Dvaravati'),
 ('Cambodia', SE, r'Cambodia|Khmer|Angkor|Phnom Penh'),
 ('Vietnam', SE, r'Vietnam|Viet Nam|Annam|Tonkin|Cochinchina|Hanoi|Saigon|Hue\b|Champa|Cham\b|Dong Son|Đông Sơn'),
 ('Laos', SE, r'Laos|Lao\b|Luang Prabang'), ('Myanmar', SE, r'Tai Yai|Shan State|Burma|Burmese|Myanmar|Mandalay|Pagan|Bagan|Rangoon|Yangon|Arakan|Pyu\b'),
 ('Philippines', SE, r'Philippine|Manila|Luzon|Mindanao|Ifugao'),
 ('Timor-Leste', SE, r'Timor-Leste|East Timor'),
 # --- Oceania ---
 ('Australia', OC, r'Australia|Aboriginal|Arnhem Land|Tasmania|Sydney|Melbourne|Torres Strait|Queensland|Victoria \(Aus|New South Wales'),
 ('New Zealand', OC, r'New Zealand|Aotearoa|Māori|Maori'),
 ('Papua New Guinea', OC, r'Papua New Guinea|New Guinea|Sepik|New Ireland|New Britain|Massim|Trobriand|Admiralty Islands|Papuan Gulf|Huon Gulf|Bougainville|Abelam|Iatmul|Asmat'),
 ('Solomon Islands', OC, r'Solomon Islands'), ('Vanuatu', OC, r'Vanuatu|New Hebrides'), ('Fiji', OC, r'Fiji'),
 ('American Samoa', OC, r'American Samoa'), ('Samoa', OC, r'Samoa'), ('Niue', OC, r'Niue\b'), ('Tonga', OC, r'Tonga'), ('Cook Islands', OC, r'Cook Islands|Rarotonga'), ('New Caledonia', OC, r'New Caledonia|Kanak'),
 ('Chile', LA, r'Easter Island|Rapa Nui'),
 ('United States', NA, r'Hawai'),
 ('Micronesia', OC, r'Caroline Island|Micronesia|Yap\b|Pohnpei|Chuuk'), ('Kiribati', OC, r'Kiribati|Gilbert Islands'), ('Nauru', OC, r'Nauru'), ('Tuvalu', OC, r'Tuvalu|Ellice Islands'), ('Marshall Islands', OC, r'Marshall Islands'),
 ('Palau', OC, r'Palau|Belau'),
 # --- Latin America & Caribbean ---
 ('Mexico', LA, r'Mexic|Mesoameric|Maya(?!n Revival)|Aztec|Nahua|Olmec|Teotihuacan|Toltec|Mixtec|Zapotec|Huastec|Totonac|Colima|Puebla|Jalisco|Nayarit|'
                r'Oaxaca|Veracruz|Yucatán|Yucatan|Chiapas|Guerrero|Michoacán|Michoacan|Tarascan|Purépecha|Tlatilco|Remojadas|Palenque|Chichen|Tenochtitlan|New Spain|Guanajuato|Zacatecas|Querétaro|Campeche|Jaina'),
 ('Guatemala', LA, r'Guatemala|Petén|Peten|Tikal'), ('Belize', LA, r'Belize'), ('Honduras', LA, r'Honduras|Copán|Copan|Ulúa|Ulua'),
 ('El Salvador', LA, r'El Salvador|Salvador \(country'), ('Nicaragua', LA, r'Nicaragua'),
 ('Costa Rica', LA, r'Costa Rica|Nicoya|Diquís|Diquis|Atlantic Watershed'), ('Panama', LA, r'Panama|Coclé|Cocle|Veraguas|Chiriquí|Chiriqui|Darién|Azuero|Kuna|Guna'),
 ('Colombia', LA, r'Colombia|Muisca|Quimbaya|Tairona|Calima|Sinú|Zenú|Tolima|Nariño|Bogotá|New Granada|San Agustín'),
 ('Venezuela', LA, r'Venezuela|Caracas'), ('Ecuador', LA, r'Ecuador|Valdivia|Jama-Coaque|Tolita|Tumaco|La Tolita|Manteño|Quito|Chorrera'),
 ('Peru', LA, r'Peru|Inca|Inka|Moche|Mochica|Nazca|Nasca|Wari|Huari|Chim[uú]|Paracas|Chancay|Chavín|Chavin|Recuay|Lambayeque|Sicán|Sican|Cusco|Cuzco|Lima\b|Ica\b|Vicús|Vicus|Cupisnique|Machu Picchu|Ychsma|Andean'),
 ('Bolivia', LA, r'Bolivia|Tiwanaku|Tiahuanaco|Potosí|Potosi|La Paz|Lake Titicaca'),
 ('Chile', LA, r'Chile|Mapuche|Santiago de Chile|Atacama'), ('Argentina', LA, r'Argentin|Buenos Aires|Patagonia|Aguada|Condorhuasi|Santa María'),
 ('Uruguay', LA, r'Uruguay|Montevideo'), ('Paraguay', LA, r'Paraguay'),
 ('Brazil', LA, r'Brazil|Brasil|Rio de Janeiro|São Paulo|Bahia|Amazon|Marajó|Marajoara|Santarém|Tapajós|Kayapo|Karajá'),
 ('Suriname', LA, r'Suriname|Surinam|Dutch Guiana'), ('Guyana', LA, r'Guyana|British Guiana|Demerara'), ('French Guiana', LA, r'French Guiana|Cayenne'),
 ('Cuba', LA, r'Cuba|Havana'), ('Haiti', LA, r'Haiti|Saint-Domingue'), ('Dominican Republic', LA, r'Dominican Republic|Santo Domingo|Hispaniola|Taíno|Taino'),
 ('Jamaica', LA, r'Jamaica'), ('Trinidad and Tobago', LA, r'Trinidad|Tobago'), ('Barbados', LA, r'Barbados'), ('Dominica', LA, r'Dominica\b'), ('Saint Kitts and Nevis', LA, r'Saint Kitts|St\.? Kitts|Nevis'), ('Saint Vincent and the Grenadines', LA, r'Saint Vincent|St\.? Vincent'), ('Bahamas', LA, r'Bahamas'),
 ('Saint Lucia', LA, r'Saint Lucia|St\.? Lucia'), ('Grenada', LA, r'Grenada'), ('Antigua and Barbuda', LA, r'Antigua'), ('Bermuda', NA, r'Bermuda'),
 ('Curaçao', LA, r'Curaçao|Curacao'), ('U.S. Virgin Islands', LA, r'Virgin Islands|St\.? Croix|St\.? Thomas'),
 # --- North America ---
 ('Canada', NA, r'Canad|Quebec|Québec|Montreal|Montréal|Toronto|Ontario|Nova Scotia|Newfoundland|British Columbia|Vancouver|Manitoba|Alberta|Saskatchewan|Yukon|Nunavut|Kwakwaka|Kwakiutl|Haida|Nuu-chah|Coast Salish|Tsimshian|Inuit|Inuk|Cree|Mi\'kmaq|Labrador|Baffin|Hudson Bay|Klondike|Nuxalk'),
 ('United States', NA, r'United States|\bUSA?\b|\bU\.S\.|(?<!South )(?<!Latin )(?<!Central )America(n)?|York Harbor|Newport|Long Island|' + US_STATES + '|' + US_CITIES + '|' + US_NATIONS + r'|Alaska|Pacific Northwest|Northwest Coast|Mississippian|Hopewell|Adena|Ancestral Puebloan|Anasazi|Mimbres|Hohokam|Mogollon'),
]
CR = [(n, r, re.compile(rx)) for n, r, rx in C]
# lines that name no place we can pin today
VAGUE = re.compile(r'^(Europe|Western Europe|Central Europe|Eastern Europe|Northern Europe|Southern Europe|Asia|East Asia|Central Asia|'
                   r'South Asia|Southeast Asia|Near East|Middle East|Ancient Near East|North Africa|West Africa|Central Africa\b|East Africa|'
                   r'Southern Africa|Africa|Oceania|Pacific|Melanesia|Polynesia|Micronesia$|Mediterranean|Roman Empire|Byzantine (tradition|world)|'
                   r'Islamic world|Arabia|Space|The Moon|Moon|Mars\b|Antarctica|At sea|International|Worldwide|Lunar|Earth orbit|'
                   r'Outer solar|Saturn orbit|South Georgia|Latin America|Caribbean|Scandinavia|Balkans|Levant|Caucasus|Himalaya|Silk Road|Steppe)')
ADJ = re.compile(r'(?i)(french|british|roman|english|dutch|spanish|portuguese|ottoman|american|german|danish|italian|russian|greek|venetian)$')
REGION_OF = {n: r for n, r, _ in C}
HIST = re.compile(r'^(Ancient|Classical|Roman|Byzant|Hellenistic|East Greek|West Greek|Magna Graecia|Arabia|Polynesia|Europe|Africa|Indigenous|Near East|Western Asia|Eastern Roman)')
OVERRIDE = {  # lines the rules get wrong, checked by hand
    'Europe (for the Ottoman market)': None, 'The Caucasus (Kazakh region)': None, 'South Georgia': None,
    'Carolingian, northern France': 'France', 'Carolingian, present-day France': 'France',
    'Byzantium, Russia, Moscow?, Byzantine period, 17th century': 'Russia', 'Magna Graecia (Southern Italy / Greece)': 'Italy',
    'Samoa (American Samoa)': 'American Samoa',
    'Bath': 'United States',  # VAULT: The Schooner Jane of Bath, Maine (only 'Bath' line on 13 Dec 2026)
}

def country(w):
    t = (w.get('region') or '').strip()
    if not t: return None
    # Arabia: the Qur'an and the Prophet's sayings were set down in the Hejaz; other 'Arabia' lines stay vague
    if t == 'Arabia' and re.search(r"Qur'an|Mohammad|Muhammad", w.get('title', '')): return 'Saudi Arabia'
    if t in OVERRIDE: return OVERRIDE[t]
    # "Ancient Greece (Ephesus)", "Roman Empire (Nicopolis, Greece)": the outer name is history, the bracket is the spot
    m = HIST.match(t)
    if m and '(' in t:
        inner = country({'region': t[t.index('(') + 1:].rstrip(')')})
        if inner: return inner
    if VAGUE.match(t) and not re.search(r'[(,/]', t): return None
    hits = []
    for k, (n, _, rx) in enumerate(CR):
        m = rx.search(t)
        if m:  # keep the whole word, so "Germany" is not mistaken for the adjective "German"
            w2 = re.match(r'[\w\'-]*', t[m.start():]).group(0)
            hits.append((m.start(), -len(m.group(0)), k, n, m.group(0) if m.group(0) == w2 else ''))
    # an adjective of empire ("French Polynesia", "British India", "Roman Egypt") names the ruler, not the place
    if len(hits) > 1:
        hits = [h for h in hits if not ADJ.match(h[4])] or hits
    if hits:
        return min(hits)[3]
    return None

def load():
    s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1
    return s, a, b, json.loads(s[a:b])

if __name__ == '__main__':
    s, a, b, d = load()
    cnt, miss, moved = Counter(), Counter(), Counter()
    for w in d:
        c = country(w)
        cnt[c] += 1
        if not c: miss[w.get('region') or ''] += 1
        # the map region was a guess (places.py fell back on macroRegion): take it from the country instead
        newplace = w.get('place')
        if c and not places.place(w)[1] and REGION_OF[c] != newplace:
            newplace = REGION_OF[c]; moved[(w.get('region'), w.get('place'), newplace)] += 1
        if '--apply' in sys.argv:
            if c: w['country'] = c
            else: w.pop('country', None)
            w['place'] = newplace
    print(len(cnt) - 1, 'countries;', sum(v for k, v in cnt.items() if k), 'works placed;', sum(miss.values()), 'not')
    if '-v' in sys.argv:
        for k, v in cnt.most_common(): print(v, k)
        print('--- not placed'); [print(v, k) for k, v in miss.most_common(80)]
        print('--- region changes'); [print(v, k) for k, v in moved.most_common(80)]
    if '--apply' in sys.argv:
        open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:]); print('applied')
