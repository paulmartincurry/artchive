#!/usr/bin/env python3
"""Art movements and schools for search (Paul, 6 Dec 2026: someone could come searching for a movement or a school).

Writes `movements` (a comma-separated string, hidden) on artworks. Search reads it as strongly as the title and
maker, and vectors.mjs puts it in the meaning text, so "Die Brücke" or "Hudson River School" finds the members.

Three sources, in order:
 1. Wikidata P135 (movement) on the maker and on the work, for works matched in tools/taste/match.json.
    p135.json caches the answers (fetch_p135.py). Labels are tidied in RENAME; vague ones are dropped (DROP).
    A maker-level tag that belongs to a named group with dates is kept only when the work falls in WINDOW.
 2. The same maker string elsewhere on the site gets the same maker-level tags (qualified makers, "After",
    "Follower of", "Manner of", "Style of" and the like, get none).
 3. HAND: groups and schools Wikidata leaves out or gets thin, by maker name, with date windows; and
    culture-labelled work (Rajput, Pahari, Mughal, Deccan, Kalighat) read from the maker line, title, medium,
    region and auditNote.

Run from the repo root: python3 tools/movements/movements.py [--apply]. Rebuild vectors afterwards.
"""
import json, re, sys, collections
APPLY = '--apply' in sys.argv
P = 'data/works.js'; s = open(P, encoding='utf8').read(); a0, b0 = s.index('['), s.rindex(']') + 1; d = json.loads(s[a0:b0])
M = json.load(open('tools/taste/match.json')); W = json.load(open('tools/movements/p135.json'))
# makers taste.py left unmatched, found by tools/movements/match_makers.py (7 Dec 2026), keyed by maker string
try: EXTRA = json.load(open('tools/movements/mq_extra.json'))
except (OSError, ValueError): EXTRA = {}
sys.path.insert(0, 'tools/movements'); import world

RENAME = {'Pre-Raphaelite Brotherhood': 'Pre-Raphaelites', 'French Realism': 'Realism', 'realism': 'Realism', 'Baroque painting': 'Baroque',
  'Italian Baroque painting': 'Italian Baroque', 'Flemish Baroque painting': 'Flemish Baroque', 'Spanish Baroque painting': 'Spanish Baroque',
  'luminism': 'Luminism', 'Rimpa school': 'Rinpa', 'Nazarene movement': 'Nazarenes', 'Hudson River school': 'Hudson River School',
  'Les Nabis': 'Nabis', 'pointillism': 'Pointillism', 'cubism': 'Cubism', 'surrealism': 'Surrealism', 'naïve art': 'Naïve art',
  'ukiyo-e': 'Ukiyo-e', 'academic art': 'Academic art', 'modernism': 'Modernism', 'primitivism': 'Primitivism', 'synthetism': 'Synthetism',
  'cloisonnism': 'Cloisonnism', 'pictorialism': 'Pictorialism', 'social realism': 'Social realism', 'neoplasticism': 'Neoplasticism',
  'tenebrism': 'Tenebrism', 'vorticism': 'Vorticism', 'abstract art': 'Abstract art', 'neo-Pompeian': 'Neo-Pompeian', 'fairy painting': 'Fairy painting',
  'shin-hanga': 'Shin-hanga', 'straight photography': 'Straight photography', 'Neo-impressionism': 'Neo-Impressionism', 'Post-impressionism': 'Post-Impressionism',
  'Romantic painting': 'Romanticism', 'Neoclassical painting': 'Neoclassicism', 'Renaissance painting': 'Renaissance', 'Italian Renaissance painting': 'Italian Renaissance',
  'Florentine Renaissance art': 'Florentine Renaissance', 'Utrecht Caravaggism': 'Utrecht Caravaggisti', 'Caravaggisti': 'Caravaggisti', 'neorealism': 'Neorealism',
  'Kanō school': 'Kanō school', 'Romanticism in France': 'Romanticism', 'Pleinairisme': 'Plein air painting', 'divisionism': 'Divisionism', 'expressionism': 'Expressionism', 'Golden Age of Illustration': 'Golden Age of Illustration', 'New Objectivity': 'New Objectivity (Neue Sachlichkeit)'}
