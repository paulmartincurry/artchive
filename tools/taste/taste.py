#!/usr/bin/env python3
"""A taste score (0-100) for every artwork, written into data/works.js as `taste` (30 Nov 2026).

Paul's order is the dramatic and intense, then the beautiful and quiet, then the famous; the
holder rounds of late November added breadth that should sit deeper. The score mixes:
  how well known the maker is and whether the work has Wikipedia articles of its own (fame.json),
  whether the work came in a hand-picked round or a holder round, Paul's front-of-house pool,
  the mood, whether it has a note, and two things that read as archive rather than art
  (a record with no English medium line; a pale sheet with no colour in it).
The wall's shuffle and the order of search results lean on it; nothing is hidden by it.
Writing keeps `fame`. Run: python3 tools/taste/taste.py [--apply], then build_pages.py.
"""
import json, math, os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))


# Work matches checked by hand and found to be another painting (1 Dec 2026)
BAD_WORK = {'VAULT-11082',  # Munich Engelsturz matched to The Fall of the Damned
            'VAULT-5211'}   # Washington Mystic Marriage matched to the Detroit version

def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"[’'`]", '', s)
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()


PREFIX = re.compile(r'^(attributed to|workshop of|studio of|circle of|follower of|school of|after|manner of|style of|possibly|probably|and workshop)\s+')

def maker_keys(artist):
    a = artist or ''
    keys = []
    br = re.findall(r'\(([^)]*)\)', a)
    base = re.sub(r'\([^)]*\)', '', a)
    for part in [base] + br:
        for piece in re.split(r';| and | & ', part):
            n = PREFIX.sub('', norm(piece))
            n = re.sub(r'\s+', ' ', re.sub(r'\b(and workshop|and studio|workshop|the elder|the younger|sr|jr)\b', '', n)).strip()
            if n: keys.append(n)
    return keys


CURATED = {'heroes', 'famous', 'dark', 'weird', 'steal', 'japan', 'occult', 'nature', 'cosmos', 'illus', 'world', 'photo', 'c20',
           'film', 'prb', 'vibert', 'edges', 'deep', 'wanted', 'colour', 'spectrum', 'gems', 'covers', 'posters', 'west', 'avant',
           'modern', 'gov', 'protest', 'popular'}
MOOD = {'Dread': 1.0, 'Fury': 1.0, 'Sublime': 0.85, 'Dark Humor': 0.75, 'Melancholy': 0.7, 'Yearning': 0.55, 'Resolve': 0.5}


def commons_file(url):
    m = re.search(r'upload\.wikimedia\.org/wikipedia/commons/(?:thumb/)?[0-9a-f]/[0-9a-f]{2}/([^/]+)', url or '')
    import urllib.parse
    return urllib.parse.unquote(m.group(1)) if m else None


