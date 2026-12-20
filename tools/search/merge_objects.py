"""Merge the object inventory (INVENTORY.md) into data/works.js and data/see.json.

Input: a folder of *.jsonl files from the inventory describers, one {"id": ..., "o": [...]} per line.
Per artwork it sets
  seeObjs   the nameable things in the picture, singular, lower case; for search only, never displayed
and per writing piece the same field from INVENTORY-WRITING.md: the concrete things the text names (20 Dec 2026).
and rewrites data/see.json as seeText plus the objects, so the site's search (loadSee in index.html) reads both.
build_pages.py leaves seeObjs out of site.js, as it does seeText.

usage: python3 tools/search/merge_objects.py <folder>      (a later file wins for the same id)
       python3 tools/search/merge_objects.py --see-only    (rewrite see.json from works.js alone)
"""
import json, os, sys, glob, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'data', 'works.js')

# Words that say nothing a searcher wants, or describe the scan rather than the work.
DROP = {'text', 'border', 'frame', 'pedestal', 'background', 'foreground', 'landscape', 'scene', 'image', 'picture',
        'painting', 'artwork', 'object', 'thing', 'figure', 'figures', 'detail', 'margin', 'mount', 'plate number',
        'shadow', 'light', 'colour', 'color', 'pattern', 'design', 'surface', 'edge', 'corner', 'stain', 'museum label'}
# Plurals the describers sometimes write anyway.
IRREG = {'people': 'person', 'men': 'man', 'women': 'woman', 'children': 'child', 'feet': 'foot', 'teeth': 'tooth',
         'mice': 'mouse', 'geese': 'goose', 'oxen': 'ox', 'leaves': 'leaf', 'wolves': 'wolf', 'knives': 'knife',
         'sheaves': 'sheaf', 'shelves': 'shelf', 'loaves': 'loaf', 'calves': 'calf', 'halves': 'half'}
KEEP_S = {'glasses', 'scissors', 'trousers', 'bellows', 'compass', 'cross', 'dress', 'harness', 'mattress', 'grass',
          'moss', 'bus', 'cactus', 'iris', 'chess', 'fortress', 'goddess', 'princess', 'abbess', 'canvas', 'lotus',
          'octopus', 'walrus', 'hippopotamus', 'asparagus', 'tennis', 'ibis', 'pelvis', 'atlas', 'boss', 'bass',
          'mass', 'class', 'brass', 'glass', 'lens', 'grapes', 'stairs', 'pants', 'shorts', 'tongs', 'pliers',
          'binoculars', 'clothes', 'arms', 'ruins', 'bagpipes', 'cymbals', 'headquarters', 'series', 'species',
          'jeans', 'news', 'dice', 'genitals', 'buttocks', 'breasts'}


def norm(t):
    t = re.sub(r'\s+', ' ', str(t).strip().lower()).strip(' .,;:')
    if not t or len(t) > 40: return ''
    words = t.split(' '); last = words[-1]
    if last in IRREG: last = IRREG[last]
    elif last not in KEEP_S and len(last) > 3 and last.endswith('s') and not last.endswith(('ss', 'us', 'is')):
        last = last[:-3] + 'y' if last.endswith('ies') else (last[:-2] if last.endswith(('ches', 'shes', 'xes', 'sses')) else last[:-1])
    t = ' '.join(words[:-1] + [last])
    return '' if t in DROP else t


def see_value(w):
    s = (w.get('seeText') or '').strip()
    o = w.get('seeObjs') or []
    if o: s = (s + ' Things: ' + ', '.join(o) + '.').strip()
    return s


def main():
    raw = open(DATA, encoding='utf-8').read(); a = raw.index('['); b = raw.rindex(']') + 1
    works = json.loads(raw[a:b])
    n = 0
    if sys.argv[1:] and sys.argv[1] != '--see-only':
        inv = {}
        for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.jsonl'))):
            for line in open(f, encoding='utf-8'):
                line = line.strip()
                if not line: continue
                try: r = json.loads(line)
                except Exception: continue
                if r.get('o') is None: continue
                seen, out = set(), []
                for t in r['o']:
                    t = norm(t)
                    if t and t not in seen: seen.add(t); out.append(t)
                inv[r['id']] = out
        for w in works:
            if w['id'] not in inv: continue
            if inv[w['id']]: w['seeObjs'] = inv[w['id']]
            else: w.pop('seeObjs', None)
            n += 1
        open(DATA, 'w', encoding='utf-8').write(raw[:a] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + raw[b:])
    see = {w['id']: see_value(w) for w in works if see_value(w)}
    json.dump(see, open(os.path.join(ROOT, 'data', 'see.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('inventories merged', n, '| with objects', sum(1 for w in works if w.get('seeObjs')), '| writing', sum(1 for w in works if w.get('seeObjs') and w.get('itemType') == 'literature'), '| see.json', len(see))


if __name__ == '__main__':
    main()