DROP = {'modern art', 'contemporary art', 'genre painting', 'English painting', 'freethought', 'anti-clerical art', 'Official Salon of Painting and Sculpture',
  'naturalism', 'Naturalism', 'Kasei culture', 'conceptual art', 'Victorian painting', 'Classicism', 'romantic nationalism', 'Isabelline', 'Etruscan school',
  'Tinerimea artistică', 'Incoherents', 'Kapists', 'ancient Greek art', 'Etruscan art', 'Rococo Revival', 'Northern Landscape style', 'Troubadour style', 'woodblock printing in Japan', 'nishiki-e', 'Western painting', 'Color Field', 'Counter-Reformation', 'Neorealism', 'neorealism'}
DROP |= {'Potato', 'Ligne claire', 'Marcinelle school', 'Hashira-e', 'Uki-e', 'Scientific realism', 'Artistic indianism', 'Brazilian nationalism', 'Jiangxi Poetry School', 'Fijnschilder', "L'art pompier"}
DROPL = {x.lower() for x in DROP}
# named groups with dates: a maker-level tag counts only for work made inside the window (slack of a year or two)
WINDOW = {'Fauvism': (1903, 1910), 'Cubism': (1907, 1927), 'Futurism': (1909, 1921), 'Dada': (1915, 1925), 'De Stijl': (1917, 1932),
  'Suprematism': (1913, 1927), 'Constructivism': (1913, 1935), 'Cubo-Futurism': (1912, 1918), 'Pre-Raphaelites': (1848, 1900),
  'Pont-Aven School': (1886, 1900), 'Nabis': (1888, 1902), 'Neo-Impressionism': (1884, 1914), 'Pointillism': (1884, 1914),
  'Hudson River School': (1825, 1890), 'Barbizon school': (1830, 1880), 'New Objectivity (Neue Sachlichkeit)': (1919, 1933),
  'Vienna Secession': (1897, 1918), 'Art Nouveau': (1890, 1915), 'Expressionism': (1905, 1931), 'Surrealism': (1924, 1960),
  'Bauhaus': (1919, 1933), 'Impressionism': (1860, 1926), 'Post-Impressionism': (1884, 1910), 'Synthetism': (1886, 1900),
  'Cloisonnism': (1886, 1900), 'Ashcan School': (1898, 1920), 'Vorticism': (1913, 1920), 'Photo-Secession': (1902, 1917),
  'Pictorialism': (1885, 1920), 'Russian avant-garde': (1890, 1932), 'Precisionism': (1915, 1940), 'Hague School': (1860, 1900),
  'Nazarenes': (1809, 1860), 'Arts and Crafts movement': (1860, 1920), 'Aestheticism': (1860, 1900), 'Tonalism': (1880, 1915),
  'Luminism': (1850, 1875), 'Regionalism': (1928, 1945), 'Neoplasticism': (1917, 1944), 'Orphism': (1912, 1914), 'Japonisme': (1860, 1910)}
NOQ = re.compile(r'^(After|Copy after|Follower of|Imitator of|Manner of|Style of|Signature of|Formerly attributed)\b|, after |\bafter\b', re.I)

def mtags(q):
    out = []
    for _, l in W.get(q, []):
        l = RENAME.get(l, l); l = l[:1].upper() + l[1:]
        if l and l.lower() not in DROPL and l not in out: out.append(l)
    return out

