"""World schools, cultures, wares and named groups for the movement tags (Paul, 7 Dec 2026: be inclusive of other
kinds of art categories, groupings, schools and movements, from around the world where they apply).

movements.py imports this. Two lists:

 GROUPS_BY_MAKER: (tag, maker regex, years or None). Named groups Wikidata leaves out or files thinly, matched on the
   maker line (never "After", "Follower of", "Manner of", "Style of"), with the years the group was active so a
   maker's work outside them is not tagged.
 CULTURE: (tag, text regex, test). Read from the work's own record only: maker line, title, medium, region and the
   holder's culture line quoted in the auditNote (`culture()`), never the rest of the auditNote, whose boilerplate
   names other cultures. `test` narrows by place, kind of object (medGroup) or year.

Every tag here is a real, documented name for a school, court style, culture, ware or group. A work gets one only
when its own record says so (the place, the culture line, the ware's name, the maker); nothing is guessed from
how a picture looks.
"""
import re

CUL = re.compile(r"(?i)(?:culture as the record gives it|culture on the record|culture or place|culture line|holder's culture|holder's artist line|holder's maker line|holder's place or school|holder's place|"
                 r"culture label, the text|maker and culture line|\bculture)\s*[:'\"]?\s*([^.;\"]{1,90})")


def culture(w):
    out = []
    for m in CUL.finditer(w.get('auditNote') or ''):
        t = m.group(1).strip()
        t = t.replace('\n', ', ')
        if t.lower().startswith(('not given', 'none', 'and ', 'date', 'as the', 'or place', 'on the', 'line', 'label', 'medium', 'from', 'of the', 'in ')):
            continue
        out.append(t)
    return ' / '.join(out)


def rcblob(w):
    """Maker line, region and the holder's culture line: where a culture or court is stated, not a title about one."""
    return ' | '.join(str(w.get(k) or '') for k in ('artist', 'region')) + ' | ' + culture(w)


def blob(w):
    return ' | '.join(str(w.get(k) or '') for k in ('artist', 'title', 'medium', 'region')) + ' | ' + culture(w)


PAINT = {'Painting', 'Drawing & Watercolour', 'Book & Manuscript'}
CERAMIC = re.compile(r'(?i)porcelain|stoneware|earthenware|faience|ceramic|tin[- ]glaze|glaze|pottery|lustre|luster|terracotta|clay|tile|jar\b|bowl\b|dish\b|vase\b|ewer\b|plate\b')
TEXTILE = re.compile(r'(?i)textile|silk|wool|cotton|linen|weav|tapestry|embroider|blanket|rug\b|carpet|robe|kimono|kosode|furisode|shawl|serape|tunic|cloth|velvet|brocade|satin|damask')


def mg(w): return w.get('medGroup') or ''
def pl(w): return w.get('place') or ''
def yr(w):
    try: return float(w.get('yearNum'))
    except (TypeError, ValueError): return None


def paint(w, b): return mg(w) in PAINT
def cer(w, b): return bool(CERAMIC.search(w.get('medium') or '') or CERAMIC.search(w.get('title') or '')) and mg(w) not in PAINT | {'Print', 'Photograph'}
def tex(w, b): return mg(w) == 'Textile' or bool(TEXTILE.search(w.get('medium') or ''))
def place(*ps): return lambda w, b: pl(w) in ps
def both(*fs): return lambda w, b: all(f(w, b) for f in fs)
def before(y): return lambda w, b: yr(w) is not None and yr(w) < y
def between(a, z): return lambda w, b: yr(w) is not None and a <= yr(w) <= z
def notprint(w, b): return mg(w) not in ('Print', 'Photograph', 'Poster & Graphic', 'Film still', 'Map & Chart')
def anyw(w, b): return True

SA = place('South Asia')
SA_PAINT = both(SA, paint)
ISL = place('Middle East & North Africa', 'Central Asia', 'South Asia', 'Europe', 'Africa')
LAT = place('Latin America & Caribbean')
PRECOL = both(LAT, before(1560))
NA = place('North America')
EA = place('East Asia')
JP = lambda w, b: pl(w) == 'East Asia' and re.search(r'Japan|Japanese|Ryuky|Ryūky', b) is not None
CN = lambda w, b: pl(w) == 'East Asia' and re.search(r'China|Chinese', b) is not None
KR = lambda w, b: pl(w) == 'East Asia' and re.search(r'Korea', b) is not None
AF = place('Africa')
OC = place('Oceania')
SEA = place('Southeast Asia', 'South Asia')
EU = place('Europe')
INDIG_NA = lambda w, b: pl(w) == 'North America' and re.search(r'Lak[hȟ]?[oó]ta|Apsáalooke|\(Crow\)|Crow\b,|Cheyenne|Kiowa|Dak[hȟ]?[oó]ta|Blackfoot|Arapaho|Plains|Comanche|Osage|Pawnee|Assiniboine', b.split(' | ', 1)[1]) is not None

