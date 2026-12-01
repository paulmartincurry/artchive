#!/usr/bin/env python3
"""Notes census (1 Dec 2026): for every label-only artwork, fetch the holder's own descriptive text
and count which works have material for a note. Writes nothing to works.js.

Cache: <workdir>/src/<id>.m.txt (holder text, empty if none) and <workdir>/src/<id>.lang (en or other).
Report: <workdir>/census.json  {id: {host, chars, lang, facts}} and a table on stdout.
Holders reached: Chicago, Cleveland, Minneapolis, Getty, Städel (English "About the Work"),
Barnes (long/short description), Newfields (narratives), Rijksmuseum (Linked Art descriptions),
Library of Congress (summary and notes), Walters (open-data CSV Description), National Palace Museum
(DetailEng description), National Museum in Warsaw and Kraków (publicDescriptions, Polish),
Web umenia (description, Slovak). Anything else is counted as "no text reachable".
Usage: python3 tools/notes/census.py <workdir> [host-substring ...]
"""
import csv, html, json, os, re, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; museum notes)'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch import sentences, KEY
from fetch_museum import clean
from fetch_getty import record as getty_record

WALTERS_CSV = '/home/claude/waltersartmuseum/api-thewalters-org/art.csv'


def req(url, accept='application/json', extra=None):
    h = {'User-Agent': UA, 'Accept': accept}
    h.update(extra or {})
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=45).read().decode('utf-8', 'replace')


def jget(url, **kw):
    return json.loads(req(url, **kw))


def text_of(h):
    h = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', h, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


_walters = None


def walters(acc):
    global _walters
    if _walters is None:
        _walters = {}
        csv.field_size_limit(10 ** 8)
        with open(WALTERS_CSV, encoding='utf-8', newline='') as f:
            for r in csv.DictReader(f):
                _walters[r['AccessionNumber']] = r.get('Description') or ''
    return clean(_walters.get(acc, ''))


def fetch(w):
    """Return (text, lang) from the holder, or ('', 'en') when the holder has none."""
    su = (w.get('sourceUrl') or '').replace('http://', 'https://')
    m = re.search(r'artic\.edu/artworks/(\d+)', su)
    if m:
        d = jget(f'https://api.artic.edu/api/v1/artworks/{m.group(1)}?fields=id,description,short_description')['data']
        return clean(d.get('description')) or clean(d.get('short_description')), 'en'
    if 'clevelandart.org/art/' in su:
        acc = su.rstrip('/').rsplit('/', 1)[-1]
        d = jget(f'https://openaccess-api.clevelandart.org/api/artworks/{acc}')['data']
        return '\n'.join(x for x in [clean(d.get('description')), clean(d.get('did_you_know'))] if x), 'en'
    m = re.search(r'artsmia\.org/art/(\d+)', su)
    if m:
        return clean(jget(f'https://search.artsmia.org/id/{m.group(1)}').get('text')), 'en'
    if 'getty.edu/art/collection/object/' in su:
        r, txt = getty_record(su) or {}, ''
        for x in r.get('referred_to_by', []):
            if 'Description' in [c.get('_label') for c in x.get('classified_as', [])] and x.get('content'):
                t = clean(x['content'])
                if len(t) > len(txt): txt = t
        return txt, 'en'
    if 'staedelmuseum.de/en/work/' in su:
        t = text_of(req(su, 'text/html'))
        m = re.search(r'About the Work (.*?)(?: About the Acquisition | Provenance | Literature | Digital Collection |$)', t)
        return (m.group(1).strip() if m else ''), 'en'
    m = re.search(r'barnesfoundation\.org/objects/(\d+)', su)
    if m:
        body = urllib.parse.quote(json.dumps({'query': {'term': {'id': int(m.group(1))}}}))
        h = jget(f'https://collection.barnesfoundation.org/api/search?body={body}').get('hits', {}).get('hits', [])
        s = h[0]['_source'] if h else {}
        return '\n'.join(clean(s.get(k)) for k in ('longDescription', 'shortDescription') if clean(s.get(k))), 'en'
    if 'discovernewfields.org/art/artwork/' in su:
        raw = req(su, 'text/html').replace('\\"', '"').replace('\\n', ' ')
        out = []
        for mm in re.finditer(r'"narratives":\[(.*?)\]', raw):
            out += [clean(t) for t in re.findall(r'"(?:text|body|content|narrative)":"(.*?)"(?=,"|})', mm.group(1))]
        return '\n'.join(x for x in out if x), 'en'
    m = re.search(r'rijksmuseum\.nl/(?:en|nl)/collection/([^/?#]+)', su)
    if m:
        s = jget('https://data.rijksmuseum.nl/search/collection?' + urllib.parse.urlencode({'objectNumber': m.group(1)}))
        items = s.get('orderedItems') or []
        if not items: return '', 'en'
        o = jget(items[0]['id'], accept='application/ld+json')
        best, lang = '', 'en'
        for x in o.get('referred_to_by', []) + o.get('subject_of', []):
            c = x.get('content') if isinstance(x.get('content'), str) else ''
            langs = [l.get('_label', '') + l.get('id', '') for l in x.get('language', [])]
            is_en = any('English' in l or '300388277' in l for l in langs)
            if c and len(c) > 120 and (is_en or not best):
                if is_en or len(c) > len(best): best, lang = clean(c), ('en' if is_en else 'nl')
        return best, lang
    m = re.search(r'loc\.gov/(?:item|pictures/item)/([^/]+)', su)
    if m:
        it = jget(f'https://www.loc.gov/item/{m.group(1)}/?fo=json').get('item', {})
        parts = []
        for k in ('summary', 'notes', 'description'):
            v = it.get(k)
            parts += [clean(x) for x in (v if isinstance(v, list) else [v]) if isinstance(x, str) and len(x) > 60]
        return '\n'.join(dict.fromkeys(parts)), 'en'
    m = re.search(r'thewalters\.org/object/([^/]+)', su)
    if m:
        return walters(m.group(1)), 'en'
    m = re.search(r'npm\.gov\.tw/Collection/Detail\?id=(\d+)&dep=(\w)', su)
    if m and False:  # the DetailEng page holds subject tags, not prose; left out

        t = text_of(req(f'https://digitalarchive.npm.gov.tw/opendata/Pub/DetailEng/{m.group(1)}?dep={m.group(2)}&mode=full', 'text/html'))
        mm = re.search(r'(?:Description|Introduction)\s*:?\s*(.{150,4000}?)(?: Rights| Copyright| Image| Related|$)', t)
        return (mm.group(1).strip() if mm else ''), 'en'
    m = re.search(r'(cyfrowe\.mnw\.art\.pl|zbiory\.mnk\.pl)/en/catalog/(\d+)', su)
    if m:
        api = 'https://cyfrowe-api.mnw.art.pl' if 'mnw' in m.group(1) else 'https://api-zbiory.mnk.pl'
        d = jget(f'{api}/api/object/{m.group(2)}', extra={'Accept-Language': 'en'}).get('data', {})
        t = '\n'.join(clean(x.get('text')) for x in d.get('publicDescriptions') or [] if x.get('text'))
        return t, 'pl'
    m = re.search(r'webumenia\.sk/dielo/([^/?#]+)', su)
    if m:
        d = jget(f'https://www.webumenia.sk/api/v2/items/{m.group(1)}')
        d = d.get('data', d)
        return clean(d.get('description')), 'sk'
    return None, None


