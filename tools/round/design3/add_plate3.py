"""Add plate III of The Grammar of Ornament, left out of round three for its period title (22 Dec 2026).

Paul's pick: a plain descriptive title, with the book's own title ("Savage Tribes No. 3") kept in titleOriginal.
The record copies the shape of a sibling plate. Every fact in the note after the first sentence is checked against
plate3/book.txt (Jones's key and chapter text) and raw/plate3.txt (the Commons file page).
Run: python3 tools/round/design3/add_plate3.py [--apply]
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
P = ROOT + '/data/works.js'; s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
sq = lambda t: re.sub(r'\s+', ' ', t)
SRC = 'https://commons.wikimedia.org/wiki/File:The_grammar_of_ornament_(1868)_(14773688272).jpg'
F = 'The_grammar_of_ornament_%281868%29_%2814773688272%29.jpg'
TITLE = 'Clubs, an Adze and a Paddle from the Pacific, Plate III (The Grammar of Ornament)'
NOTE = ('Carved clubs, an adze and a long paddle from Hawaii, Tahiti, Fiji and New Zealand are drawn on a cream sheet. '
        "Jones's key places all of them in the United Service Museum. In the chapter he singles out the paddle in "
        'the middle, which he lists as New Zealand work. He thought not one line on it was out of place.')
EVID = ['1. Owhyhee. Club. — United Service Museum.', '4. Tahiti. Adze. U. S. M.', '5. New Zealand. Paddle. U. S. M.', '9. Feejee Islands. Club. U. S. M.',
        'The beautiful New Zealand paddle, No. 5-8, on Plate III.', 'there is not a line upon its surface misapplied']
book = sq(open(HERE + '/plate3/book.txt', encoding='utf8').read())
raw = open(HERE + '/raw/plate3.txt', encoding='utf8').read()
for e in EVID: assert e in book, e
assert 'Flickr-no known copyright restrictions' in raw and 'bookyear:1868' in raw
if any(w.get('sourceUrl') == SRC for w in d): sys.exit('already on the site')
sib = next(w for w in d if w['id'] == 'VAULT-23423')
KEEP = ['itemType', 'artist', 'dateLabel', 'yearNum', 'eraBucket', 'graphicForm', 'craftSpec', 'region', 'medium', 'subjectShort', 'emotionShort',
        'macroRegion', 'macroMedium', 'museum', 'iconicScore', 'isSeed', 'audit', 'grow', 'mgHint', 'rights', 'rightsTier', 'noteRev', 'designShelf']
w = {'id': 'VAULT-%d' % (max(int(x['id'].split('-')[1]) for x in d if x['id'].startswith('VAULT')) + 1), 'title': TITLE}
w.update({k: sib[k] for k in KEEP})
w.update(titleOriginal='Savage Tribes No. 3', sourceUrl=SRC, noteSource='https://archive.org/details/grammarornament00Jone', note=NOTE, ar=round(2628 / 4270, 3),
         imageUrl=f'https://thumb.wikimedia.org/wikipedia/commons/thumb/8/83/{F}/960px-{F}', highResUrl=f'https://upload.wikimedia.org/wikipedia/commons/8/83/{F}',
         searchTags='owen jones, grammar of ornament, pacific islands, oceania, polynesia, hawaii, tahiti, fiji, new zealand, maori, club, patu, adze, paddle, wood carving, spiral, ornament, pattern, design plate, pattern book, chromolithograph, decorative art, plate iii (the grammar of ornament)',
         seeText=NOTE.split('. ')[0] + '.', seeObjs=['club', 'paddle', 'adze', 'handle', 'carving', 'spiral', 'eye', 'weapon'],
         auditNote='Design collection, round three (pattern books), added 22 Dec 2026: left out of the round on 19 Dec for its period title, added on Paul\'s word under a plain one. '
                   "The title printed on the plate is Savage Tribes No. 3; the title here is Claude's, from Jones's own key to the plate (archive.org, grammarornament00Jone). "
                   'Label details from its Commons file (The grammar of ornament (1868) (14773688272).jpg; 2,628 × 4,270 px), whose page and license tag were read. '
                   "The picture is Commons' 960 px rendering and the full-size link is the original file. The note's first sentence describes the sheet from looking at it; the places and the museum are from the key.")
print(json.dumps(w, ensure_ascii=False, indent=1))
if '--apply' in sys.argv:
    d.append(w); open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:]); print('applied', w['id'])