def main(apply):
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    a0, a1 = src.index('['), src.rindex(']') + 1
    works = json.loads(src[a0:a1])
    fame = json.load(open(os.path.join(HERE, 'fame.json'), encoding='utf-8'))
    mk = {}
    for m in fame['makers']:
        for n in [m['name']] + m['aka']:
            k = norm(n)
            for kk in {k, re.sub(r'\b(the elder|the younger|sr|jr)\b', '', k).strip(), re.sub(r'\s+', ' ', k)}:
                kk = re.sub(r'\s+', ' ', kk).strip()
                if len(kk) > 3 and mk.get(kk, (0,))[0] < m['n']: mk[kk] = (m['n'], m['id'])
    wk = {}
    for w in fame['works']:
        for n in [w['name']] + w['aka']:
            k = norm(n)
            if len(k) > 2: wk.setdefault(k, []).append(w)
    inv_path = os.path.join(HERE, 'inv_match.json')
    INV = json.load(open(inv_path)) if os.path.exists(inv_path) else {}
    sig_path = os.path.join(HERE, 'signals.json')
    SG = json.load(open(sig_path)) if os.path.exists(sig_path) else {}
    for k in ('makerTitle', 'pvTitle', 'cuFile', 'leadImage', 'hl'): SG.setdefault(k, {})
    ih = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    foh = set(re.findall(r"'(VAULT-\d+)'", ih[ih.index('function frontOfHouse'):ih.index('function frontOfHouse') + 20000].split('};')[0]))

    out, matched, match, sigs = {}, {'maker': 0, 'work': 0}, {}, {}
    for w in works:
        if w.get('itemType') == 'literature': continue
        keys = maker_keys(w.get('artist'))
        anon = not keys or keys[0].startswith('maker unknown') or keys[0] in ('anonymous', 'unknown')
        mn, mq = max([mk.get(k, (0, None)) for k in keys] + [(0, None)])
        if not mn and not anon:   # "Rembrandt van Rijn" vs "Rembrandt": try first and last words
            for k in keys:
                t = k.split()
                if len(t) > 2: mn, mq = max((mn, mq), mk.get(t[0] + ' ' + t[-1], (0, None)), key=lambda x: x[0])
        if mn: matched['maker'] += 1
        mf = min(1, math.log1p(mn) / math.log1p(120)) if mn else (0.35 if anon else 0.15)
        t0 = w.get('title') or ''
        titles = {norm(re.sub(r'\([^)]*\)', '', t0)), norm(t0)} | {norm(x) for x in re.findall(r'\(([^)]*)\)', t0)}
        al = w.get('aliases') or []
        if isinstance(al, str): al = al.split(',')
        titles |= {norm(re.sub(r'\([^)]*\)', '', x)) for x in al if isinstance(x, str)} | {norm(x) for x in al if isinstance(x, str)}
        wn, wiki, wq = 0, None, None
        for c in [c for t in titles if len(t) > 2 for c in wk.get(t, [])]:
            cm = norm(c.get('maker') or '')
            ok = (not cm and anon and len(t0.split()) >= 3) or bool(cm and any(cm.split()[-1] in k.split() for k in keys))
            if ok and c['n'] > wn: wn, wiki, wq = c['n'], c.get('wiki'), c['id']
        iv = INV.get(w['id'])   # Wikidata item matched by the holder's inventory number (1 Dec 2026)
        if iv and iv['n'] > wn: wn, wiki, wq = iv['n'], iv.get('wiki'), iv['wq']
        if w['id'] in BAD_WORK: wn, wiki, wq = 0, None, None
        if wn: matched['work'] += 1
        wf = min(1, math.log1p(wn) / math.log1p(40)) if wn else 0
        cs = w.get('colourStrength') or [0] * 9
        pale = 1 if (len(cs) == 9 and cs[8] >= 55 and max(cs[:5]) < 15) else 0
        archival = 1 if w.get('mediumBlank') else 0
        # extra signals (signals.py): attention now, image reach, the holder's own pick
        mt = SG['makerTitle'].get(mq or '', '')
        pvm = SG['pvTitle'].get(mt, 0) if mt else 0
        pvw = SG['pvTitle'].get(wiki, 0) if wiki else 0
        cf = commons_file(w.get('imageUrl')) or (SG['leadImage'].get(wiki or '') or None)
        cuN = SG['cuFile'].get(cf, 0) if cf else 0
        src_ = w.get('sourceUrl') or ''
        hk = (('aic:' + re.search(r'artic\.edu/artworks/(\d+)', src_).group(1)) if 'artic.edu/artworks/' in src_ else
              ('met:' + re.search(r'search/(\d+)', src_).group(1)) if 'metmuseum.org/art/collection/search/' in src_ else
              ('cma:' + src_.rstrip('/').rsplit('/', 1)[1]) if 'clevelandart.org/art/' in src_ else '')
        hl = 1 if SG['hl'].get(hk) else 0
        mpv = min(1, math.log10(pvm + 1) / math.log10(2e6))
        wpv = min(1, math.log10(pvw + 1) / math.log10(1e6))
        cu = min(1, math.log1p(cuN) / math.log1p(200))
        s = (0.18 * mf + 0.10 * mpv + 0.15 * wf + 0.12 * wpv + 0.08 * cu + 0.07 * hl
             + 0.10 * (w.get('grow') in CURATED or not w.get('grow')) + 0.12 * MOOD.get(w.get('emotionShort'), 0.5)
             + 0.06 * bool((w.get('note') or '').strip()) + 0.10 * (w['id'] in foh) - 0.06 * archival - 0.06 * pale)
        sigs[w['id']] = (pvm, pvw, cuN, hl)
        out[w['id']] = (max(0, min(100, round(s * 100))), wn, wiki)
        match[w['id']] = {'mq': mq, 'wq': wq, 'wiki': wiki}
    print('makers matched', matched['maker'], 'works matched', matched['work'], 'of', len(out))
    vals = sorted(v[0] for v in out.values())
    print('quartiles', [vals[int(len(vals) * q)] for q in (0.1, 0.25, 0.5, 0.75, 0.9, 0.99)])
    json.dump(match, open(os.path.join(HERE, 'match.json'), 'w'))
    if apply:
        for w in works:
            if w['id'] in out:
                w['taste'] = out[w['id']][0]
                if out[w['id']][2]: w['wikiWork'] = out[w['id']][2]
                else: w.pop('wikiWork', None)
        open(os.path.join(ROOT, 'data', 'works.js'), 'w', encoding='utf-8').write(src[:a0] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + src[a1:])
    return works, out, sigs


if __name__ == '__main__':
    main('--apply' in sys.argv)