# (tag, pattern, test). Order matters only for reading; every match is kept.
CULTURE = [
    # India: Rajput and Pahari courts, other schools
    ('Mewar school', r'\bMewar|\bUdaipur', SA_PAINT), ('Bundi school', r'\bBundi\b', SA_PAINT), ('Kota school', r'\bKotah?\b', SA_PAINT),
    ('Kishangarh school', r'Kishangarh', SA_PAINT), ('Bikaner school', r'Bikaner', SA_PAINT), ('Amber and Jaipur school', r'\bJaipur|\bAmber\b', SA_PAINT),
    ('Marwar school', r'Jodhpur|Marwar', SA_PAINT), ('Malwa school', r'\bMalwa', SA_PAINT), ('Sirohi school', r'Sirohi', SA_PAINT),
    ('Deogarh school', r'Deogarh', SA_PAINT), ('Nathdwara school', r'Nathdwara|pich[h]?wai|pichvai', SA),
    ('Kangra school', r'Kangra', SA_PAINT), ('Basohli school', r'Basohli', SA_PAINT), ('Guler school', r'\bGuler', SA_PAINT),
    ('Chamba school', r'\bChamba', SA_PAINT), ('Mandi school', r'\bMandi\b', SA_PAINT), ('Nurpur school', r'Nurpur', SA_PAINT),
    ('Garhwal school', r'Garhwal', SA_PAINT), ('Kulu school', r'\bKull?u\b', SA_PAINT), ('Bilaspur school', r'Bilaspur', SA_PAINT),
    ('Mankot school', r'Mankot', SA_PAINT), ('Jammu school', r'\bJammu|Jasrota', SA_PAINT),
    ('Golconda school', r'Golconda', SA_PAINT), ('Bijapur school', r'Bijapur', SA_PAINT),
    ('Company painting', r'Company (school|style|painting)|East India Company|\bPatna\b|Murshidabad|Tanjore|Thanjavur|Trichinopoly', both(SA_PAINT, between(1740, 1900))),
    ('Jain painting', r'\bJain|Kalpa[- ]?s[uū]tra|Kalakacharya|K[aā]lak[aā]c[aā]rya', SA_PAINT),
    ('Gandhara art', r'Gandh[aā]ra', place('South Asia', 'Central Asia')), ('Mathura art', r'Mathura', SA),
    ('Chola bronzes', r'\bChola', both(SA, notprint)), ('Pala art', r'\bP[aā]la\b', both(SA, notprint)), ('Gupta art', r'\bGupta\b', SA),
    ('Amaravati school', r'Amaravati', SA),
    ('Tibetan Buddhist art', r'\bTibet', both(SA, notprint)), ('Newar art', r'Nepal|Newar|Kathmandu', both(SA, notprint)),
    # Southeast Asia
    ('Khmer art', r'Khmer|Angkor', both(SEA, before(1600))), ('Cham art', r'Champa|\bCham\b', SEA), ('Dvaravati art', r'Dv[aā]ravat[iī]', SEA),
    ('Lan Na art', r'Lan ?Na\b', SEA), ('Classical Javanese art', r'\bJava', both(SEA, before(1600), notprint)),
    ('Ikat', r'\b[Ii]kat\b', tex), ('Batik', r'\b[Bb]atik', tex), ('Tapis', r'\btapis\b|Lampung', tex),
    # Islamic courts and wares, older Near East
    ('Safavid art', r'Safavid', ISL), ('Timurid art', r'Timurid', ISL), ('Qajar art', r'Qajar', ISL), ('Ilkhanid art', r'Ilkhanid', ISL),
    ('Ottoman art', r'Ottoman', ISL), ('Mamluk art', r'Mamluk', ISL), ('Nasrid art', r'Nasrid', ISL), ('Seljuk art', r'Seljuk', ISL),
    ('Abbasid art', r'Abbasid', ISL), ('Umayyad art', r'Umayyad', ISL), ('Fatimid art', r'Fatimid', ISL),
    ('Persian painting', r'\bIran|Persia|Sha[h]?n[aā]m[ae]|Khamsa|Herat|Tabriz|Shiraz|Isfahan|Qazvin|Bukhara', both(place('Middle East & North Africa', 'Central Asia'), paint)),
    ('Tabriz school', r'Tabriz', paint), ('Herat school', r'Herat', paint), ('Shiraz school', r'Shiraz', paint),
    ('Isfahan school', r'Isfahan', paint), ('Qazvin school', r'Qazvin', paint), ('Bukhara school', r'Bukhara', paint),
    ('Iznik ware', r'Iznik|[İI]znik', cer), ('Kashan lustreware', r'Kashan', cer), ("Mina'i ware", r"[Mm]ina.?i\b", cer),
    ('Hispano-Moresque ware', r'Hispano-Moresque|Manises|Valencia', both(cer, EU)),
    ('Sasanian art', r'Sasanian|Sassanian', anyw), ('Achaemenid art', r'Achaemenid', anyw), ('Assyrian art', r'Assyria|Nimrud|Nineveh', anyw),
    ('Luristan bronzes', r'Luristan', anyw), ('Scythian art', r'Scythian', anyw), ('Sumerian art', r'Sumer', anyw),
    # Africa
    ('Benin court art', r'\bBenin\b|Nigeria \(Edo|Edo,? Nigeria|Edo peoples|\bEdo\b.*Nigeria', AF), ('Yoruba art', r'Yoruba', AF),
    ('Akan art', r'Asante|\bAkan\b', AF), ('Kongo art', r'Kongo', AF), ('Luba art', r'\bLuba\b', AF), ('Kuba art', r'\bKuba\b', AF),
    ('Chokwe art', r'Chokwe', AF), ('Dogon art', r'Dogon', AF), ('Bamana art', r'Bamana|Bambara', AF), ('Senufo art', r'Senufo', AF),
    ('Fang art', r'\bFang\b', AF), ('Nok culture', r'\bNok\b', AF), ('Ife art', r'\bIfe\b', AF), ('Igbo-Ukwu', r'Igbo-Ukwu', AF),
    ('Djenné terracotta', r'Djenn[eé]|Inland Niger Delta', AF), ('Bamum art', r'Bamum', AF), ('Kota reliquary art', r'\bKota\b.*(Gabon|Congo)|(Gabon|Congo).*\bKota\b', AF),
    ('Ethiopian art', r'Ethiopi|Gunda Gund|Lalibela|Gondar|Axum|Aksum', AF), ('Gondarine', r'Gondar', AF),
    ('Coptic art', r'Coptic', anyw), ('Nubian art', r'Nubia|Meroe|Kerma', anyw),
    # The Americas before Europe, and colonial Latin America
    ('Moche culture', r'Moche', PRECOL), ('Nazca culture', r'Nasca|Nazca', PRECOL), ('Maya art', r'\bMaya\b|Mayan', PRECOL),
    ('Aztec art', r'Aztec|Mexica\b|Tenochtitl', PRECOL), ('Olmec art', r'Olmec', PRECOL), ('Inca art', r'\bInca\b|\bInka\b', LAT),
    ('Chimú culture', r'Chim[uú]', PRECOL), ('Wari culture', r'\bWari\b|Huari', PRECOL), ('Paracas culture', r'Paracas', PRECOL),
    ('Teotihuacan', r'Teotihuac', PRECOL), ('Chancay culture', r'Chancay', PRECOL), ('Tiwanaku', r'Tiwanaku|Tiahuanaco', PRECOL),
    ('Chavín culture', r'Chav[ií]n', PRECOL), ('Sicán culture', r'Sic[aá]n|Lambayeque', PRECOL), ('Recuay culture', r'Recuay', PRECOL),
    ('Coclé culture', r'Cocl[eé]', PRECOL), ('Classic Veracruz', r'Veracruz', PRECOL), ('West Mexican shaft tomb art', r'Colima|Nayarit|Jalisco', PRECOL),
    ('Zapotec art', r'Zapotec', PRECOL), ('Mixtec art', r'Mixtec', PRECOL), ('Taíno art', r'Ta[ií]no', PRECOL), ('Muisca art', r'Muisca', PRECOL),
    ('Diquís culture', r'Diqu[ií]s', PRECOL), ('Huastec art', r'Huastec', PRECOL), ('Tolima culture', r'Tolima', PRECOL),
    ('Veraguas gold', r'Veraguas', PRECOL), ('Nicoya culture', r'Nicoya', PRECOL), ('Chupícuaro culture', r'Chup[ií]cuaro', PRECOL),
    ('Tlatilco culture', r'Tlatilco', PRECOL), ('Jaina figurines', r'Jaina', PRECOL), ('Sinú culture', r'\bSin[uú]\b', PRECOL),
    ('Cusco School', r'Cuzco|Cusco', both(LAT, between(1550, 1850), notprint)), ('Quito School', r'\bQuito', both(LAT, between(1550, 1850))),
    ('Spanish colonial art', r'Viceroyalty|New Spain|Peru|Bolivia|Mexico|Ecuador|Colombia|Guatemala', both(LAT, between(1540, 1830), paint)),
    ('New Mexican santos', r'retablo|bulto|santero', both(NA, between(1750, 1900))),
    # Indigenous North America
    ('Diné weaving', r'Navajo|Din[eé]\b', both(NA, tex)), ('Pueblo pottery', r'Pueblo|Acoma|Zuni|Hopi|\bZia\b|Santa Clara|San Ildefonso|Sikyatki|Cochiti|Mimbres', both(NA, cer)),
    ('Plains art', r'.', both(INDIG_NA, lambda w, b: mg(w) not in ('Photograph', 'Painting', 'Print'))), ('Ledger art', r'[Ll]edger', NA),
    ('Eastern Woodlands art', r'Anishinaabe|Ojibwe|Haudenosaunee|Iroquois|Nehiyawak|\bCree\b|Seneca|Mi.kmaq|Potawatomi|Huron|Wendat|Odawa|Menominee|Ho-Chunk|Lenape|Delaware', both(NA, lambda w, b: mg(w) not in ('Photograph', 'Painting', 'Print'))),
    ('Northwest Coast art', r'Northwest Coast|Tlingit|L[ií]ng[ií]t|Haida|Kwakw|Tsimshian|Nuu-chah|Heiltsuk', NA),
    ('Mississippian culture', r'Cahokia|Mississippi(an)? Flood|Mississippian', NA), ('Ancestral Puebloan', r'Ancestral Pueblo|Mesa Verde|Anasazi', NA),
    ('Hopewell culture', r'Hopewell|Ohio Valley', both(NA, before(800))),
    # Oceania
    ('Māori art', r'M[aā]ori', OC), ('Rapa Nui art', r'Rapa Nui|Easter Island', OC), ('Hawaiian art', r'Hawai', OC),
    ('Sepik art', r'Sepik', OC), ('Malagan', r'New Ireland', OC), ('Marquesan art', r'Marquesa', OC), ('Aboriginal Australian art', r'Arnhem|Aboriginal', OC),
    # China
    ('Chinese ritual bronzes', r'Shang|Zhou|Warring States|Spring and Autumn', both(CN, before(-200), lambda w, b: 'bronze' in (w.get('medium') or '').lower())),
    ('Mingqi (tomb figures)', r'(?i)tomb (figure|guardian|model)|mingqi|funerary (figure|model)', both(CN, before(1000), lambda w, b: mg(w) in ('Sculpture', 'Craft & Object'))),
    ('Tang sancai', r'[Ss]ancai|[Tt]hree-colou?r', both(CN, cer)), ('Longquan celadon', r'Longquan', CN), ('Yue ware', r'\bYue ware', CN),
    ('Ding ware', r'\bDing ware|\bDing\b kiln', CN), ('Jun ware', r'\bJun ware|\bJun\b', both(CN, cer)), ('Cizhou ware', r'Cizhou|Tz.u-chou', CN),
    ('Jian ware', r'\bJian ware|[Tt]emmoku|[Tt]enmoku|hare.s[- ]fur', both(CN, cer)), ('Dehua porcelain', r'Dehua|[Bb]lanc de [Cc]hine', CN),
    ('Yixing ware', r'Yixing', CN), ('Famille rose', r'[Ff]amille rose', anyw), ('Famille verte', r'[Ff]amille verte', anyw),
    ('Kraak ware', r'[Kk]raak', anyw), ('Blue-and-white porcelain', r'[Bb]lue[- ]and[- ]white|underglaze (cobalt )?blue', both(cer, lambda w, b: 'porcelain' in (w.get('medium') or '').lower())),
    ('Jingdezhen porcelain', r'Jingdezhen', cer), ('Kesi', r'\b[Kk]esi\b|[Kk].o-ssu', tex), ('Suzhou prints', r'Suzhou|Gusu|Taohuawu', both(CN, lambda w, b: mg(w) == 'Print')),
    ('Carved lacquer', r'[Cc]arved (red |cinnabar )?lacquer|[Cc]innabar lacquer|\btixi\b', anyw), ('Cloisonné', r'[Cc]loisonn', anyw),
    # Japan
    ('Imari ware', r'\bImari|\bArita', both(JP, cer)), ('Kakiemon', r'Kakiemon', anyw), ('Nabeshima ware', r'Nabeshima', both(JP, cer)),
    ('Kutani ware', r'Kutani|[Aa]ode', both(JP, cer)), ('Satsuma ware', r'Satsuma', both(JP, cer)), ('Seto ware', r'\bSeto\b', both(JP, cer)),
    ('Oribe ware', r'Oribe', both(JP, cer)), ('Raku ware', r'\bRaku\b', both(JP, cer)), ('Shino ware', r'\bShino\b', both(JP, cer)),
    ('Kyō ware', r'Kyoto ware|Ky[oō]-yaki|Ky[oō] ware|Ninsei', both(JP, cer)), ('Negoro ware', r'Negoro', JP),
    ('Nanban art', r'Nanban|Namban', anyw), ('Noh costume', r'\bN[oō]h?\b.*(robe|costume)|karaori|nuihaku|atsuita|surihaku|ch[oō]ken|hangire', both(JP, tex)),
    ('Bingata', r'[Bb]ingata', anyw), ('Ōtsu-e', r'[OŌ]tsu-e', anyw), ('Surimono', r'[Ss]urimono', anyw), ('Netsuke', r'[Nn]etsuke', anyw),
    ('Maki-e', r'maki-e|makie\b|[Mm]aki-e', both(JP, lambda w, b: mg(w) not in PAINT)),
    # Korea
    ('Goryeo celadon', r'Goryeo|Kory[oŏ]', both(KR, cer)), ('Buncheong ware', r'[Bb]uncheong|[Pp]unch.ong', both(KR, cer)),
    ('Chaekgeori', r'[Cc]haekgeori|[Bb]ooks and [Ss]cholar', KR), ('Minhwa', r'[Mm]inhwa|[Ff]olk painting', KR),
    # Ancient Mediterranean
    ('Black-figure pottery', r'[Bb]lack[- ]?[Ff]igure', anyw), ('Red-figure pottery', r'[Rr]ed[- ]?[Ff]igure', anyw), ('White-ground technique', r'[Ww]hite[- ]?[Gg]round', both(EU, cer)),
    ('Geometric art', r'Geometric', both(EU, before(-650), cer)), ('Corinthian vase painting', r'Corinth', both(EU, before(-500), cer)),
    ('Apulian vase painting', r'Apulia', both(EU, cer)), ('Cycladic art', r'Cycladic', anyw), ('Minoan art', r'Minoan', anyw),
    ('Mycenaean art', r'Mycenae', anyw), ('Hellenistic art', r'Hellenistic', anyw), ('Etruscan art', r'Etrusc|Etruria', anyw),
    ('Fayum mummy portraits', r'Fayum|[Mm]ummy [Pp]ortrait|Romano-Egyptian', anyw), ('Amarna art', r'Amarna', anyw),
    ('Roman wall painting', r'Pompeii|Boscoreale|Boscotrecase|Herculaneum', both(EU, lambda w, b: mg(w) in ('Painting', 'Building & Site') or 'fresco' in b.lower())),
    # Medieval and later Europe
    ('Byzantine art', r'Byzant', anyw), ('Post-Byzantine art', r'Byzantine tradition|[Pp]ost-Byzantine', anyw),
    ('Cretan school', r'Cretan|Crete', both(EU, between(1400, 1800), paint)), ('Novgorod school', r'(?<!Nizhny-)(?<!Nizhny )(?<!Nizhniy )Novgorod', both(paint, before(1700))), ('Stroganov school', r'Stroganov', anyw),
    ('Russian icon painting', r'Russia', both(EU, lambda w, b: re.search(r'(?i)\bicon\b', (w.get('title') or '') + ' ' + (w.get('medium') or '')) is not None)),
    ('Armenian manuscript illumination', r'Armenia', both(lambda w, b: mg(w) == 'Book & Manuscript')),
    ('Insular art', r'Insular|Hiberno-Saxon', anyw), ('Carolingian art', r'Carolingian', anyw), ('Ottonian art', r'Ottonian', anyw),
    ('Mosan art', r'Mosan|Meuse', anyw), ('Limoges enamel', r'Limoges', lambda w, b: 'enamel' in b.lower()),
    ('Romanesque art', r'Romanesque', anyw), ('Gothic art', r'(?<!Revival )\bGothic\b(?! Revival)', both(EU, before(1550))),
    ('Opus Anglicanum', r'Opus Anglicanum', anyw), ('Nottingham alabaster', r'Nottingham|English alabaster|England.*alabaster|alabaster.*England', both(EU, before(1560))),
    ('Delftware', r'\bDelft', both(cer, EU)), ('Maiolica', r'[Mm]aiolica|[Mm]ajolica|Urbino|Deruta|Faenza|Gubbio|Castel Durante|Montelupo|Cafaggiolo|Casteldurante', both(cer, EU)),
    ('French faience', r'Nevers|Rouen|Moustiers|Marseille|Strasbourg', both(cer, EU, lambda w, b: 'faience' in b.lower())),
    ('Meissen porcelain', r'Meissen', cer), ('Sèvres porcelain', r'S[eè]vres|Vincennes', cer), ('Chelsea porcelain', r'Chelsea', both(cer, EU)),
    ('Wedgwood', r'Wedgwood', anyw), ('Staffordshire pottery', r'Staffordshire', cer), ('Palissy ware', r'Palissy', anyw),
    ('Rhenish stoneware', r'Raeren|Westerwald|Siegburg|Frechen', cer), ('Venetian glass', r'Murano|Venice|Venetian', lambda w, b: 'glass' in (w.get('medium') or '').lower()),
    ('Gobelins tapestry', r'Gobelins', tex), ('Beauvais tapestry', r'Beauvais', tex), ('Brussels tapestry', r'Brussels', both(tex, lambda w, b: 'tapestry' in b.lower())),
    ('Millefleur tapestry', r'[Mm]ille-?fleur', tex), ('Toile de Jouy', r'Jouy|Oberkampf|[Tt]oile de', tex), ('Chinoiserie', r'[Cc]hinoiserie', anyw),
    ('Boulle work', r'Boulle', anyw), ('Pietra dura', r'[Pp]ietra dura|[Cc]ommesso', anyw), ('Micromosaic', r'[Mm]icro-?mosaic', anyw),
    # North American crafts and photography groups
    ('American folk art', r'(?i)quilt|sampler|fraktur|weathervane|scrimshaw|hooked rug|coverlet|mourning (picture|embroidery)|theorem|limner|decoy|\bfolk|fire (company|hat|bucket)|hose company|parade (hat|cape)|whirligig|tinsel picture|sand picture|silhouette', both(NA, lambda w, b: not INDIG_NA(w, b))),
    ('Amish quilt', r'Amish', NA), ('Pennsylvania German folk art', r'[Ff]raktur|Pennsylvania German', NA),
    ('American art pottery', r'Rookwood|Grueby|Newcomb|Teco\b|Van Briggle|Marblehead|Fulper|Cowan|Pewabic|Dedham|Overbeck Pottery|Overbeck sisters|Paul Revere Pottery|Saturday Evening Girls', anyw),
    ('Shaker', r'\bShaker\b', NA), ('Photochrom', r'[Pp]hotochrom(?!e [Ee]ngraving)', anyw),
    ('WPA Federal Art Project', r'Federal Art Project|Federal Theatre|Works Progress|\bWPA\b', both(NA, between(1935, 1944))),
    ('Index of American Design', r'Index of American Design', anyw),
]
CULTURE = [(t, re.compile(p), f) for t, p, f in CULTURE]

