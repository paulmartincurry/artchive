"""Extra taste signals, cached in tools/taste/signals.json (resumable).

  pv_m   12-month English Wikipedia pageviews of the maker's article (maker QID from match.json)
  pv_w   12-month pageviews of the work's own article (wikiWork)
  cu     number of wiki pages (all languages, main namespace) using the work's image on Commons:
         the site's own Commons file, else the lead image of the work's article
  hl     the holder flags the work as a highlight (Met isHighlight, Chicago is_boosted,
         Cleveland is_highlight)

Run after taste.py (which writes match.json). Polite: one request at a time, ~4/s, retries on 429.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, 'signals.json')
UA = {'User-Agent': 'TheArtchive/1.0 (https://www.paulmartincurry.com/artchive/; taste signals)'}
START, END = '2025110100', '2026103100'


def get(url, data=None, tries=6):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=12) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            if e.code in (429, 503, 502):
                ra = e.headers.get('Retry-After')
                time.sleep(int(ra) if ra and ra.isdigit() else 20 * (i + 1)); continue
            raise
        except Exception:
            time.sleep(2)
    return None


def save(S): json.dump(S, open(OUT, 'w'), ensure_ascii=False)


def pageviews(title):
    t = urllib.parse.quote(title.replace(' ', '_'), safe='')
    j = get(f'https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{t}/monthly/{START}/{END}')
    time.sleep(1.0)
    return sum(i['views'] for i in (j or {}).get('items', []))


def globalusage(fname):
    n, cont = 0, {}
    while True:
        q = {'action': 'query', 'prop': 'globalusage', 'titles': 'File:' + fname, 'gulimit': 500,
             'gunamespace': 0, 'format': 'json', **cont}
        j = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(q)) or {}
        for p in j.get('query', {}).get('pages', {}).values(): n += len(p.get('globalusage', []))
        time.sleep(0.6)
        if 'continue' in j and n < 3000: cont = j['continue']
        else: return n


def commons_file(url):
    m = re.search(r'upload\.wikimedia\.org/wikipedia/commons/(?:thumb/)?[0-9a-f]/[0-9a-f]{2}/([^/]+)', url or '')
    return urllib.parse.unquote(m.group(1)) if m else None


def main():
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = [w for w in json.loads(src[src.index('['):src.rindex(']') + 1]) if w.get('itemType') != 'literature']
    match = json.load(open(os.path.join(HERE, 'match.json')))
    S = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for k in ('makerTitle', 'pvTitle', 'cuFile', 'leadImage', 'hl'): S.setdefault(k, {})
    step = sys.argv[1] if len(sys.argv) > 1 else 'all'

    # 1. maker QID -> English article title (SPARQL, chunks of 300)
    if step in ('all', 'titles'):
        qs = sorted({v['mq'] for v in match.values() if v['mq']} - set(S['makerTitle']))
        for i in range(0, len(qs), 300):
            vals = ' '.join('wd:' + q for q in qs[i:i + 300])
            q = f'SELECT ?q ?t WHERE {{ VALUES ?q {{ {vals} }} ?a schema:about ?q; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?t }}'
            j = get('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': q, 'format': 'json'}).encode())
            got = {b['q']['value'].rsplit('/', 1)[1]: b['t']['value'] for b in (j or {}).get('results', {}).get('bindings', [])}
            for qq in qs[i:i + 300]: S['makerTitle'][qq] = got.get(qq, '')
            save(S); print('titles', i + 300, len(qs), flush=True); time.sleep(2)

    # 2. pageviews for every maker title and work article
    if step in ('all', 'pv'):
        titles = {t for t in S['makerTitle'].values() if t} | {v['wiki'] for v in match.values() if v['wiki']}
        todo = sorted(titles - set(S['pvTitle']))
        for i, t in enumerate(todo):
            S['pvTitle'][t] = pageviews(t)
            if i % 100 == 0: save(S); print('pv', i, len(todo), flush=True)
        save(S)

    # 3. lead image of each work article (batch of 50), then global usage per file
    if step in ('all', 'cu'):
        arts = sorted({v['wiki'] for v in match.values() if v['wiki']} - set(S['leadImage']))
        for i in range(0, len(arts), 50):
            q = {'action': 'query', 'prop': 'pageimages', 'piprop': 'name', 'titles': '|'.join(arts[i:i + 50]),
                 'redirects': 1, 'format': 'json'}
            j = get('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode(q)) or {}
            qq = j.get('query', {}); back = {}
            for r in qq.get('normalized', []) + qq.get('redirects', []): back[r['to']] = back.get(r['from'], r['from'])
            for p in qq.get('pages', {}).values():
                S['leadImage'][back.get(p['title'], p['title'])] = p.get('pageimage', '')
            for t in arts[i:i + 50]: S['leadImage'].setdefault(t, '')
            save(S); time.sleep(0.5)
        files = set()
        for w in works:
            f = commons_file(w.get('imageUrl')) or (S['leadImage'].get((match.get(w['id']) or {}).get('wiki') or '') or None)
            if f: files.add(f)
        todo = sorted(files - set(S['cuFile']))
        for i, f in enumerate(todo):
            S['cuFile'][f] = globalusage(f)
            if i % 100 == 0: save(S); print('cu', i, len(todo), flush=True)
        save(S)

    # 4. holder highlight flags
    if step in ('all', 'hl'):
        aic = {}
        for w in works:
            m = re.search(r'artic\.edu/artworks/(\d+)', w.get('sourceUrl') or '')
            if m: aic[m.group(1)] = w['id']
        ids = sorted(set(aic) - {k[4:] for k in S['hl'] if k.startswith('aic:')})
        for i in range(0, len(ids), 100):
            j = get('https://api.artic.edu/api/v1/artworks?fields=id,is_boosted&limit=100&ids=' + ','.join(ids[i:i + 100])) or {}
            for d in j.get('data', []): S['hl']['aic:' + str(d['id'])] = bool(d.get('is_boosted'))
            save(S); time.sleep(1)
        if 'cma:_done' not in S['hl']:
            skip = 0
            while True:
                j = get(f'https://openaccess-api.clevelandart.org/api/artworks/?highlight=1&limit=500&skip={skip}&fields=accession_number') or {}
                d = j.get('data', [])
                for x in d: S['hl']['cma:' + x['accession_number']] = True
                if len(d) < 500: break
                skip += 500; time.sleep(1)
            S['hl']['cma:_done'] = True; save(S)
        met = set()
        for w in works:
            m = re.search(r'metmuseum\.org/art/collection/search/(\d+)', w.get('sourceUrl') or '')
            if m: met.add(m.group(1))
        todo = sorted(met - {k[4:] for k in S['hl'] if k.startswith('met:')})
        for i, oid in enumerate(todo):
            j = get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}')
            if j is not None: S['hl']['met:' + oid] = bool(j.get('isHighlight'))
            time.sleep(0.25)
            if i % 100 == 0: save(S); print('met', i, len(todo), flush=True)
        save(S)
    print({k: len(v) for k, v in S.items()})


if __name__ == '__main__':
    main()
