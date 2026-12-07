#!/usr/bin/env python3
"""The movement line on the label (Paul, 7 Dec 2026: yes, show it; everything that could have one should, and a
work without one must not look as if something is missing).

`movements` (movements.py) is the wide, hidden list search reads: every movement Wikidata gives the maker, plus
periods worked out from place and date. That is too loose to print. This writes `movement`, the one line the
label shows: at most one style and one named group or school ("Expressionism · Die Brücke (The Bridge)").

Rules:
 - Only names on the lists below are ever shown; anything else stays search-only.
 - Periods and civilisations (Medieval, Gothic, Ancient Egyptian, Islamic, Pre-Columbian) are never shown:
   they are guessed from place and date, and the label's place and date already say it.
 - A broad style is shown only when the work's year falls inside that style's window (LWIN), so a maker's late
   work does not carry his early style (Goya after 1795 is Romanticism, not Rococo).
 - Indian court schools (Mughal, Rajput, Pahari, Deccan, Kalighat) are shown only when the word is in the maker
   line, the title or the region, and only when exactly one of them matches.
 - Where a maker has several styles, STYLE's order decides (the more specific first).
 - BYHAND overrides all of that for the makers whose Wikidata list misleads, and names a few Wikidata never matched.

Run from the repo root after movements.py: python3 tools/movements/label.py [--apply]
"""
import json, re, sys, collections
APPLY = '--apply' in sys.argv
P = 'data/works.js'; s = open(P, encoding='utf8').read(); a0, b0 = s.index('['), s.rindex(']') + 1; d = json.loads(s[a0:b0])

STYLE = ['Cubo-Futurism', 'Suprematism', 'Constructivism', 'Rayonism', 'Futurism', 'Dada', 'Surrealism', 'Orphism', 'Vorticism',
  'Precisionism', 'Cubism', 'Fauvism', 'Magic realism', 'Art Deco', 'Naïve art', 'Neo-Impressionism',
  'Expressionism', 'Art Nouveau', 'Catalan modernism', 'Post-Impressionism', 'Symbolism', 'Pointillism', 'Divisionism', 'Tonalism', 'Luminism',
  'American Impressionism', 'Amsterdam Impressionism', 'Impressionism', 'Pictorialism', 'Straight photography', 'Social realism',
  'American realism', 'Realism', 'Aestheticism', 'Academic art', 'Orientalism', 'German Romanticism', 'Romanticism', 'Neoclassicism',
  'Rococo', 'Flemish Baroque', 'Dutch Golden Age painting', 'Italian Baroque', 'Spanish Baroque', 'Baroque', 'Northern Mannerism',
  'Mannerism', 'High Renaissance', 'Early Renaissance', 'Proto-Renaissance', 'German Renaissance', 'Spanish Renaissance',
  'Florentine Renaissance', 'Italian Renaissance', 'Northern Renaissance', 'Dutch and Flemish Renaissance painting',
  'Early Netherlandish painting', 'Renaissance', 'International Gothic', 'Shin-hanga', 'Nihonga', 'Yōga', 'Ukiyo-e']
GROUP = ['Die Brücke (The Bridge)', 'Der Blaue Reiter (The Blue Rider)', 'Bauhaus', 'De Stijl', 'Vienna Secession', 'Wiener Werkstätte',
  'New Objectivity (Neue Sachlichkeit)', 'Cologne Progressives', 'Russian avant-garde', 'Photo-Secession', 'Bloomsbury Group',
  'Camden Town', 'Les XX', 'Harlem Renaissance', 'Pont-Aven School', 'Nabis', 'Pre-Raphaelites', 'Arts and Crafts movement',
  'Birmingham School', 'Golden Age of Illustration', 'Brandywine School', 'Ashcan School', 'Hoosier Group', 'Hudson River School',
  'Barbizon school', 'Hague School', 'Macchiaioli', 'Skagen Painters', 'Peredvizhniki (The Wanderers)', 'Young Poland',
  'Prague Secession', 'École de Nancy', 'Nazarenes', 'Danish Golden Age', 'Biedermeier', 'Düsseldorf school of painting',
  'Munich school', 'Norwich school of painters', 'Ancients', 'Utrecht Caravaggisti', 'Caravaggisti', 'Delft school',
  'School of Fontainebleau', 'Sienese school', 'Venetian school', 'Florentine School', 'Veronese school', 'School of Ferrara',
  'Umbrian school', 'Bolognese school', 'Ghent-Bruges school', 'Cretan school', 'Rinpa', 'Kyō-Kanō School', 'Kanō school',
  'Maruyama-Shijō school', 'Maruyama school', 'Shijō school', 'Tosa school', 'Utagawa school', 'Katsukawa school', 'Torii school',
  'Hishikawa school', 'Unkoku school', 'Hasegawa school', 'Nanpin school', 'Wu School', 'Zhe school']
CULTURE = {'Mughal painting': r'\bMughal\b', 'Rajput painting': r'\bRajput|\bRajasthan|\bMewar|\bUdaipur|\bBundi\b|\bKota\b|\bJaipur|\bKishangarh|\bBikaner|\bMarwar|\bJodhpur|\bMalwa\b',
  'Pahari painting': r'\bPahari|\bKangra|\bBasohli|\bGuler|\bChamba\b|\bNurpur|\bGarhwal|\bMankot', 'Deccan painting': r'\bDeccan|\bGolconda|\bBijapur',
  'Kalighat painting': r'\bKalighat'}