# HAND groups: (tag, maker regex, window or None)
HAND = [
 ('Die Brücke (The Bridge)', r'Ernst Ludwig Kirchner|Erich Heckel|Karl Schmidt-Rottluff|Max Pechstein|Otto Mueller|Fritz Bleyl|Cuno Amiet', (1905, 1914)),
 ('Die Brücke (The Bridge)', r'Emil Nolde', (1906, 1907)), ('Expressionism', r'Emil Nolde', None),   # Class of 2027 (1 Jan 2027): Nolde was a member 1906-07
 ('Der Blaue Reiter (The Blue Rider)', r'Wassily Kandinsky|Franz Marc|August Macke|Gabriele Münter|Alexej von Jawlensky|Marianne von Werefkin|Heinrich Campendonk|Paul Klee|Albert Bloch', (1911, 1914)),
 ('Bauhaus', r'Paul Klee', (1921, 1931)), ('Bauhaus', r'Wassily Kandinsky', (1922, 1933)), ('Bauhaus', r'Lyonel Feininger', (1919, 1933)),
 ('Bauhaus', r'Oskar Schlemmer', (1920, 1929)), ('Bauhaus', r'Johannes Itten|Gerhard Marcks', (1919, 1925)), ('Bauhaus', r'Moholy-Nagy', (1923, 1928)),
 ('Vienna Secession', r'Gustav Klimt|Koloman Moser|Carl Moll|Max Kurzweil|Alfred Roller|Josef Engelhart|Ernst Stöhr|Josef Hoffmann|Joseph Maria Olbrich|Rudolf Jettmar|Ferdinand Andri|Wilhelm List|Leopold Stolba|Friedrich König|Adolf Böhm|Maximilian Lenz', (1897, 1918)),
 ('Wiener Werkstätte', r'Koloman Moser|Josef Hoffmann|Dagobert Peche|Carl Otto Czeschka|Mela Koehler|Moriz Jung', (1903, 1932)),
 ('New Objectivity (Neue Sachlichkeit)', r'Georg Scholz|Alexander Kanoldt|Georg Schrimpf|Christian Schad|Otto Dix|Rudolf Schlichter|Carl Grossberg|Anton Räderscheidt', (1919, 1933)),
 ('Cologne Progressives', r'Heinrich Hoerle|Franz Wilhelm Seiwert|Gerd Arntz', (1919, 1933)),
 ('Nazarenes', r'Friedrich Overbeck|Franz Pforr|Philipp Veit|Johannes Veit|Peter von Cornelius|Julius Schnorr von Carolsfeld|Edward von Steinle|Joseph von Führich|Johann David Passavant|Wilhelm von Schadow|Friedrich Wilhelm von Schadow|Johann Anton Ramboux', (1809, 1870)),
 ('Peredvizhniki (The Wanderers)', r'Ilya Repin|Ivan Kramskoi|Ivan Shishkin|Vasily Perov|Vasily Surikov|Isaac Levitan|Arkhip Kuindzhi|Viktor Vasnetsov|Vasily Polenov|Alexei Savrasov|Nikolai Ge|Vasily Vereshchagin|Nikolai Yaroshenko', (1870, 1923)),
 ('Skagen Painters', r'P\. S\. Krøyer|Anna Ancher|Michael Ancher|Laurits Tuxen|Viggo Johansen|Holger Drachmann|Oscar Björck', (1874, 1910)),
 ('Shin-hanga', r'Kawase Hasui|Yoshida Hiroshi|Ohara Koson|Itō Shinsui|Hashiguchi Goyō|Takahashi Hiroaki|Natori Shunsen|Torii Kotondo|Yamamura Kōka|Ishikawa Toraji', (1910, 1960)),
 ('Rinpa', r'Tawaraya Sōtatsu|Ogata Kōrin|Ogata Kenzan|Sakai Hōitsu|Suzuki Kiitsu|Hon.ami Kōetsu|Kamisaka Sekka|Nakamura Hōchū|Watanabe Shikō|Tsutsumi Tōrin|Ikeda Koson', None),
 ('Kanō school', r'\bKan[ōo] (?!School)|\bKano School', None),
 ('Maruyama-Shijō school', r'Maruyama Ōkyo|Nagasawa Rosetsu|Matsumura Goshun|Mori Sosen|Mori Tetsuzan|Matsumura Keibun|Yamaguchi Soken|Okamoto Toyohiko|Shibata Zeshin|Kishi Ganku', None),
 ('Tosa school', r'\bTosa ', None),
 ('Utagawa school', r'\bUtagawa |Hiroshige|Kuniyoshi|Kunisada|Toyokuni|Kuniyasu|Kunichika|Yoshitoshi|Yoshiiku|Sadahide', None),
 ('Wu School', r'Shen Zhou|Wen Zhengming|Tang Yin|Qiu Ying|Lu Zhi|Chen Chun|Wen Jia|Wen Boren|Qian Gu', None),
 ('Pictorialism', r'Gertrude Käsebier|Edward Steichen|Alvin Langdon Coburn|Clarence H\. White|F\. Holland Day|Robert Demachy|Heinrich Kühn|Frank Eugene', (1885, 1920)),
 ('Arts and Crafts movement', r'William Morris(?! Hunt)|Walter Crane|C\. F\. A\. Voysey|Arthur Gaskin|Joseph Southall|Charles Robert Ashbee|Archibald Knox|Elbert Hubbard|Gustav Stickley|Ernest Gimson', (1860, 1920)),
 ('Birmingham School', r'Joseph Southall|Arthur Gaskin|Kate Bunce|Henry Payne|Sidney Meteyard|Charles March Gere|Maxwell Armfield', (1890, 1935)),
 ('Hudson River School', r'Thomas Cole|Frederic Edwin Church|Albert Bierstadt|Asher Brown Durand|Thomas Moran|Jasper Francis Cropsey|Sanford Robinson Gifford|John Frederick Kensett|Worthington Whittredge|Thomas Doughty|Jervis McEntee|David Johnson|William Hart|James McDougal Hart|Robert S\. Duncanson|Robert Seldon Duncanson|Alvan Fisher|Martin Johnson Heade|Fitz Henry Lane', (1825, 1890)),
 ('Ashcan School', r'Robert Henri|John Sloan|George Luks|George Bellows|Everett Shinn|William Glackens', (1898, 1920)),
 ('Barbizon school', r'Théodore Rousseau|Jean-François Millet|Charles-François Daubigny|Narcisse Diaz|Constant Troyon|Jules Dupré|Charles Jacque|Jean-Baptiste-Camille Corot', (1830, 1880)),
 ('Hague School', r'Jozef Israëls|Anton Mauve|Hendrik Willem Mesdag|Jacob Maris|Matthijs Maris|Willem Maris|Johannes Bosboom|Jan Hendrik Weissenbruch|Bernard Blommers|Willem Roelofs', (1860, 1905)),
 ('Pont-Aven School', r'Paul Gauguin|Émile Bernard|Émile H\. Bernard|Paul Sérusier|Charles Laval|Charles Filiger|Meijer de Haan|Armand Seguin|Henry Moret|Maxime Maufra|Charles Filiger|Roderic O.Conor', (1886, 1900)),
 ('Nabis', r'Pierre Bonnard|Édouard Vuillard|Maurice Denis|Paul Sérusier|Paul Ranson|Ker-Xavier Roussel|Félix Vallotton|Georges Lacombe|József Rippl-Rónai|Jan Verkade|Henri-Gabriel Ibels', (1888, 1902)),
 ('Neo-Impressionism', r'Georges Seurat|Paul Signac|Henri-Edmond Cross|Maximilien Luce|Théo van Rysselberghe|Charles Angrand|Albert Dubois-Pillet|Hippolyte Petitjean|Georges Lemmen|Henry van de Velde|Georges Morren|Lucie Cousturier|Achille Laugé|Léo Gausson|Camille Pissarro|Lucien Pissarro', (1884, 1914)),
 ('Fauvism', r'Henri Matisse|André Derain|Maurice de Vlaminck|Raoul Dufy|Albert Marquet|Kees van Dongen|Georges Braque|Henri Manguin|Charles Camoin|Othon Friesz|Jean Puy|Louis Valtat', (1904, 1909)),
 ('Golden Age of Illustration', r'Arthur Rackham|Edmund Dulac|Kay Nielsen|Howard Pyle|N\. C\. Wyeth|Jessie Willcox Smith|Maxfield Parrish|Virginia Frances Sterrett|Harry Clarke|Warwick Goble|Ivan Bilibin|Elenore Abbott', (1880, 1930)),
 ('Danish Golden Age', r'Christen Købke|Christoffer Wilhelm Eckersberg|C\. W\. Eckersberg|Wilhelm Bendz|Constantin Hansen|Martinus Rørbye|Jørgen Roed|Johan Thomas Lundbye|P\. C\. Skovgaard|Wilhelm Marstrand|Dankvart Dreyer|Johan Christian Dahl', (1800, 1860)),
 ('Harlem Renaissance', r'Aaron Douglas|Augusta Savage', (1918, 1940)),
 ('Naïve art', r'Séraphine Louis|Horace Pippin', None),
 ('Outsider art (Art Brut)', r'Adolf Wölfli', None),
 ('Biedermeier', r'Ferdinand Georg Waldmüller|Peter Krafft|Friedrich von Amerling|Carl Spitzweg|Peter Fendi|Johann Peter Krafft|Rudolf von Alt|Josef Danhauser|Friedrich Gauermann|Jakob Alt', (1815, 1860)),
]
CULT = [
 ('Mughal painting', r'\bMughal\b'),
 ('Rajput painting', r'\bRajput|\bRajasthan|\bMewar|\bUdaipur|\bBundi\b|\bKota\b|\bJaipur|\bAmber\b|\bKishangarh|\bBikaner|\bMarwar|\bJodhpur|\bMalwa\b|\bSirohi|\bDeogarh|\bNathdwara|\bShekhawati'),
 ('Pahari painting', r'\bPahari|\bKangra|\bBasohli|\bGuler|\bChamba\b|\bNurpur|\bMandi\b|\bBilaspur|\bKulu\b|\bJammu\b|\bGarhwal|\bMankot|\bJasrota|\bSirmur'),
 ('Deccan painting', r'\bDeccan|\bGolconda|\bBijapur|\bAhmadnagar|\bHyderabad'),
 ('Kalighat painting', r'\bKalighat'),
 ('Ukiyo-e', None),
]
UKIYO = r'Hokusai|Hiroshige|Utamaro|Kuniyoshi|Kunisada|Harunobu|Kiyonaga|Sharaku|Toyokuni|Eisen|Yoshitoshi|Shunshō|Shunsho|Koryūsai|Kiyonobu|Kiyomasu|Okumura Masanobu|Toyonobu|Moronobu|Kaigetsudō|Eishi\b|Chōki|Shigenaga|Kiyomitsu|Shunchō|Toyoharu|Hokkei|Gakutei|Kuniyasu|Kunichika|Shunei|Shunkō|Eizan|Sukenobu|Toyohiro|Hokuba|Shigemasa|Kiyohiro|(?<!Kanō )(?<!Kano )Masunobu|Kiyotada|Kiyoshige|Kunimasa|Toshinobu|Hokuju|Hokumei|Shuntei|Gekkō|Chikanobu|Kiyochika|Toshikata|Yoshikazu|Yoshitora|Sadahide|Yoshiiku|Kuniteru|Kunimaro'

