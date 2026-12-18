#!/usr/bin/env python3
"""Writing notes, wave two on (17 Dec 2026): notes for writing pieces from fact pools.

A pool is a short list of finished, sourced sentences about one book (key "Author/Book", the part of the
title before " — ", ": " or " (") or one author (key "Author"). Each fact carries evidence: exact runs of
words from the stripped English Wikipedia article named in the pool. A piece takes one fact (a sentence or
two that belong together) from its book's pool, else its author's, turning through the list so neighbours
differ. A fact may carry a third item, {'t': regex, 'not': regex}, matched against the piece's title: 't'
facts are only for those pieces and are used before the general ones, 'not' keeps a fact off them. X in a pool file gives one
piece its own note. Pools live in pools/*.py as P = {key: (article, [(fact, [evidence...]), ...])} and
X = {id: (article, note, [evidence...])}.

python3 build.py            check, write w/notes/m.json and w/src/<id>.txt (the paragraphs the evidence sits in)
then from the repo root:    WAVE=lit2 python3 tools/notes/apply.py tools/notes/lit2/w [--apply]
The raw articles are read from $WN (default /home/claude/wn/wk2, fetched with index.php?title=..&action=raw);
articles/<name>.txt keeps the evidence paragraphs so the check can be rerun without them.
From pools/c01.py on, evidence may be a number: sentence n of the pool's article as sents() cuts it (the digest
that printed the numbers was a scratch script); pools/_frozen.json keeps the text of every numbered sentence used.
From pools/d01.py on (wave five), a source may be the edition a piece was cut from instead of a Wikipedia article:
a file whose first line is <!--SRC url--> (the Gutenberg text with its paragraphs joined), and the note's source is that url.
"""
import glob, importlib.util, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(H)))
WN = os.environ.get('WN', '/home/claude/wn/wk2')
sq = lambda s: re.sub(r'\s+', ' ', s).strip()
def strip(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S); t=re.sub(r'<ref[^>]*/>','',t); t=re.sub(r'<ref[^>]*>.*?</ref>','',t,flags=re.S)
    for _ in range(6): t=re.sub(r'\{\{[^{}]*\}\}','',t)
    t=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]','',t); t=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\[\[([^\]]*)\]\]',r'\1',t)
    return re.sub(r"'{2,}",'',t)
_art = {}
def article(name):
    if ' + ' in name and name not in _art:      # two sources for one note: the first is the one cited
        A = [article(n) for n in name.split(' + ')]; _art[name] = ('\n'.join(a[0] for a in A), A[0][1], False)
    if name not in _art:
        p = os.path.join(WN, name.replace('/', '_') + '.txt'); k = os.path.join(H, 'articles', name.replace('/', '_') + '.txt')
        if os.path.exists(p):
            raw = open(p, encoding='utf-8').read(); m = re.match(r'<!--REDIRECTED ([^>]*)-->', raw)
            u = re.match(r'<!--SRC ([^>]*)-->', raw)
            _art[name] = (raw[u.end():] if u else strip(raw), u.group(1) if u else m.group(1) if m else name, True)
        elif os.path.exists(k):
            d = open(k, encoding='utf-8').read(); t, body = d.split('\n', 1); _art[name] = (body, t, False)
        else: _art[name] = ('', name, False)
    return _art[name]
def paras(name, evs):
    t, title, full = article(name)
    if not full: return t
    P = [p for p in t.split('\n') if p.strip()]; keep = []
    for e in evs:
        for p in P:
            if sq(e) in sq(p) and p not in keep: keep.append(p); break
        else:
            if sq(e) in sq(t): i = sq(t).index(sq(e)); keep.append(sq(t)[max(0, i - 200): i + len(sq(e)) + 200])
    return '\n'.join(keep)
_sent = {}
FROZEN = os.path.join(H, 'pools', '_frozen.json')
_frozen = json.load(open(FROZEN, encoding='utf-8')) if os.path.exists(FROZEN) else {}
def sents(name):
    """The article cut into sentences; a pool may give evidence as a sentence number (see d.py in the docstring)."""
    if name not in _sent:
        t, title, full = article(name)
        if full:
            t = re.sub(r'\n[|!{][^\n]*', '', t); q = sq(t)
            _sent[name] = re.split(r'(?<=[a-z0-9\)"][.!?]) (?=[A-Z"])', q)
        else: _sent[name] = None
    return _sent[name]