# groups that stand alone: the style Wikidata pairs them with reads wrong or adds nothing beside the group
ALONE = {'Bauhaus', 'Ashcan School', 'Pre-Raphaelites', 'Arts and Crafts movement', 'Golden Age of Illustration', 'Nabis',
  'New Objectivity (Neue Sachlichkeit)', 'Birmingham School', 'De Stijl', 'Wiener Werkstätte', 'Nazarenes', 'Danish Golden Age', 'Biedermeier'}
# By hand, for makers whose Wikidata list misleads or who are not matched to Wikidata at all. A string is the whole
# line ('' = show nothing); a list limits the maker's styles to those, each inside its years (groups still apply).
BYHAND = {'Édouard Manet': 'Realism', 'Henri Fantin-Latour': 'Realism', 'Frederic Remington': '', 'Gustave Doré': 'Romanticism',
  'Jean-Auguste-Dominique Ingres': 'Neoclassicism', 'J. M. W. Turner': 'Romanticism', 'Eugène Delacroix': 'Romanticism',
  'Jacques-Louis David': 'Neoclassicism', 'Albrecht Dürer': 'German Renaissance', 'Henry Fuseli (Johann Heinrich Füssli)': 'Romanticism',
  'Benjamin West': 'Neoclassicism', 'Anthony van Dyck': 'Flemish Baroque', 'George Stubbs': '', 'John Trumbull': '', 'George Catlin': '',
  'Maurice Prendergast': 'Post-Impressionism', 'Rembrandt van Rijn': 'Dutch Golden Age', 'Canaletto': 'Venetian school',
  'Hendrick Goltzius': 'Northern Mannerism', 'Gerrit van Honthorst': 'Utrecht Caravaggisti', 'Cornelis Cornelisz. van Haarlem': 'Northern Mannerism',
  'John Singer Sargent': '', 'Joaquín Sorolla y Bastida': 'Impressionism', 'Thomas Gainsborough': 'Rococo',
  'Wassily Kandinsky': [('Expressionism', 1905, 1914)], 'Paul Klee': [('Expressionism', 1905, 1920)],
  'Marsden Hartley': [('Expressionism', 1913, 1916)], 'Ferdinand Hodler': 'Symbolism', 'Walker Evans': '', 'Dorothea Lange': '',
  'George Henry Hall': '', 'Richard Parkes Bonington': 'Romanticism', 'Paulus Potter': 'Dutch Golden Age', 'Arthur Wesley Dow': 'Arts and Crafts movement',
  'Henri Rivière': '', 'John Constable': 'Romanticism', 'Giovanni Bellini': 'Venetian school', 'George Romney': '', 'Gilbert Stuart': '',
  'Thomas Sully': '', 'Carl Rottmann': '', 'Sir Henry Raeburn': '', 'Jan van Eyck': 'Early Netherlandish',
  'Henri Matisse': [('Fauvism', 1904, 1909)], 'Pablo Picasso': [('Cubism', 1907, 1921)]}
SHOW = {'Italian Baroque': 'Baroque', 'Spanish Baroque': 'Baroque', 'Dutch Golden Age painting': 'Dutch Golden Age', 'Dutch and Flemish Renaissance painting': 'Dutch and Flemish Renaissance',
  'Early Netherlandish painting': 'Early Netherlandish', 'Düsseldorf school of painting': 'Düsseldorf school',
  'Norwich school of painters': 'Norwich school', 'Ancients': 'The Ancients', 'Camden Town': 'Camden Town Group'}
# label-only windows for broad styles (the named groups are already windowed in movements.py)
LWIN = {'Rococo': (1700, 1795), 'Neoclassicism': (1750, 1860), 'Romanticism': (1770, 1880), 'German Romanticism': (1790, 1860),
  'Realism': (1830, 1915), 'Symbolism': (1860, 1930), 'Academic art': (1780, 1930), 'Baroque': (1580, 1770), 'Flemish Baroque': (1580, 1770),
  'Italian Baroque': (1580, 1770), 'Spanish Baroque': (1580, 1770), 'Dutch Golden Age painting': (1580, 1720), 'Mannerism': (1515, 1620),
  'Northern Mannerism': (1515, 1620), 'High Renaissance': (1480, 1535), 'Early Renaissance': (1400, 1500), 'Nihonga': (1870, 1960),
  'Art Deco': (1910, 1940), 'Orientalism': (1790, 1930), 'Aestheticism': (1860, 1900)}

def year(w):
    y = w.get('yearNum')
    try: return float(y)
    except (TypeError, ValueError): return None

out = {}; c = collections.Counter()
for w in d:
    if w.get('itemType') != 'art': continue
    hand = BYHAND.get(w.get('artist'))
    if isinstance(hand, str):
        if hand: out[w['id']] = hand; c[hand] += 1
        continue
    if not w.get('movements'): continue
    tags = w['movements'].split(', '); y = year(w)
    ok = [t for t in tags if t not in LWIN or y is None or LWIN[t][0] <= y <= LWIN[t][1]]
    if hand is not None:
        ok = [t for t in ok if t not in STYLE or any(t == st and y is not None and a <= y <= b for st, a, b in hand)]
    st = next((t for t in STYLE if t in ok), None)
    gr = next((t for t in GROUP if t in ok), None)
    if not gr:
        near = ' '.join(str(w.get(k) or '') for k in ('artist', 'title', 'region'))
        cu = [t for t, pat in CULTURE.items() if t in tags and re.search(pat, near)]
        if len(cu) == 1: gr = cu[0]
    if gr in ALONE: st = None
    bits = [SHOW.get(x, x) for x in (st, gr) if x]
    if bits: out[w['id']] = ' · '.join(bits); c[out[w['id']]] += 1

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