# Named groups by maker, with active years. Spellings are the site's.
GROUPS_BY_MAKER = [
    # China
    ('Zhe School', r'\bDai Jin\b|\bWu Wei\b|\bZhang Lu\b|\bJiang Song\b|\bLü Ji\b|\bLu Ji\b|\bZhou Wenjing\b', None),
    ('Orthodox School (Four Wangs)', r'\bWang Shimin\b|\bWang Jian\b|\bWang Hui\b|\bWang Yuanqi\b|\bWu Li\b|\bYun Shouping\b|\bYun Shou-p', None),
    ('Yangzhou Eccentrics', r'\bJin Nong\b|\bHuang Shen\b|\bLi Shan\b|\bWang Shishen\b|\bGao Xiang\b|\bZheng Xie\b|\bZheng Banqiao\b|\bLi Fangying\b|\bLuo Pin\b|\bGao Fenghan\b|\bHua Yan\b|\bMin Zhen\b|\bBian Shoumin\b', None),
    ('Shanghai School', r'\bRen Bonian\b|\bRen Yi\b|\bRen Xiong\b|\bRen Xun\b|\bWu Changshuo\b|\bWu Changshi\b|\bZhao Zhiqian\b|\bXu Gu\b|\bPu Hua\b|\bQian Hui.?an\b|\bNi Tian\b|\bWang Zhen\b|\bHu Gongshou\b|\bZhu Cheng\b', (1840, 1931)),
    ('Individualists', r'\bBada Shanren\b|\bZhu Da\b|\bShitao\b|\bShi Tao\b|\bKuncan\b|\bHongren\b|\bHong Ren\b', None),
    ('Anhui School', r'\bXiao Yuncong\b|\bHongren\b|\bCha Shibiao\b|\bSun Yi\b|\bMei Qing\b', None),
    ('Nanjing School', r'\bGong Xian\b|\bFan Qi\b|\bGao Cen\b|\bZou Zhe\b|\bWu Hong\b|\bYe Xin\b|\bHu Zao\b|\bXie Sun\b', None),
    ('Songjiang School', r'\bDong Qichang\b|\bChen Jiru\b|\bZhao Zuo\b|\bShen Shichong\b', None),
    ('Four Masters of the Yuan', r'\bHuang Gongwang\b|\bWu Zhen\b|\bNi Zan\b|\bWang Meng\b', None),
    ('Ma-Xia School', r'\bMa Yuan\b|\bXia Gui\b|\bMa Lin\b|\bMa Kui\b', None),
    ('Qing court painting', r'Castiglione|Lang Shining|Attiret|Sichelbart|de Poirot|\bLeng Mei\b|\bJiao Bingzhen\b|\bDing Guanpeng\b|\bXu Yang\b|\bJin Tingbiao\b|\bZou Yigui\b|\bYuan Jiang\b|\bYuan Yao\b|\bZhang Zongcang\b|\bYu Sheng\b|\bQian Weicheng\b|\bDong Bangda\b|\bZhang Ruoai\b|\bZou Yuandou\b|\bZhang Wei\b', (1660, 1850)),
    ('Lingnan School', r'\bGao Jianfu\b|\bGao Qifeng\b|\bChen Shuren\b|\bJu Lian\b|\bJu Chao\b', None),
    ('Literati painting', r'\bShen Zhou\b|\bWen Zhengming\b|\bDong Qichang\b|\bNi Zan\b|\bHuang Gongwang\b|\bWang Meng\b|\bWu Zhen\b|\bMi Fu\b|\bSu Shi\b|\bZhao Mengfu\b|\bChen Chun\b|\bXu Wei\b|\bLu Zhi\b|\bWen Jia\b|\bWen Boren\b|\bQian Xuan\b', None),
    # Japan
    ('Nanga (literati painting)', r'Ike no Taiga|Ike Taiga|Yosa Buson|\bBuson\b|Uragami Gyokud|Tani Bunch|Watanabe Kazan|Tanomura Chikuden|Gion Nankai|Sakaki Hyakusen|Yanagisawa Kien|Okada Beisanjin|Okada Hank|Nakabayashi Chikut|Tomioka Tessai|Kuwayama Gyokush|Noro Kaiseki|Kushiro Unsen|Aoki Mokubei|Uragami Shunkin|Yamamoto Baiitsu', None),
    ('Zenga', r'Hakuin|Sengai|T[oō]rei|\bJiun\b|Deigan|Fūgai|Fugai|Gocho|Nantenb[oō]', None),
    ('Kaigetsudō school', r'Kaigetsud[oō]', None), ('Kei school', r'\bUnkei\b|\bKaikei\b|\bK[oō]kei\b|\bTankei\b|\bJ[oō]kei\b', (1100, 1450)),
    ('Soga school', r'Soga (Ch|Nich|Sh[oō]sh|Dasoku)', None), ('Edo eccentrics', r'It[oō] Jakuch|Soga Sh[oō]haku|Nagasawa Rosetsu', None),
    ('Kamigata-e (Osaka prints)', r'Shunk[oō]sai Hokush|Ashiyuki|Hirosada|Yoshitaki|Shigeharu|Hokuei|Shunbaisai|Gigad[oō]|Ry[uū]sai Shigeharu|Sadamasu|Kunimasu|Hokush[uū]', None),
    ('Sōsaku-hanga', r'Yamamoto Kanae|Onchi K[oō]shir|Hiratsuka Un|Tanaka Ky[oō]kichi|Fujimori Shizuo|Kawakami Sumio|Maekawa Senpan|Hiratsuka', (1904, 1960)),
    ('Yokohama-e', r'Sadahide|Yoshikazu|Yoshitora|Hiroshige II|Yoshiiku', (1859, 1872)),
    # Korea
    ('Joseon genre painting', r'Kim Hong-?do|Sin Yun-?bok|Kim Deuk-?sin|Yun Du-?seo', None), ('True-view landscape', r'Jeong Seon|Chŏng Sŏn|Gang Se-?hwang', None),
    # India
    ('Bengal School', r'Abanindranath|Nandalal Bose|Asit Kumar Haldar|Gaganendranath|Kshitindranath', None),
    # Persia and Mughal court painters by name
    ('Mughal painting', r'Basawan|Basavana|Daswanth|Dasvanth|Miskin|Kesu Das|Kesav Das|Lal\b|Mansur\b|Abu.l Hasan|Bichitr|Govardhan|Manohar|Bishandas|Payag|Balchand|Hashim|Farrukh Beg|Abd al-Samad|Mir Sayyid Ali|Dharmadasa|Sanwalah|Mukund|Jagannath|Shankar\b|Nanha|Chitarman|Inayat|Daulat|Murad\b|Fayzullah|Fayz Allah', both(lambda w, b: pl(w) == 'South Asia', paint)),
    ('Safavid art', r'Sultan Muhammad|Riza.?yi.?Abbasi|Reza Abbasi|Aqa Mirak|Mir Musavvir|Dust Muhammad|Mirza Ali|Sadiqi Beg|Mu.in Musavvir|Shaykh Muhammad|Abd al-Aziz|Siyavush|Muhammad Zaman|Muhammad Qasim|Afzal al-Husayni', None),
    ('Timurid art', r'Bihzad|Behzad|Mirak Naqqash|Qasim .Ali|Ghiyath al-Din', None),
    # Europe: earlier groups
    ('Danube School', r'Altdorfer|Wolf Huber|Hirschvogel|Hirsvogel|Hans Lautensack', (1500, 1560)),
    ('Haarlem Mannerists', r'Goltzius|Cornelis Cornelisz|Cornelis van Haarlem|Karel van Mander|Jacob Matham|Jan Muller|Jan Saenredam', (1583, 1620)),
    ('Antwerp Mannerists', r'Master of 1518|Jan de Beer|Adriaen Ysenbrandt|Jan Wellens de Cock|Pieter Coecke|Master of the Antwerp Adoration|Dirck Jacobsz. Vellert|Vellert', (1500, 1540)),
    ('Leonardeschi', r'Bernardino Luini|Boltraffio|Andrea Solario|Giampietrino|Marco d.Oggiono|Cesare da Sesto|Francesco Melzi|Sala[iì]\b', None),
    ('Bamboccianti', r'Pieter van Laer|Jan Miel|Michael Sweerts|Michelangelo Cerquozzi|Jan Asselijn|Johannes Lingelbach|Karel Dujardin|Thomas Wijck', (1625, 1680)),
    ('Leiden fijnschilders', r'Gerrit Dou|Gerard Dou|Frans van Mieris|Willem van Mieris|Godfried Schalcken|Pieter van Slingelandt|Quiringh van Brekelenkam|Gabriël Metsu|Gabriel Metsu|Dominicus van Tol|Arie de Vois', (1630, 1720)),
    ('Neapolitan school', r'Jusepe de Ribera|Luca Giordano|Massimo Stanzione|Mattia Preti|Francesco Solimena|Bernardo Cavallino|Salvator Rosa|Aniello Falcone|Giuseppe Recco|Giovan Battista Ruoppolo|Francesco de Mura|Corrado Giaquinto|Battistello', (1600, 1780)),
    ('Troubadour style', r'Fleury Richard|Pierre R[eé]voil|Fran[cç]ois-Marius Granet|Alexandre-[EÉ]variste Fragonard|Jean-Baptiste Mallet', (1800, 1850)),
    # Europe: 19th- and early 20th-century groups
    ('Glasgow Boys', r'James Guthrie|John Lavery|E\. A\. Walton|Edward Arthur Walton|Edward Atkinson Hornel|E\. A\. Hornel|George Henry(?! ?[A-Z][a-z])|Joseph Crawhall|Arthur Melville|James Paterson|William Kennedy|Alexander Roche|Thomas Millie Dow', (1880, 1900)),
    ('Les XX', r'James Ensor|Fernand Khnopff|Th[ée]o van Rysselberghe|Georges Lemmen|Willy Finch|Alfred William Finch|Henry van de Velde|Anna Boch|F[ée]licien Rops|Guillaume Vogels|Dario de Regoyos|Frantz Charlet|Paul Du Bois', (1883, 1893)),
    ('Camden Town', r'Walter (Richard )?Sickert|Spencer Gore|Harold Gilman|Charles Ginner|Robert Bevan|Malcolm Drummond|William Ratcliffe', (1905, 1915)),
    ('Munich school', r'Wilhelm Leibl|Wilhelm von Diez|Franz von Defregger|Eduard von Gr[üu]tzner|Ludwig L[öo]fftz|Wilhelm Tr[üu]bner|Carl Schuch', (1860, 1890)),
    ('Amsterdam Impressionism', r'George Hendrik Breitner|Isaac Israels|Willem Witsen|Willem de Zwart|Eduard Karsen', (1880, 1910)),
    ('Tonalism', r'George Inness', (1879, 1894)),
    ('Tonalism', r'Dwight (William )?Tryon|Thomas (Wilmer )?Dewing|Alexander (Helwig )?Wyant|Ralph (Albert )?Blakelock|Birge Harrison|Leon Dabo|J\. Francis Murphy|Charles Warren Eaton|Henry Ward Ranger', (1880, 1915)),
    ('Bolognese school', r'Annibale Carracci|Ludovico Carracci|Agostino Carracci|Guido Reni|Domenichino|Domenico Zampieri|Guercino|Francesco Albani|Giovanni Lanfranco', (1580, 1670)),
    ('School of Fontainebleau', r'School of Fontainebleau|Rosso Fiorentino|Primaticcio|Niccol[òo] dell.Abbate|L[ée]on Davent|Antonio Fantuzzi|Jean Mignon', (1530, 1610)),
    ('Gothic Revival', r'Augustus Welby Northmore Pugin|A\. ?W\. ?N\. Pugin|Edward Welby Pugin|William Burges', (1830, 1900)),
    ('Vorticism', r'Wyndham Lewis|Edward Wadsworth|Gaudier-Brzeska|David Bomberg|William Roberts|Christopher (Richard Wynne )?Nevinson', (1913, 1920)),
    ('School of Avignon', r'Enguerrand Quarton|Enguerrand Charonton|Nicolas Froment|Josse Lieferinxe|Master of the Aix Annunciation', (1430, 1520)),
    ('Kyō-Kanō School', r'Kan[oō] Sanraku|Kan[oō] Sansetsu|Kan[oō] Ein[oō]', (1580, 1700)),
    ('Nanpin school', r'Shen Quan|Shen Nanpin|S[oō] Shiseki|Kumashiro Y[uū]hi|Kakutei|Kaigan J[oō]k[oō]|S[oō] Shizan', (1730, 1830)),
    ('Hara school of painters', r'Hara Zaich[uū]|Hara Zaimei|Hara Zaish[oō]|Hara Zaisen', (1770, 1880)),
    ('New Sculpture', r'Alfred Gilbert|Hamo Thornycroft|Alfred Drury|George Frampton|Bertram Mackennal|Goscombe John|Frederic(k)? Leighton|Harry Bates|Frederick Pomeroy|Onslow Ford', lambda w, b: re.search(r'bronze|marble|sculpt|statue|statuette', (w.get('medium') or '')+' '+(w.get('title') or ''), re.I) and (w.get('yearNum') or 0) >= 1877 and (w.get('yearNum') or 0) <= 1914),
    ('Glasgow Style', r'Mackintosh|Margaret Macdonald|Frances MacNair|Herbert MacNair|Jessie M\. King|Jessie Marion King|Talwin Morris', (1890, 1920)),
    ('Newlyn School', r'Stanhope Forbes|Elizabeth (Armstrong )?Forbes|Walter Langley|Frank Bramley|Henry Scott Tuke|Norman Garstin|Thomas Cooper Gotch|Edwin Harris|Harold Harvey|Laura Knight|Lamorna Birch', (1880, 1930)),
    ('Scottish Colourists', r'Peploe|J\. D\. Fergusson|John Duncan Fergusson|Cadell|Leslie Hunter', (1905, 1931)),
    ('Etching revival', r'Seymour Haden|Francis Seymour Haden|Félix Bracquemond|Felix Bracquemond|Charles Meryon|Adolphe Appian|Maxime Lalanne|Frank Short|Muirhead Bone|D\. Y\. Cameron|David Young Cameron|James McBey|Frederick Griggs|Alphonse Legros|Félix Buhot|Felix Buhot|Auguste Delâtre', (1850, 1931)),
    ('Worpswede artists', r'Modersohn|Heinrich Vogeler|Fritz Mackensen|Fritz Overbeck|Hans am Ende|Carl Vinnen', (1889, 1910)),
    ('Berlin Secession', r'Max Liebermann|Lovis Corinth|Max Slevogt|Walter Leistikow|Lesser Ury|Ludwig von Hofmann', (1898, 1913)),
    ('Munich Secession', r'Franz von Stuck|Fritz von Uhde|Wilhelm Trübner|Hugo von Habermann|Bruno Piglhein|Leo Putz', (1892, 1914)),
    ('Dachau artists colony', r'Adolf Hölzel|Adolf H[oö]lzel|Ludwig Dill|Arthur Langhammer', (1888, 1910)),
    ('Darmstadt Artists Colony', r'Olbrich|Peter Behrens|Hans Christiansen|Ludwig Habich|Patriz Huber', (1899, 1914)),
    ('Fairy painting', r'Joseph Noel Paton|Richard Dadd|John Anster Fitzgerald|Edward Robert Hughes|Edwin Landseer|Ida Rentoul Outhwaite|John Simmons|Richard Doyle|Arthur Rackham|Daniel Maclise|Francis Danby|Eleanor Fortescue-Brickdale|Warwick Goble|Edmund Dulac|Kay Nielsen|Charles Altamont Doyle|Amelia Jane Murray|Thomas Heatherley|John George Naish|Robert Huskisson', (1780, 1930)),
    ('Jugendstil', r'Otto Eckmann|Peter Behrens|Hans Christiansen|Bernhard Pankok|Richard Riemerschmid|Hermann Obrist|Fidus|Ludwig von Hofmann|Heinrich Vogeler|Thomas Theodor Heine|Bruno Paul|Joseph Maria Olbrich|Ephraim Moses Lilien|Melchior Lechter|Josef Sattler|Hans Unger|Otto Ubbelohde|Walter Leistikow|Emil Rudolf Weiss|Fritz Erler|Angelo Jank|Julius Diez|Bernhard Wenig|Paul Bürck', (1894, 1914)),
    ('Hagenbund', r'Oskar Laske|Ludwig Ferdinand Graf|Carl O\. Czeschka|Joseph Urban|Heinrich Lefler|Wilhelm Thöny|Anton Hanak', (1900, 1930)),
    ('Mir iskusstva', r'Léon Bakst|Leon Bakst|Alexandre Benois|Konstantin Somov|Ivan Bilibin|Mstislav Dobuzhinsky|Eugene Lanceray|Yevgeny Lanceray|Alexander Golovin|Anna Ostroumova|Nicholas Roerich|Boris Kustodiev|Zinaida Serebriakova|Valentin Serov', (1898, 1927)),
    ('Jack of Diamonds', r'Aristarkh Lentulov|Ilya Mashkov|Pyotr Konchalovsky|Robert Falk|Aleksandr Kuprin|Vasily Rozhdestvensky', (1910, 1917)),
    ('Nagybánya artists colony', r'Károly Ferenczy|Ferenczy|Simon Hollósy|Hollósy|István Réti|Béla Iványi-Grünwald|Iványi-Grünwald|János Thorma|István Csók', (1896, 1930)),
    ('The Eight (Hungary)', r'Károly Kernstok|Kernstok|Róbert Berény|Béla Czóbel|Ödön Márffy|Dezső Orbán|Bertalan Pór|Dezső Czigány|Lajos Tihanyi', (1909, 1912)),
    ('Polish Formists', r'Chwistek|Czyżewski|Pronaszko|Zamoyski|Jan Hrynkowski|Konrad Winkler|Tytus Czyżewski', (1917, 1922)),
    ('Golden Age of Finnish Art', r'Gallen-Kallela|Albert Edelfelt|Pekka Halonen|Eero Järnefelt|Helene Schjerfbeck|Venny Soldan|Juho Rissanen|Fanny Churberg|Victor Westerholm|Hugo Simberg|Magnus Enckell|Ellen Thesleff', (1880, 1920)),
    ('Varberg School', r'Karl Nordström|Nils Kreuger|Richard Bergh', (1893, 1896)), ('The Opponents (Konstnärsförbundet)', r'Ernst Josephson|Karl Nordström|Nils Kreuger|Richard Bergh|Eugène Jansson|Carl Larsson|Ivar Arosenius', (1885, 1920)),
    ('Funen Painters', r'Fritz Syberg|Johannes Larsen|Peter Hansen|Anna Syberg|Poul S\. Christiansen', (1890, 1930)),
    ('Dutch Luminism', r'Jan Toorop|Piet Mondrian|Jan Sluijters|Leo Gestel|Kees van Dongen', (1905, 1914)),
    ('Bergen School', r'Leo Gestel|Charley Toorop|Arnout Colnot|Piet Wiegman|Matthieu Wiegman|Dirk Filarski|Jaap Weyand', (1915, 1931)),
    ('Tervuren School', r'Hippolyte Boulenger|Isidore Verheyden|Alphonse Asselbergs|Joseph Coosemans', (1860, 1890)),
    ('Macchiaioli', r'Giovanni Fattori|Silvestro Lega|Telemaco Signorini|Giuseppe Abbati|Raffaello Sernesi|Odoardo Borrani|Vincenzo Cabianca|Adriano Cecioni|Cristiano Banti|Vito D.Ancona|Federico Zandomeneghi', (1855, 1890)),
    ('School of Paris', r'Modigliani|Chaïm Soutine|Chaim Soutine|Jules Pascin|Moïse Kisling|Tsuguharu Foujita|Marc Chagall|Ossip Zadkine|Brâncuși|Brancusi|Michel Kikoïne|Pinchus Krémègne|Mela Muter|Marie Vassilieff|Tadeusz Makowski|Eugeniusz Zak|Louis Marcoussis', (1905, 1940)),
    ('Section d\'Or', r'Jacques Villon|Albert Gleizes|Jean Metzinger|Roger de La Fresnaye|Francis Picabia|Juan Gris|František Kupka|Frantisek Kupka|Louis Marcoussis|Raymond Duchamp-Villon|Henri Le Fauconnier|Auguste Herbin', (1911, 1925)),
    # Americas
    ('Ten American Painters', r'Childe Hassam|J\. Alden Weir|Julian Alden Weir|John Henry Twachtman|Willard Metcalf|Willard Leroy Metcalf|Edward Simmons|Edmund C\. Tarbell|Edmund Charles Tarbell|Frank W\. Benson|Frank Weston Benson|Thomas Wilmer Dewing|Robert Reid|Joseph DeCamp|Joseph Rodefer DeCamp|William Merritt Chase', (1897, 1918)),
    ('Boston School', r'Edmund C\. Tarbell|Edmund Charles Tarbell|Frank W\. Benson|Frank Weston Benson|William McGregor Paxton|Philip Leslie Hale|Lilian Westcott Hale|Joseph DeCamp|Joseph Rodefer DeCamp|William Worcester Churchill|Gretchen Rogers', (1890, 1930)),
    ('Old Lyme Art Colony', r'Willard Metcalf|Henry Ward Ranger|Everett Warner|Will Howe Foote|Guy C\. Wiggins|Allen Butler Talcott|Frank Vincent DuMond', (1899, 1930)),
    ('Taos Society of Artists', r'Eanger Irving Couse|E\. Irving Couse|Joseph Henry Sharp|Ernest L\. Blumenschein|Ernest Blumenschein|Bert Geer Phillips|Oscar E\. Berninghaus|W\. Herbert Dunton|Walter Ufer|Victor Higgins|E\. Martin Hennings|Kenneth Adams|Catharine Critcher', (1898, 1931)),
    ('Stieglitz circle', r'John Marin|Arthur Dove|Marsden Hartley|Georgia O.Keeffe|Alfred Maurer|Alfred H\. Maurer|Max Weber|Abraham Walkowitz|Paul Strand|Charles Demuth|Oscar Bluemner', (1908, 1931)),
    ('Prairie School', r'Frank Lloyd Wright|Purcell|Elmslie|Walter Burley Griffin|Marion Mahony|George Washington Maher|George W\. Maher|Robert C\. Spencer|Dwight Perkins|Louis Sullivan', (1890, 1925)),
    ('Official war artists (AEF)', r'George Matthews Harding|George Harding|Harvey Dunn|Harry Townsend|Harry Everett Townsend|William James Aylward|J\. André Smith|Jules André Smith|Wallace Morgan|Ernest Peixotto|Ernest Clifford Peixotto', (1917, 1919)),
    ('FSA photography', r'Dorothea Lange|Walker Evans|Arthur Rothstein|Russell Lee|John Vachon|Jack Delano|Marion Post Wolcott|Gordon Parks|Ben Shahn|John Collier|Esther Bubley|Carl Mydans|Theodor Jung|Edwin Rosskam|Arthur Siegel|Howard R\. Hollem|Alfred T\. Palmer', (1935, 1945)),
    ('Art of the American West', r'Frederic Remington|Charles M(arion|\.) Russell|George Catlin|Seth Eastman|Karl Bodmer|Alfred Jacob Miller|Charles Schreyvogel|Olaf Seltzer|Edward Borein|Frank Tenney Johnson|William Robinson Leigh|Joseph Henry Sharp|John Mix Stanley|Charles Bird King', (1820, 1931)),
    ('American Renaissance', r'Kenyon Cox|Mowbray|John La Farge|Elihu Vedder|Saint-Gaudens|Daniel Chester French|Edwin Blashfield|Edwin Howland Blashfield|Abbott Handerson Thayer|Abbott H\. Thayer|George de Forest Brush|Will Hicok Low|Frederick MacMonnies|Thomas Wilmer Dewing|Augustus Vincent Tack', (1876, 1917)),
    ('German Expressionist cinema', r'F\. W\. Murnau|Robert Wiene|Fritz Lang|Paul Wegener|Paul Leni|Arthur Robison|Henrik Galeen|Karl Heinz Martin', (1919, 1931)),
    ("Trompe-l'œil", r'William Michael Harnett|William M\. Harnett|John Frederick Peto|John F\. Peto|John Haberle|Victor Dubreuil|Jefferson David Chalfant|Cornelius Gijsbrechts|Cornelis Norbertus Gijsbrechts|Edward Collier|Evert Collier|De Scott Evans|Alexander Pope', None),
    ('Group f/64', r'Ansel Adams|Edward Weston|Imogen Cunningham|Willard Van Dyke|Sonya Noskowiak|Henry Swift|John Paul Edwards', (1932, 1950)),
    ('Harlem Renaissance', r'Aaron Douglas|Archibald Motley|Palmer Hayden|Laura Wheeler Waring|James Van Der Zee|Richmond Barth[eé]|Augusta Savage|Lois Mailou Jones|William H\. Johnson|Hale Woodruff|Beauford Delaney|Winold Reiss', (1918, 1937)),
    ('Group of Seven', r'Lawren Harris|A\. Y\. Jackson|J\. E\. H\. MacDonald|Arthur Lismer|Frederick Varley|Frank Johnston|Franklin Carmichael|Tom Thomson|A\. J\. Casson', (1913, 1931)),
    ('Heidelberg School', r'Tom Roberts|Arthur Streeton|Charles Conder|Frederick McCubbin|Jane Sutherland|Clara Southern|Walter Withers', (1885, 1905)),
]


