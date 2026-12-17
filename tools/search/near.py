#!/usr/bin/env python3
"""Write tools/search/near.txt into data/lexicon.json as "_near" (17 Dec 2026).

Under a "Not in the Artchive" placard the search runs on these words in place of the maker's name,
so what follows the placard is the free work nearest to it, not works that share a first name.
Keys are the maker's name folded the way the page folds a search (pNorm in index.html).
"""
import json, os, re, unicodedata
HERE = os.path.dirname(__file__)
P = os.path.join(HERE, '..', '..', 'data', 'lexicon.json')
def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
near = {}
for line in open(os.path.join(HERE, 'near.txt'), encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('#') or '|' not in line: continue
    a, b = line.split('|', 1)
    near[fold(a)] = b.strip()
L = json.load(open(P, encoding='utf-8'))
L['_near'] = near
json.dump(L, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {fold(i['a']) for i in json.load(open(os.path.join(HERE, '..', '..', 'data', 'placards.json')))['items'] if i.get('a')}
miss = [k for k in near if k not in names]
print(len(near), 'hints;', 'no placard for:', miss)