def year(w):
    y = w.get('yearNum')
    return y if isinstance(y, (int, float)) else None

def inwin(tag, y, win=None):
    win = win or WINDOW.get(tag)
    if not win or y is None: return True if not win else False
    return win[0] <= y <= win[1]


# Periods and civilisations people search by (Paul, 6 Dec 2026: "medieval", "gothic", "roman"), from region, place, date and the record
def period(w, y):
    reg = (w.get('region') or ''); pl = w.get('place') or ''; blob = reg + ' ' + (w.get('title') or '') + ' ' + (w.get('auditNote') or '')[:600]
    out = []
    if y is None: return out
    if re.search(r'Roman|Pompeii|Herculaneum', reg) and -800 < y < 500: out.append('Ancient Roman art')
    if re.search(r'Greece|Greek|Attic|Attica|Corinth|Boeotia|Cyclad', reg) and y < 100: out.append('Ancient Greek art')
    if re.search(r'Etruria|Etruscan', reg) and y < 100: out.append('Etruscan art')
    if re.match(r'Egypt', reg) and y < 395 and 'Coptic' not in reg: out.append('Ancient Egyptian art')
    if re.search(r'Coptic', reg): out.append('Coptic art')
    if re.search(r'Byzant', blob) and 300 < y < 1500: out.append('Byzantine art')
    if pl == 'Europe' and 500 <= y < 1450 and not ('Italy' in reg and y >= 1400): out.append('Medieval art')
    if pl == 'Europe' and 1000 <= y < 1160 and 'Byzant' not in blob: out.append('Romanesque art')
    if pl == 'Europe' and 1160 <= y < 1450 and not ('Italy' in reg and y >= 1400) and 'Byzant' not in blob: out.append('Gothic art')
    if re.search(r'Islamic|Persia|Iran\b|Ottoman|Safavid|Timurid|Mamluk|Seljuk|Abbasid|Fatimid|Nasrid|Qajar|Iznik|Qur.an|Ilkhanid|Mughal', blob) and pl in ('Middle East & North Africa', 'Central Asia', 'South Asia', 'Europe', 'Africa') and 650 < y < 1931 and not re.search(r'Sasanian|Achaemenid|Parthian', blob): out.append('Islamic art')
    if pl == 'Latin America & Caribbean' and y < 1530: out.append('Pre-Columbian art')
    return out