def group_ok(win, w, y):
    """win is None, (first, last) active years, or a test on the work."""
    if win is None: return True
    if callable(win): return win(w, blob(w))
    return y is not None and win[0] <= y <= win[1]


NOT_OIL = lambda w: 'oil' not in (w.get('medium') or '').lower() and 'canvas' not in (w.get('medium') or '').lower()
SUB = {'Mewar school', 'Bundi school', 'Kota school', 'Kishangarh school', 'Bikaner school', 'Amber and Jaipur school', 'Marwar school',
       'Malwa school', 'Sirohi school', 'Deogarh school', 'Kangra school', 'Basohli school', 'Guler school', 'Chamba school', 'Mandi school',
       'Nurpur school', 'Garhwal school', 'Kulu school', 'Bilaspur school', 'Mankot school', 'Jammu school', 'Golconda school', 'Bijapur school'}
CITY = {'Tabriz school', 'Herat school', 'Shiraz school', 'Isfahan school', 'Qazvin school', 'Bukhara school'}
# made by the culture itself: read from maker line, region and culture line only, and never an outsider's oil, print or photograph
OBJ = {'Safavid art', 'Timurid art', 'Qajar art', 'Ilkhanid art', 'Ottoman art', 'Mamluk art', 'Nasrid art', 'Seljuk art', 'Abbasid art',
       'Umayyad art', 'Fatimid art', 'Sasanian art', 'Achaemenid art', 'Assyrian art', 'Luristan bronzes', 'Scythian art', 'Sumerian art',
       'Benin court art', 'Yoruba art', 'Akan art', 'Kongo art', 'Luba art', 'Kuba art', 'Chokwe art', 'Dogon art', 'Bamana art', 'Senufo art',
       'Fang art', 'Ife art', 'Ethiopian art', 'Coptic art', 'Nubian art', 'Māori art', 'Rapa Nui art', 'Hawaiian art', 'Sepik art', 'Malagan',
       'Marquesan art', 'Aboriginal Australian art', 'Tibetan Buddhist art', 'Newar art', 'Khmer art', 'Cham art', 'Classical Javanese art',
       'Byzantine art', 'Etruscan art', 'Hellenistic art', 'Roman wall painting', 'Amarna art'}
