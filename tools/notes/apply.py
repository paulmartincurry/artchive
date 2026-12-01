#!/usr/bin/env python3
"""Notes wave 3 (30 Nov 2026): check and merge notes written from the fact sheets of tools/notes/fetch.py.

Input: <workdir>/notes/*.json, each {id: {"note": "...", "ev": ["exact sentence from the article", ...]}}.
Every evidence line must occur in that work's fetched article (whitespace-insensitive), every note must have
at least one, and notes must avoid the words the voice rules out. Writes note, noteRev 4, noteSource and
drops labelOnly; evidence goes to data/wave3-notes-<n>.json. Usage: python3 tools/notes/apply.py <workdir> [--apply]
"""
import glob, json, os, re, sys
WAVE = os.environ.get('WAVE', '3')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BAN = re.compile(r'\b(masterpiece|stunning|breathtaking|iconic|haunting|evocative|beautiful|beautifully|celebrated|renowned|passed away|'
                 r'captures|invites|we see|you can|viewers?|symboli[sz]\w*|evokes?|poignant|remarkable|striking|vivid|testament)\b', re.I)
squash = lambda s: re.sub(r'\s+', ' ', s).strip()


def main(wd, apply):
    notes = {}
    for f in sorted(glob.glob(os.path.join(wd, 'notes', '*.json'))):
        notes.update(json.load(open(f, encoding='utf-8')))
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    a0, a1 = src.index('['), src.rindex(']') + 1
    works = json.loads(src[a0:a1]); by = {w['id']: w for w in works}
    bad, ok = [], {}
    for i, n in notes.items():
        w = by.get(i)
        if not w: bad.append((i, 'no such work')); continue
        if (w.get('note') or '').strip() and not os.environ.get('REPLACE'): bad.append((i, 'already has a note')); continue  # REPLACE=1 rewrites an earlier note on purpose
        text = squash(' '.join(open(f, encoding='utf-8').read() for f in (os.path.join(wd, 'src', i + x) for x in ('.txt', '.m.txt', '.prov.txt', '.ins.txt')) if os.path.exists(f)))
        if not n.get('ev'): bad.append((i, 'no evidence')); continue
        # an evidence line copied from a shortened view of the fact sheet: take the whole sentence it begins
        for k, e in enumerate(n['ev']):
            if squash(e) not in text and len(e) > 80:
                m = re.search(re.escape(squash(e)[:120]) + r'[^\n]*?[.!?](?=\s|$)', text)
                if m: n['ev'][k] = m.group(0)
        miss = [e for e in n['ev'] if squash(e) not in text]
        if miss: bad.append((i, 'evidence not in source: ' + miss[0][:60])); continue
        m = BAN.search(n['note'])
        if m: bad.append((i, 'word: ' + m.group(0))); continue
        sents = len(re.findall(r'[.!?](\s|$)', n['note']))
        if not 1 <= sents <= 5: bad.append((i, f'{sents} sentences')); continue
        ok[i] = n
    for b in bad: print('HOLD', *b)
    print('ok', len(ok), 'held', len(bad))
    if not apply: return
    for i, n in ok.items():
        w = by[i]
        w['note'] = n['note'].strip(); w['noteRev'] = 4
        nsrc = n.get('src') or ''
        su = (w.get('sourceUrl') or '').replace('http://', 'https://')
        dom = lambda u: re.sub(r'^https?://(www\.)?', '', u).split('/')[0]
        if nsrc and su and dom(nsrc) == dom(su) and 'wikipedia' not in nsrc: nsrc = su   # museum text: always the work's own record
        w['noteSource'] = nsrc or 'https://en.wikipedia.org/wiki/' + w['wikiWork'].replace(' ', '_')
        w.pop('labelOnly', None)
    k = 1
    while os.path.exists(os.path.join(ROOT, 'data', f'wave{WAVE}-notes-{k}.json')): k += 1
    json.dump({i: {'note': n['note'], 'source': by[i]['noteSource'], 'evidence': n['ev']} for i, n in ok.items()},
              open(os.path.join(ROOT, 'data', f'wave{WAVE}-notes-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(ROOT, 'data', 'works.js'), 'w', encoding='utf-8').write(src[:a0] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + src[a1:])
    print('wrote', len(ok), 'to works.js; evidence in', f'data/wave{WAVE}-notes-{k}.json')


if __name__ == '__main__':
    main(sys.argv[1], '--apply' in sys.argv)
