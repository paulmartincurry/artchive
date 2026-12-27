#!/usr/bin/env python3
"""Context pass on the writing cards (26 Dec 2026): put Paul's approved picks into works.js.

Reads picks.json: one entry per suggestion, {ids, line, note, prefix, src}. A new line goes to the first id only,
a note to every id, and a prefix is added in front of each id's own note. Stops unless each card still reads
as it did on the list Paul approved (old.json) and each line is the exact text of the piece.
Usage: python3 tools/notes/context1/apply.py [--apply]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORKS = os.path.join(HERE, '..', '..', '..', 'data', 'works.js')
STAMP = ' 26 Dec 2026 (Paul, context pass): '
load = lambda name: json.load(open(os.path.join(HERE, name), encoding='utf-8'))


def main(write):
    picks, old = load('picks.json'), load('old.json')
    text = open(WORKS, encoding='utf-8').read()
    start, end = text.index('['), text.rindex(']') + 1
    works = json.loads(text[start:end])
    by = {w['id']: w for w in works}
    for i, o in old.items():
        assert by[i]['hook'] == o['hook'] and by[i]['note'] == o['note'], f'{i} changed since the list'
    for p in picks:
        for n, i in enumerate(p['ids']):
            w, did = by[i], []
            if p.get('line') and n == 0:
                assert p['line'] in w['fullText'], f'{i}: line is not in the text'
                w['hook'] = w['excerpt'] = w['quote'] = p['line']
                did.append('pull quote changed to a fuller stretch of the same text, verbatim')
            if p.get('fullTextAdd'):
                w['fullText'] += p['fullTextAdd']
                did.append('closing sentence of the letter added to the longer text from the same edition, the skip marked with an ellipsis')
            note = p.get('note') or (p['prefix'] + w['note'] if p.get('prefix') else None)
            if note:
                w['note'], w['noteRev'] = note, 4
                if p.get('note'):
                    w['noteSource'] = p['src']
                did.append('note says who is speaking' if p.get('prefix') else 'note rewritten to say what the piece is about')
            w['auditNote'] = w['auditNote'].rstrip() + STAMP + '; '.join(did) + '.'
            print(i, '; '.join(did))
    if write:
        open(WORKS, 'w', encoding='utf-8').write(text[:start] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + text[end:])


if __name__ == '__main__':
    main('--apply' in sys.argv)