RC = CITY | OBJ | {'Cretan school', 'Novgorod school'}
PRINTISH = ('Print', 'Photograph', 'Poster & Graphic', 'Film still', 'Map & Chart')


def culture_tags(w):
    b, rc = blob(w), rcblob(w)
    out = []
    for tag, rx, test in CULTURE:
        if not rx.search(rc if tag in RC else b) or not test(w, b): continue
        if tag in SUB and re.search(r'Mughal|Deccan', rc) and tag not in ('Golconda school', 'Bijapur school'): continue
        if tag in OBJ and (mg(w) in PRINTISH or not NOT_OIL(w)): continue
        if tag in CITY and (pl(w) not in ('Middle East & North Africa', 'Central Asia') or 'Armenia' in b): continue
        if tag == 'American folk art' and not (re.match(r'(?i)maker unknown|unknown|anonymous|unidentified', w.get('artist') or '') or mg(w) in ('Textile', 'Craft & Object')): continue
        if tag == 'Persian painting' and (not NOT_OIL(w) or 'Armenia' in b): continue
        if tag == 'Spanish colonial art' and re.search(r'(?i)codex', w.get('title') or ''): continue
        out.append(tag)
    return out

# Pointillism (Paul, 7 Dec 2026: fill it, don't flood it): the dot technique, so only paintings by the painters who
# used it, inside the years they used it. movements.py drops the tag everywhere else (Wikidata gives it to Bernard,
# Klee, Segantini and others maker-wide) and adds it where these match.
POINT = [(r'Georges Seurat', 1885, 1891), (r'Paul Signac', 1886, 1935), (r'Henri[- ]Edmond Cross', 1891, 1910),
  (r'Maximilien Luce', 1887, 1905), (r'Georges Lemmen', 1888, 1895), (r'Charles Angrand', 1887, 1900),
  (r'Hippolyte Petitjean', 1890, 1929), (r'Th[ée]o van Rysselberghe', 1888, 1904), (r'Jan Toorop', 1889, 1905),
  (r'Camille Pissarro', 1886, 1890), (r'Lucien Pissarro', 1886, 1894), (r'Alfred W(illiam|\.)? Finch|Willy Finch', 1888, 1893),
  (r'Lucie Cousturier', 1890, 1925), (r'Jan Vijlbrief', 1890, 1910), (r'Achille Laug[ée]', 1888, 1910),
  (r'Dubois-Pillet', 1886, 1890), (r'Louis Hayet', 1886, 1891), (r'Henry van de Velde', 1888, 1893), (r'L[ée]o Gausson', 1886, 1900),
  (r'Henri Delavall[ée]e', 1886, 1888), (r'Jo Koster', 1890, 1925), (r'Ferdinand du Puigaudeau', 1890, 1900),
  (r'Henri Martin', 1890, 1930), (r'Henri Le Sidaner', 1890, 1930)]

def point_ok(w):
    import re as _re
    if w.get('medGroup') != 'Painting': return False
    try: y = float(w.get('yearNum'))
    except (TypeError, ValueError): return False
    a = w.get('artist') or ''
    if _re.match(r'(After|Copy after|Follower of|Imitator of|Manner of|Style of)\b', a): return False
    return any(_re.search(p, a) and lo <= y <= hi for p, lo, hi in POINT)