# 1. maker-level tags from Wikidata, by maker string; plus work-level
bymaker = {}
for w in d:
    if w['itemType'] != 'art': continue
    m = M.get(w['id']) or {}
    mq = m.get('mq') or EXTRA.get(w['artist'])
    if mq and not NOQ.search(w['artist']):
        bymaker.setdefault(w['artist'], set()).update(mtags(mq))
tags = {}; why = collections.Counter()
for w in d:
    if w['itemType'] != 'art': continue
    t = []; y = year(w); m = M.get(w['id']) or {}; art = w['artist']
    if m.get('wq'):
        for x in mtags(m['wq']):
            if x not in t: t.append(x); why['work'] += 1
    if not NOQ.search(art):
        base = re.sub(r'^(Attributed to|Workshop of|Studio of|Circle of|School of|Possibly by|Probably by) ', '', art)
        for x in sorted(bymaker.get(art, set()) | bymaker.get(base, set())):
            if x not in t and inwin(x, y): t.append(x); why['maker'] += 1
        for tag, pat, win in HAND:
            if re.search(pat, art) and tag not in t and (win is None or (y is not None and win[0] <= y <= win[1])):
                t.append(tag); why['hand'] += 1
        if re.search(UKIYO, art) and (y is None or y < 1915) and re.search(r'Japan', (w.get('region') or '') + ' ' + (w.get('macroRegion') or '') + ' ' + (w.get('place') or '')) and 'Ukiyo-e' not in t:
            t.append('Ukiyo-e'); why['hand'] += 1
    blob = ' '.join(str(w.get(k) or '') for k in ('artist', 'title', 'medium', 'region', 'auditNote'))
    for tag, pat in CULT:
        if pat and re.search(pat, blob) and re.search(r'India|South Asia|Pakistan', (w.get('region') or '') + ' ' + (w.get('macroRegion') or '') + ' ' + (w.get('place') or '')) and tag not in t:
            if tag == 'Deccan painting' and re.search(r'\bHyderabad', blob) and not re.search(r'Deccan|Golconda', blob): continue
            t.append(tag); why['culture'] += 1
    # world schools, cultures, wares and named groups (world.py, 7 Dec 2026)
    if not NOQ.search(art):
        for tag, pat, win in world.GROUPS_BY_MAKER:
            if re.search(pat, art) and tag not in t and world.group_ok(win, w, y):
                t.append(tag); why['group'] += 1
    # work made or shown under a group's own name, whoever drew it (Vienna round, 23 Dec 2026: Wiener Werkstätte cards, Secession and Hagenbund posters)
    if w.get('grow') == 'vienna1':
        for tag, pat in (('Wiener Werkstätte', r'Wiener Werkstätte'), ('Vienna Secession', r'(?:of|at) the Vienna Secession|^Vienna Secession'), ('Hagenbund', r'\bHagenbund\b')):
            if tag not in t and re.search(pat, w['title'] + ' | ' + w['medium']) and (y is None or y <= 1932): t.append(tag); why['work'] += 1
    for tag in world.culture_tags(w):
        if tag not in t: t.append(tag); why['world'] += 1
    if 'Etching revival' in t and w.get('medGroup') != 'Print': t.remove('Etching revival')
    if world.point_ok(w):
        if 'Pointillism' not in t: t.append('Pointillism')
    elif 'Pointillism' in t: t.remove('Pointillism')
    for x in period(w, y):
        if x == 'Islamic art' and any(z in t for z in ('Rajput painting', 'Pahari painting')): continue
        if x not in t: t.append(x); why['period'] += 1
    if t: tags[w['id']] = t