def ev_text(name, e):
    if not isinstance(e, int): return e
    S = sents(name)
    if S is not None and e < len(S): _frozen.setdefault(name, {})[str(e)] = S[e]; return S[e]
    return _frozen.get(name, {}).get(str(e), '<<no sentence %d>>' % e)
base = lambda t: re.split(r' — |: | \(', t)[0].strip()
auth = lambda a: re.split(r' \(|, trans| — ', a or '')[0].strip()
def main():
    P, X = {}, {}
    for f in sorted(glob.glob(H + '/pools/*.py')):
        sp = importlib.util.spec_from_file_location('m', f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for k, v in getattr(m, 'P', {}).items():
            if k in P: print('DUP pool', k)
            P[k] = v
        X.update(getattr(m, 'X', {}))
    bad = 0; used = {}
    for k in list(P):
        art, facts = P[k]; P[k] = (art, [(f[0], [ev_text(art, e) for e in f[1]]) + tuple(f[2:]) for f in facts])
    for k, (art, facts) in P.items():
        q = sq(article(art)[0])
        if not q: print('NO ARTICLE', k, art); bad += 1; continue
        for fact, ev, *_ in facts:
            for e in ev:
                if sq(e) not in q: print('MISS', k, '|', e[:70]); bad += 1
            n = len(fact.split())
            if n > 27 * max(1, len(re.findall(r'[.!?](\s|$)', fact))): print('LONG fact', k, '|', fact[:50])
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['): src.rindex(']') + 1])
    todo = [w for w in works if w['id'].startswith('LIT-') and not (w.get('note') or '').strip()]
    todo.sort(key=lambda w: int(w['id'][4:]))
    out = {}; turn = {}; os.makedirs(H + '/w/src', exist_ok=True); os.makedirs(H + '/w/notes', exist_ok=True)
    for f in glob.glob(H + '/w/src/*.txt'): os.remove(f)
    for w in todo:
        i = w['id']
        if i in X:
            art, note, ev = X[i]; q = sq(article(art)[0]); ev = [ev_text(art, e) for e in ev]
            for e in ev:
                if sq(e) not in q: print('MISS', i, '|', e[:70]); bad += 1
        else:
            k = auth(w.get('artist')) + '/' + base(w['title'])
            if k not in P: k = auth(w.get('artist'))
            if k not in P: continue
            art, facts = P[k]; title = w['title']
            ok = [f for f in facts if not (len(f) > 2 and (('not' in f[2] and re.search(f[2]['not'], title)) or ('t' in f[2] and not re.search(f[2]['t'], title))))]
            pref = [f for f in ok if len(f) > 2 and 't' in f[2]]          # a fact written for this kind of piece comes before the general ones
            pool = pref or ok
            if not pool: continue
            tk = (k, bool(pref)); t = turn.get(tk, 0); turn[tk] = t + 1
            f = pool[t % len(pool)]; note = f[0]; ev = list(f[1])
        if len(note.split()) > 64: print('LONG note', i, len(note.split()))
        title = article(art)[1]
        out[i] = {'note': note, 'ev': ev, 'src': title if title.startswith('http') else 'https://en.wikipedia.org/wiki/' + title.replace(' ', '_')}
        open(f'{H}/w/src/{i}.txt', 'w', encoding='utf-8').write(paras(art, ev)); used.setdefault(art, set()).update(ev)
    for k, (art, facts) in P.items():          # every pool's evidence, so the saved paragraphs cover earlier waves too
        for f in facts: used.setdefault(art, set()).update(f[1])
    for i, (art, note, ev) in X.items(): used.setdefault(art, set()).update(ev_text(art, e) for e in ev)
    for art, evs in list(used.items()):
        if ' + ' in art:
            for n in art.split(' + '): used.setdefault(n, set()).update(e for e in evs if sq(e) in sq(article(n)[0]))
    for art, evs in used.items():
        if article(art)[2]:
            k = os.path.join(H, 'articles', art.replace('/', '_') + '.txt'); new = paras(art, sorted(evs)).split('\n')
            old = open(k, encoding='utf-8').read().split('\n')[1:] if os.path.exists(k) else []      # keep what earlier waves cited
            open(k, 'w', encoding='utf-8').write(article(art)[1] + '\n' + '\n'.join(old + [x for x in new if x not in old]))
    json.dump(_frozen, open(FROZEN, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    json.dump(out, open(H + '/w/notes/m.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(P), 'pools,', len(X), 'own notes;', len(out), 'of', len(todo), 'pieces get a note; problems', bad)
if __name__ == '__main__': main()