def host(su):
    m = re.search(r'https?://(?:www\.)?([^/]+)', su or '')
    return m.group(1) if m else '-'


def main(wd, only):
    os.makedirs(os.path.join(wd, 'src'), exist_ok=True)
    src = open(os.path.join(ROOT, 'data', 'works.js'), encoding='utf-8').read()
    works = json.loads(src[src.index('['):src.rindex(']') + 1])
    cand = [w for w in works if str(w.get('id', '')).startswith('VAULT') and not (w.get('note') or '').strip()]
    cand.sort(key=lambda w: -(w.get('taste') or 0))
    rep_p = os.path.join(wd, 'census.json')
    rep = json.load(open(rep_p)) if os.path.exists(rep_p) else {}
    for i, w in enumerate(cand):
        h = host(w.get('sourceUrl'))
        if only and not any(o in h for o in only): continue
        p = os.path.join(wd, 'src', w['id'] + '.m.txt')
        lp = os.path.join(wd, 'src', w['id'] + '.lang')
        if not os.path.exists(p):
            try:
                txt, lang = fetch(w)
            except Exception as e:
                print('err', w['id'], h, str(e)[:80]); time.sleep(2); continue
            if txt is None:
                rep[w['id']] = {'host': h, 'chars': 0, 'lang': None, 'facts': 0, 'reach': False}
                continue
            open(p, 'w', encoding='utf-8').write(txt or '')
            open(lp, 'w').write(lang or 'en')
            time.sleep(0.4)
        text = open(p, encoding='utf-8').read()
        lang = open(lp).read().strip() if os.path.exists(lp) else 'en'
        facts = [s for s in sentences(text) if KEY.search(s)] if lang == 'en' else re.findall(r'\d{3,4}', text)
        rep[w['id']] = {'host': h, 'chars': len(text), 'lang': lang, 'facts': len(facts), 'reach': True, 'taste': w.get('taste') or 0}
        if i % 100 == 0:
            json.dump(rep, open(rep_p, 'w')); print(i, w['id'], h, len(text), flush=True)
    json.dump(rep, open(rep_p, 'w'))
    from collections import defaultdict
    t = defaultdict(lambda: [0, 0, 0, 0])
    for r in rep.values():
        x = t[r['host']]; x[0] += 1
        if r.get('reach'): x[1] += 1
        if r.get('chars', 0) >= 150: x[2] += 1
        if r.get('chars', 0) >= 150 and r.get('facts', 0) and r.get('lang') == 'en': x[3] += 1
    print(f"{'host':40} works reached text>=150 english-with-facts")
    for hst, x in sorted(t.items(), key=lambda kv: -kv[1][0]):
        print(f'{hst:40} {x[0]:5} {x[1]:5} {x[2]:5} {x[3]:5}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