# Writing gets movement tags too, by writer (persona test, 11 Dec 2026: a teacher's "harlem renaissance" search found
# the paintings and none of the poems). Hidden, for search only; only writers firmly placed in the group.
WRITERS = {
    'Harlem Renaissance': ['Langston Hughes', 'Claude McKay', 'Countee Cullen', 'Zora Neale Hurston', 'Jean Toomer', 'James Weldon Johnson',
        'Gwendolyn Bennett', 'Georgia Douglas Johnson', 'Anne Spencer', 'Arna Bontemps', 'Helene Johnson', 'Jessie Redmon Fauset',
        'Waring Cuney', 'Alain Locke', 'Nella Larsen', 'Wallace Thurman', 'Rudolph Fisher', 'Alice Dunbar-Nelson'],
    'Romanticism': ['William Wordsworth', 'John Keats', 'Percy Bysshe Shelley', 'Lord Byron', 'Samuel Taylor Coleridge', 'William Blake',
        'John Clare', 'Mary Shelley', 'Friedrich Hölderlin', 'Novalis', 'Heinrich Heine', 'Giacomo Leopardi', 'Alexander Pushkin',
        'Mikhail Lermontov', 'Victor Hugo', 'Alfred de Musset', 'Robert Burns', 'Thomas De Quincey', 'Charles Lamb', 'William Hazlitt', 'Walter Scott',
        'Dorothy Wordsworth', 'Thomas Lovell Beddoes', 'Leigh Hunt', 'Felicia Hemans'],
    'Transcendentalism': ['Ralph Waldo Emerson', 'Henry David Thoreau', 'Margaret Fuller'],
    'Imagism': ['Ezra Pound', 'H.D.', 'Amy Lowell', 'Richard Aldington', 'F. S. Flint', 'John Gould Fletcher'],
    'Modernism': ['T. S. Eliot', 'Ezra Pound', 'Virginia Woolf', 'James Joyce', 'William Carlos Williams', 'Marianne Moore', 'Wallace Stevens',
        'Gertrude Stein', 'E. E. Cummings', 'Hart Crane', 'Mina Loy', 'D. H. Lawrence', 'Katherine Mansfield', 'H.D.', 'Ford Madox Ford'],
    'War poets': ['Wilfred Owen', 'Siegfried Sassoon', 'Isaac Rosenberg', 'Edward Thomas', 'Ivor Gurney', 'Charles Sorley', 'Rupert Brooke',
        'John McCrae', 'Alan Seeger', 'Robert Graves'],
    'Pre-Raphaelites': ['Dante Gabriel Rossetti', 'Christina Rossetti', 'William Morris', 'Algernon Charles Swinburne'],
    'Symbolism': ['Charles Baudelaire', 'Arthur Rimbaud', 'Paul Verlaine', 'Stéphane Mallarmé', 'Maurice Maeterlinck'],
    'Lost Generation': ['Ernest Hemingway', 'F. Scott Fitzgerald', 'John Dos Passos', 'Gertrude Stein'],
    'Beat Generation': ['Allen Ginsberg', 'Jack Kerouac', 'William S. Burroughs', 'Gregory Corso', 'Lawrence Ferlinghetti'],
    'Metaphysical poets': ['John Donne', 'George Herbert', 'Andrew Marvell', 'Henry Vaughan', 'Richard Crashaw', 'Thomas Traherne'],
}
_wt = collections.defaultdict(list)
for tag, names in WRITERS.items():
    for nm in names: _wt[nm].append(tag)
for w in d:
    if w.get('itemType') == 'literature' and w.get('artist') in _wt: tags[w['id']] = list(_wt[w['artist']])
c = collections.Counter(x for v in tags.values() for x in v)
print('artworks tagged', len(tags), 'of', sum(1 for w in d if w['itemType'] == 'art'), dict(why))
for k, v in c.most_common(): print(f'{v:5d} {k}')
if APPLY:
    n = 0
    for w in d:
        new = ', '.join(tags.get(w['id'], []))
        if new: w['movements'] = new; n += 1
        else: w.pop('movements', None)
    open(P, 'w', encoding='utf8').write(s[:a0] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b0:]); print('applied', n)
