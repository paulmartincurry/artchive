"""Build one static page per work in w/<slug>.html, plus sitemap.xml and robots.txt.

Run from the repo root after any change to data/works.js (it also stamps
the data file's version into index.html, so browsers never pair new code with a cached library):
    python3 tools/build_pages.py

Each work gets a stable `slug` stored back into data/works.js (never changed once set,
so shared links keep working). The page shows the image, the museum label and the note
for art; the pull quote, credit and note for writing. It never shows a full text, so
writing still in copyright stays at the one-line quote. Each page links into the app
at index.html#w/<id>, which opens the work.

A page is also a front door (25 Nov 2026): most strangers arrive on one from a search
engine or a shared link, so under the work it shows More like this (data/similar.json),
more by the same maker, the wordmark and a search box that lead onto the wall, and the
full-size file for art. Every neighbour is a plain link to that work's own page, so the
pages link to each other and a crawler can walk the whole collection.
"""
import html, json, os, re, unicodedata
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://openartchive.com/'
# GitHub Pages still serves the files (openartchive.com is a Vercel project that rewrites to it, 19 Dec 2026); a visitor who lands on github.io is sent on.
MOVE = '<script>if(location.hostname.endsWith("github.io"))location.replace("https://openartchive.com"+location.pathname.replace(/^\\/artchive/,"")+location.search+location.hash)</script>'
DATA = os.path.join(ROOT, 'data', 'works.js')
# data/works.js is not in git (too big for one file): it is joined from data/works/*.jsonl after a clone
# and split back into them at the end of every build, so the parts are what gets committed.
import subprocess, sys
if not os.path.exists(DATA): subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'works_join.py')], check=True)

def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'\(.*?\)', '', s.lower())
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return '-'.join(s.split('-')[:10])

def snippet(s, n=160):
    """A search snippet (19 Dec 2026, SEO pass): whole sentences up to about 160 characters, which is what Google shows;
    a first sentence longer than that is cut at a word with an ellipsis. Never cut mid-word."""
    s = ' '.join((s or '').split())
    if len(s) <= n:
        return s
    out = ''
    for sent in re.split(r'(?<=[.!?…])\s+(?=[A-Z0-9“"‘(])', s):
        if len((out + ' ' + sent).strip()) > n:
            break
        out = (out + ' ' + sent).strip()
    if out:
        return out
    return s[:n - 1].rsplit(' ', 1)[0].rstrip(',;:—–- ') + '…'

def esc(s):
    return html.escape(s or '', quote=True)

def thumb(w):
    """A small picture for a row of neighbours: each holder's own 400 px size where it serves one (checked 25 Nov 2026)."""
    if w.get('thumbUrl'):
        return w['thumbUrl']                                                              # RISD: the small file has its own address
    u = w.get('imageUrl') or ''
    if not u.startswith('http'):
        return '../' + u if u else ''
    u = re.sub(r'/\d+,/0/default\.jpg$', '/400,/0/default.jpg', u)                      # IIIF: NGA, Chicago, Getty, Rijksmuseum, SMK, LoC, Wellcome, NYPL
    u = u.replace('/media-assets/1/jpg/1000/', '/media-assets/1/jpg/500/') if 'kokoelma.kansallisgalleria.fi' in u else u   # Finnish National Gallery
    u = re.sub(r'([?&]max=)\d+', r'\g<1>400', u)                                      # Smithsonian
    u = re.sub(r'(upload\.wikimedia\.org/.*/thumb/.*/(?:lossy-page1-)?)\d+px-', r'\g<1>330px-', u)    # Commons serves only its standard widths
    return u

NO_MAKER = re.compile(r'^(?:Maker unknown|Anonymous|Unknown|Traditional|Various)\b', re.I)

def quoted(t):
    """A line in quotation marks. One that already opens or closes on a mark of its own keeps it, and only a missing
    partner is added (window.pvQuote in index.html does the same)."""
    a, b = t[:1] in '"“”', t[-1:] in '"”“'
    if not t or not (a or b):
        return f'“{t}”'
    straight, d = t.count('"') % 2, t.count('“') - t.count('”')
    if a and not b and (straight or d > 0):
        return t + ('"' if straight else '”')
    if b and not a and (straight or d < 0):
        return ('"' if straight else '“') + t
    return t

def neighbour(o, same_maker=False):
    """One neighbour as a link to its own page: a picture for art, the start of the pull quote for writing
    (credited to its writer, or to its title when the whole row is one writer)."""
    alt = esc(' by '.join(x for x in [o.get('title'), o.get('artist')] if x))
    if o.get('itemType') == 'literature':
        hook = ' '.join((o.get('hook') or '').split())
        cut = hook if len(hook) <= 90 else hook[:90].rsplit(' ', 1)[0] + '…'
        return f'<a class="ln" href="{o["slug"]}.html"><span>{esc(quoted(cut))}</span> <em>{esc((o.get("title") if same_maker else o.get("artist")) or "")}</em></a>'
    try:
        ar = min(2.2, max(0.5, float(o.get('ar') or 1)))
    except (TypeError, ValueError):
        ar = 1
    return f'<a href="{o["slug"]}.html" title="{alt}"><img loading="lazy" decoding="async" src="{esc(thumb(o))}" alt="{alt}" style="width:{round(112 * ar)}px"></a>'

TEXT_SOURCES = [
    ('gutenberg.', 'Project Gutenberg'), ('archive.org', 'Internet Archive'), ('poetryintranslation.com', 'Poetry in Translation'),
    ('wikisource.org', 'Wikisource'), ('wikipedia.org', 'Wikipedia'), ('presidency.ucsb.edu', 'The American Presidency Project'),
    ('loc.gov', 'Library of Congress'), ('clearquran.com', 'The Clear Quran'), ('dhammatalks.org', 'dhammatalks.org'),
    ('law.cornell.edu', 'Legal Information Institute, Cornell'), ('poetryfoundation.org', 'Poetry Foundation'),
    ('standardebooks.org', 'Standard Ebooks'), ('gospels.net', 'gospels.net'), ('poetrydb.org', 'PoetryDB'),
    ('nasa.gov', 'NASA'), ('sefaria.org', 'Sefaria'), ('archives.gov', 'National Archives'), ('govinfo.gov', 'GovInfo'),
    ('accesstoinsight.org', 'Access to Insight')]


def text_source(url):
    host = re.sub(r'^www\.', '', (re.match(r'https?://([^/]+)', url or '') or [None, ''])[1])
    for k, name in TEXT_SOURCES:
        if k in host:
            return name
    return host


def main():
    # picture search reads the picture fingerprints from data/ (2 Dec 2026); keep them in step with the cache
    import shutil
    cache = os.path.join(ROOT, 'tools', 'search', 'cache')
    for src, dst in (('clip.bin', 'pic.bin'), ('clip_ids.json', 'pic_ids.json')):
        if os.path.exists(os.path.join(cache, src)):
            shutil.copyfile(os.path.join(cache, src), os.path.join(ROOT, 'data', dst))
    raw = open(DATA, encoding='utf-8').read()
    a, b = raw.index('['), raw.rindex(']') + 1
    works = json.loads(raw[a:b])

    used = {w['slug'] for w in works if w.get('slug')}
    for w in works:
        if w.get('slug'):
            continue
        base = slugify(w['title']) or w['id'].lower()
        maker = slugify(re.split(r'[;,(]', w.get('artist') or '')[0])
        cand = base if base not in used else f'{base}-{maker}' if maker else base
        n = 2
        while cand in used:
            cand = f'{base}-{n}'; n += 1
        w['slug'] = cand
        used.add(cand)

    # Writing has no holder. Every piece used to carry the placeholder "Pocket Poets Canon", which read as a fake
    # provenance (persona test, 11 Dec 2026). The slot now names where the text was taken from, by its source address.
    for w in works:
        if w.get('itemType') == 'literature' and w.get('museum') in (None, '', 'Pocket Poets Canon'):
            w['museum'] = text_source(w.get('sourceUrl'))

    open(DATA, 'w', encoding='utf-8').write(raw[:a] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + raw[b:])

    # Holders by their short name wherever a visitor sees one (brand book, Paul's pick, 19 Dec 2026). works.js keeps
    # the full name with its city; tools/design/holders.py holds the list. Applied after the master is saved.
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'design'))
    from holders import short as holder_short
    for w in works:
        if w.get('museum') and w.get('itemType') != 'literature':
            w['museum'] = holder_short(w['museum'])

    by_id = {w['id']: w for w in works}
    # Movement pages (19 Dec 2026): picked before the work pages so a work's movement line can link to its page
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'design'))
    import movement_pages
    MV = movement_pages.pick(works)
    near = {}
    try:
        sim = json.load(open(os.path.join(ROOT, 'data', 'similar.json'), encoding='utf-8'))
        near = {i: [sim['ids'][k] for k in nb] for i, nb in zip(sim['ids'], sim['nb'])}
    except (OSError, ValueError, KeyError, IndexError):
        pass
    by_maker = {}
    for w in works:
        m = w.get('artist') or ''
        if m and not NO_MAKER.match(m):
            by_maker.setdefault((m, w.get('itemType') == 'literature'), []).append(w)
    for v in by_maker.values():
        v.sort(key=lambda o: -float(o.get('fame') or o.get('taste') or o.get('iconicScore') or 0))

    out = os.path.join(ROOT, 'w')
    os.makedirs(out, exist_ok=True)
    keep = set()
    for w in works:
        is_lit = w.get('itemType') == 'literature'
        title, maker = w.get('title') or '', w.get('artist') or ''
        note = w.get('note') or ''
        hook = (w.get('hook') or '').strip()
        label = [x for x in [maker, w.get('dateLabel'), None if is_lit else w.get('medium'), None if is_lit else w.get('dimensions'), None if is_lit else w.get('movement'), None if is_lit else w.get('museum')] if x]
        desc = (hook.replace('\n', ' / ') if is_lit else note) or ', '.join(label)
        if len(desc) < 90:
            # A thin note or a short line makes a poor search snippet: add who, when and where.
            tail = ', '.join(x for x in ([title] if is_lit else []) + [maker, w.get('dateLabel'), None if is_lit else w.get('museum')] if x and x.lower() not in desc.lower())
            if tail:
                desc = (desc.rstrip('.') + ('' if desc.rstrip()[-1:] in '!?' else '.') + f' {tail}.') if desc else tail
        desc = snippet(desc)
        img = '' if is_lit else (w.get('imageUrl') or '')
        page_img = img if img.startswith('http') else ('../' + img if img else '')
        if img and not img.startswith('http'):
            img = SITE + img
        app = f'../index.html#w/{w["id"]}'
        credit = ''
        if is_lit:
            bits = [w.get('translator') and f'Translated by {w["translator"]}', w.get('license')]
            credit = ' · '.join(x for x in bits if x)
        pc = f'Photo: {w["photoCredit"]}' if w.get('photoCredit') else ''
        if is_lit:
            rights = ''
        elif w.get('fairUse'):
            rights = ' · '.join(x for x in [w.get('rights') or 'In copyright. Look and learn: shown for study, not for download.', pc] if x)
        elif w.get('rightsTier') == 'free':
            rights = f'Free to use with credit. {pc}' if pc else 'Free to use'
            if w.get('euFree'):  # public domain in the US only (rights check, 17 Dec 2026)
                rights = (f'Free to use in the US, with credit. {pc}' if pc else 'Free to use in the US') + f'. In Europe, free from {w["euFree"]}'
        else:
            rights = ''
        body = []
        if img:
            try:
                har = min(4.0, max(0.25, float(w.get('ar') or 0)))
            except (TypeError, ValueError):
                har = 0
            hsz = f' width="960" height="{round(960 / har)}"' if har else ''   # reserves the picture's shape before it loads (no layout jump)
            body.append(f'<a href="{app}"><img class="hero" src="{esc(page_img)}" alt="{esc(title)} by {esc(maker)}"{hsz} fetchpriority="high"></a>')
        if is_lit and hook:
            body.append('<blockquote>' + '<br>'.join(esc(l) for l in hook.split('\n')) + '</blockquote>')
        body.append(f'<h1>{esc(title)}</h1>')
        mvs = '' if is_lit else (w.get('movement') or '')
        lab_html = ' · '.join(
            ' · '.join(f'<a href="../index.html?q={quote(m)}">{esc(m)}</a>' if m in MV else esc(m) for m in mvs.split(' · ')) if (x == mvs and mvs) else esc(x)
            for x in label)
        body.append(f'<p class="label">{lab_html}</p>')
        if credit:
            body.append(f'<p class="label">{esc(credit)}</p>')
        if rights:
            body.append(f'<p class="label">{esc(rights)}</p>')
        if note:
            body.append(f'<p class="note">{esc(note)}</p>')
        full = '' if is_lit or w.get('rightsTier') != 'free' else (w.get('highResUrl') or w.get('imageUrl') or '')
        if full and not full.startswith('http'):
            full = '../' + full
        src = w.get('sourceUrl') or ''
        src = src if src.startswith('http') else ''
        body.append(f'<p class="go"><a href="{app}">Open in The Open Artchive</a>' + (f'<a href="{esc(full)}" target="_blank" rel="noopener">Full-size file ↗</a>' if full else '')
                    + (f'<a href="{esc(src)}" target="_blank" rel="noopener">{"Source text" if is_lit else "Source record"} ↗</a>' if src else '') + '</p>')
        # The front door: neighbours, the maker's other work, and the way onto the wall.
        like = [by_id[i] for i in near.get(w['id'], []) if i in by_id and by_id[i].get('slug')][:4 if is_lit else 6]
        row = 'lines' if is_lit else 'row'
        if like:
            body.append(f'<section><h2>More like this</h2><div class="{row}">' + ''.join(neighbour(o) for o in like) + '</div></section>')
        mine_all = [o for o in by_maker.get((maker, is_lit), []) if o is not w]
        shown = {o['id'] for o in like}
        mine = [o for o in mine_all if o['id'] not in shown and o.get('slug')][:4 if is_lit else 6]
        if mine:
            more = f'<a class="all" href="../index.html?q={quote(maker)}">All {len(mine_all) + 1} on the wall</a>' if len(mine_all) > len(mine) else ''
            body.append(f'<section><h2>More by {esc(maker)}</h2><div class="{row}">' + ''.join(neighbour(o, True) for o in mine) + f'</div>{more}</section>')
        # Structured data for search engines and assistants (17 Dec 2026): only what the page itself shows.
        named = maker and not re.match(r'(?i)(maker|artist) unknown|anonymous|traditional', maker)
        if is_lit:
            ld = {'@context': 'https://schema.org', '@type': 'Quotation', 'name': title, 'text': hook or None,
                  'creator': {'@type': 'Person', 'name': maker} if named else None,
                  'translator': {'@type': 'Person', 'name': w['translator']} if w.get('translator') else None,
                  'isBasedOn': src or None}
        else:
            ld = {'@context': 'https://schema.org', '@type': 'VisualArtwork', 'name': title,
                  'creator': {'@type': 'Person', 'name': maker} if named else None,
                  'artMedium': w.get('medium') or None, 'image': img or None,
                  'isAccessibleForFree': True if w.get('rightsTier') == 'free' else None,
                  # the holder's record (or the Commons or Wikipedia page) for this very object; film frames point at the whole film, so not those
                  'sameAs': src if src and 'archive.org' not in src else None}
            if img and w.get('rightsTier') == 'free':
                # Google Images' licence details (image license metadata): the rights page says what anyone may do with it
                ld['image'] = {'@type': 'ImageObject', 'contentUrl': img, 'license': f'{SITE}rights.html', 'acquireLicensePage': f'{SITE}rights.html',
                               # the photo credit, else the holder, else the maker (Search Console flagged pages with none, 21 Dec 2026)
                               'creditText': w.get('photoCredit') or w.get('museum') or (maker if named else None),
                               # Search Console asked for these (20 Dec 2026): the maker (or the holder when no maker is named)
                               # and the rights line the page itself shows
                               'creator': {'@type': 'Person', 'name': maker} if named else ({'@type': 'Organization', 'name': w['museum']} if w.get('museum') else None),
                               'copyrightNotice': rights or None}
                ld['image'] = {k: v for k, v in ld['image'].items() if v}
        ld.update({'dateCreated': str(w.get('dateLabel') or '') or None, 'description': note or None,
                   'url': f'{SITE}w/{w["slug"]}.html',
                   'isPartOf': {'@type': 'WebSite', 'name': 'The Open Artchive', 'url': SITE}})
        ld_json = json.dumps({k: v for k, v in ld.items() if v is not None}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{MOVE}
<script type="application/ld+json">{ld_json}</script>
<script>var b=location.search.match(/[?&]b=([^&#]+)/);if(b)location.replace('../index.html#b='+b[1])</script>
<link rel="icon" href="{SITE}favicon.svg" type="image/svg+xml"><link rel="icon" href="{SITE}favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{SITE}apple-touch-icon.png">
<title>{esc(title)} — {esc(maker)} · The Open Artchive</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}w/{w["slug"]}.html">
<meta property="og:title" content="{esc(title)} — {esc(maker)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{SITE}w/{w["slug"]}.html">
<meta property="og:site_name" content="The Open Artchive">
{f'<meta property="og:image" content="{esc(img)}"><meta property="og:image:alt" content="{esc(title)}, {esc(maker)}">' if img else f'<meta property="og:image" content="{SITE}images/og-artchive.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="The Open Artchive">'}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)} — {esc(maker)}"><meta name="twitter:description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Instrument+Sans:wght@400..500&family=Cormorant+Garamond:wght@500&family=Inter:wght@400&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#0b0b0c;color:#eceae4;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-weight:400;font-size:.9375rem;line-height:1.55}}
header,main,footer{{max-width:760px;margin:0 auto;padding-left:22px;padding-right:22px}}
header{{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-top:22px;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif}}
.wm{{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;font-size:1rem;letter-spacing:.3em;text-transform:uppercase;text-decoration:none;white-space:nowrap}}
header input{{width:170px;max-width:42vw;background:none;border:0;border-bottom:1px solid #3a3936;color:#eceae4;font:inherit;font-size:.8125rem;padding:6px 2px;border-radius:0;outline:0}}
header input:focus{{border-bottom-color:#eceae4}}
header input::placeholder{{color:#9e9a92}}
main{{padding-top:34px;padding-bottom:20px}}
.hero{{display:block;max-width:100%;height:auto;max-height:78vh;object-fit:contain;margin:0 auto 28px;{"max-width:" + str(int(w["imageW"] * 1.5)) + "px;" if w.get("fairUse") and w.get("imageW") else ""}}}
blockquote{{margin:0 0 28px;font-family:'Instrument Serif','Cormorant Garamond',Georgia,serif;font-style:italic;font-size:2rem;line-height:1.28}}
h1{{font-family:'Instrument Serif','Cormorant Garamond',Georgia,serif;font-weight:400;font-size:2.125rem;line-height:1.15;margin:0 0 8px}}
.label{{font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.8125rem;color:#9e9a92;margin:0 0 4px}}
.label a{{color:#a29e96;text-decoration-color:#3a3936}}
.note{{margin:22px 0 0;color:#cfccc5}}
.go{{margin-top:30px;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.8125rem}}
.go a{{margin-right:22px}}
a{{color:#eceae4}}
section{{margin-top:46px;padding-top:22px;border-top:1px solid #232220}}
h2{{font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-weight:500;font-size:.6875rem;letter-spacing:.06em;text-transform:uppercase;color:#9e9a92;margin:0 0 16px}}
.row{{display:flex;flex-wrap:wrap;gap:10px}}
.row a{{display:block;line-height:0;background:#141416}}
.row img{{display:block;height:112px;object-fit:cover;opacity:.92;font-size:0;color:transparent}}
@media(hover:hover){{.row a:hover img{{opacity:1}}}}
.lines a{{display:block;text-decoration:none;margin:0 0 14px;font-family:'Instrument Serif','Cormorant Garamond',Georgia,serif;font-style:italic;font-size:1.375rem;line-height:1.4}}
.lines em{{display:block;margin-top:3px;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-style:normal;font-size:.8125rem;color:#9e9a92}}
.all{{display:inline-block;margin-top:16px;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.8125rem;color:#9e9a92}}
footer{{margin-top:54px;padding-top:22px;padding-bottom:64px;border-top:1px solid #232220;font-family:'Instrument Sans',Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.8125rem;color:#9e9a92}}
footer a{{margin-left:10px}}
</style></head>
<body>
<header><a class="wm" href="../index.html">The Open Artchive</a><form action="../index.html" method="get" role="search"><input type="search" name="q" placeholder="Search" aria-label="Search The Open Artchive" autocomplete="off"></form></header>
<main>
{chr(10).join(body)}
</main>
<footer>Iconic art and short, powerful writing for creative people.<a href="../index.html">See the wall</a></footer>
<script>document.querySelectorAll('.row img').forEach(function(i){{function h(){{i.parentNode.style.display='none'}}i.addEventListener('error',h);if(i.complete&&!i.naturalWidth&&i.currentSrc)h()}})</script>
<script src="../site-config.js" defer></script>
</body></html>
'''
        fn = f'{w["slug"]}.html'
        keep.add(fn)
        p = os.path.join(out, fn)
        if not os.path.exists(p) or open(p, encoding='utf-8').read() != page:
            open(p, 'w', encoding='utf-8').write(page)
    for fn in os.listdir(out):
        if fn.endswith('.html') and fn not in keep:
            os.remove(os.path.join(out, fn))
    mv_urls, mv_json = movement_pages.write(MV, ROOT, SITE, MOVE, thumb, esc)
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'search'))
    import llms
    llms.write(ROOT, SITE, works, MV, movement_pages.span)

    # The site loads a slim copy of the library (data/site.js); data/works.js stays the full master record
    # with provenance fields the app never reads (auditNote unless it is shown, noteSource, craftSpec, etc.).
    DOWN_HOSTS = ('iiifod.npm.gov.tw',)
    NOCORS_HOSTS = ('//art.thewalters.org/', '//img.webumenia.sk/', '//iip.smk.dk/', '//api.smk.dk/', '//iiifod.npm.gov.tw/',
                    '//images.nypl.org/', '//archive.org/')   # the same list as OURS in index.html's pvCors
    try: COPIES = json.load(open(os.path.join(ROOT, 'data', 'copies.json')))
    except FileNotFoundError: COPIES = {}
    DROP = {'noteSource', 'rawImageUrl', 'rawHighResUrl', 'crop', 'isSeed', 'noteRev', 'olderAuditNote', 'mediumUnchecked', 'license', 'craftSpec', 'grow',
            'seeText', 'seeObjs', 'colorFamilyOld', 'paletteOld', 'wikiWork', 'holderImageUrl', 'holderHighResUrl', 'holderThumbUrl'}  # seeText ships separately in data/see.json, loaded after the wall
    DETAIL = ('note', 'searchTags', 'slug', 'sourceUrl', 'dimensions', 'highResUrl', 'colourStrength', 'rights', 'photoCredit',
              'translator', 'originalScript', 'scriptName', 'auditNote', 'olderSourceUrl', 'olderTranslator', 'hookOld', 'movement', 'pdHook', 'pdWr')
    detail = {}
    slim = []
    texts = {}   # full texts ship in data/texts.json, loaded just after the wall appears (speed pass, 21 Nov 2026)
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'design'))
    from shelves import shelves as design_shelves   # shelves for design work (19 Dec 2026): the Medium panel's second row
    # Front of house, picked by the build (20 Dec 2026, Paul: nothing should wait on his picks and go stale): every round's
    # best few, new rounds at twice the chance, the best-known art and lines. The page deals a third of each first-screen
    # pile from these (field foh, 'pile|round|weight'); Paul's hand-picked POOL in index.html is the rest. tools/wall/front.py.
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'wall'))
    from front import pool as foh_pool, hand_ids as foh_hand
    FOH = foh_pool(works, foh_hand(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()))
    for w in works:
        r = {k: v for k, v in w.items() if k not in DROP and k != 'designShelf'}
        # Pictures we host ourselves live in the R2 bucket at files.openartchive.com/images/ (20 Dec 2026; they left the
        # repo to bring the published site under GitHub Pages' 1 GB). works.js carries that address, so nothing to map.
        ds = design_shelves(w)
        if ds: r['dshelf'] = ds
        # Our own copy (20 Dec 2026): works on holders the rooms can't redraw are read from the R2 screen copy
        # (pvCors in index.html). data/copies.json is written by tools/r2/mirror.py manifest.
        if 's' in COPIES.get(w['id'], '') and any(h in (r.get('imageUrl') or '') for h in NOCORS_HOSTS):
            r['cp'] = 1
        if w['id'] in FOH: r['foh'] = FOH[w['id']]
        # Image hosts that are down for visitors (checked in a real browser): their works start hidden, as if
        # the picture had failed, so the wall does not wait on them. Take a host off the list when it answers.
        # iiifod.npm.gov.tw (National Palace Museum, Taipei): every image timed out from Paul's Chrome, 7 Dec 2026.
        # sammlung.belvedere.at: its files open on their own but refuse to load inside another site (Paul's Chrome, 7 Dec 2026).
        if any(h in (r.get('imageUrl') or '') for h in DOWN_HOSTS):
            r['_broken'] = True
        if r.get('itemType') == 'literature' and (r.get('fullText') or r.get('olderText')):
            texts[r['id']] = [r.pop('fullText', '') or ''] + ([r.pop('olderText')] if r.get('olderText') else [])
        if r.get('auditNote') and r.get('audit') not in ('attribution', 'unconfirmed'):
            del r['auditNote']
        if r.get('itemType') == 'literature':
            # Fields the app rebuilds on load (index.html, just after SEED_WORKS): drop them only when equal.
            derived = {'quote': r.get('hook'), 'quoteAuthor': f"{r.get('artist')} — {r.get('title')} ({r.get('dateLabel')})",
                       'highResUrl': r.get('sourceUrl', ''), 'excerpt': r.get('hook') or '',
                       'pocketNo': f"POCKET POETS · NO. {int(r['id'][4:])}" if re.fullmatch(r'LIT-\d+', r['id']) else None}
            for k, v in derived.items():
                if k in r and v is not None and r[k] == v:
                    del r[k]
        # Fields only the open work, search or the colour names read go to data/detail.json, fetched right after
        # the wall is up (split load, 30 Nov 2026). The wall keeps the first two palette colours.
        d = {k: r.pop(k) for k in DETAIL if k in r}
        # writing under a non-commercial licence: the open work says so where a poster could be sold (10 Dec 2026)
        if re.search(r'non-?commercial|BY-NC|not to be made part of commerce|Project Gutenberg under its licence', str(w.get('license') or ''), re.I):
            d['nc'] = 1
        # Rights key for writing (rights pass, 10 Dec 2026): what a reader may do with the words, said plainly.
        if w.get('itemType') == 'literature':
            lic = str(w.get('license') or '')
            if re.search(r'public domain in the United States', lic, re.I): d['wr'] = 'us'
            elif w.get('audit') == 'quoted': d['wr'] = 'q'
            elif d.get('nc'): d['wr'] = 'nc'
            elif re.search(r'NoDerivatives|BY-ND', lic): d['wr'] = 'nd'
            elif re.search(r'CC BY|Creative Commons Attribution', lic): d['wr'] = 'by'
            # public-domain swap (12 Dec 2026): where the line it swaps in came from
            if w.get('pdHook'): d['pdSrc'] = text_source(w.get('olderSourceUrl'))
        pal = r.get('palette')
        if isinstance(pal, list) and len(pal) > 2:
            d['palette'] = pal; r['palette'] = pal[:2]
        if d: detail[r['id']] = d
        slim.append(r)
    # Column-major (30 Nov 2026): one array per field, rebuilt into objects by a few lines of JS on load.
    # About a quarter smaller gzipped than an array of objects; a missing field is null in its column and skipped.
    keys = []
    for r in slim:
        for k in r:
            if k not in keys: keys.append(k)
    cols = {k: [r.get(k) for r in slim] for k in keys}
    site_js = ('window.SEED_WORKS=(function(c){var ks=Object.keys(c),n=c[ks[0]].length,o=new Array(n);'
               'for(var i=0;i<n;i++){var w={};for(var j=0;j<ks.length;j++){var v=c[ks[j]][i];if(v!==null)w[ks[j]]=v;}o[i]=w;}return o;})('
               + json.dumps(cols, ensure_ascii=False, separators=(',', ':')) + ');\n')
    # Wall first (3 Dec 2026): the page boots on data/wall.js, the works the wall is most likely to show first
    # (Paul's front-of-house pool, the art the shuffle weights highest, the best-known lines), and fetches
    # data/rest.js right after; index.html merges it in behind what is on screen. A #w/, #b= or ?q= arrival loads
    # both before the app starts, as before. data/site.js stays the whole library in one file for the tools.
    ih0 = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    pm = re.search(r'const POOL = \{(.*?)\n\s*\};', ih0, re.S)
    front = set(re.findall(r"'((?:VAULT|LIT)-\d+)'", pm.group(1))) if pm else set()
    def wgt(r):
        if r.get('itemType') == 'literature': return 0.5 + (r.get('fame') or 0) / 50
        t = r.get('taste'); t = 40 if t is None else t
        return 0.3 + (t / 25) ** 2
    WALL_ART, WALL_LIT = 1200, 300
    arts = sorted((r for r in slim if r.get('itemType') != 'literature' and r['id'] not in front), key=wgt, reverse=True)
    lits = sorted((r for r in slim if r.get('itemType') == 'literature' and r['id'] not in front), key=wgt, reverse=True)
    # The build's front-of-house picks ride in wall.js too; each one not already in the weighted top takes the place of the
    # lowest there, so wall.js holds as many works as before.
    def top(rows, n):
        mine = [r['id'] for r in rows if r['id'] in FOH]
        rest_ = [r['id'] for r in rows if r['id'] not in FOH]
        return set(mine) | set(rest_[:max(0, n - len(mine))])
    first = front | top(arts, WALL_ART) | top(lits, WALL_LIT)
    def colsof(rows):
        ks = []
        for r in rows:
            for k in r:
                if k not in ks: ks.append(k)
        return json.dumps({k: [r.get(k) for r in rows] for k in ks}, ensure_ascii=False, separators=(',', ':'))
    DEC = ('window.__pvCols=function(c){var ks=Object.keys(c),n=c[ks[0]].length,o=new Array(n);'
           'for(var i=0;i<n;i++){var w={};for(var j=0;j<ks.length;j++){var v=c[ks[j]][i];if(v!==null)w[ks[j]]=v;}o[i]=w;}return o;};\n')
    wall_js = DEC + 'window.SEED_WORKS=window.__pvCols(' + colsof([r for r in slim if r['id'] in first]) + ');\n'
    rest_js = ('(function(a){if(window.__pvAddRest)window.__pvAddRest(a);else window.__REST=a;})(window.__pvCols('
               + colsof([r for r in slim if r['id'] not in first]) + '));\n')
    for fn, body in (('wall.js', wall_js), ('rest.js', rest_js)):
        fp = os.path.join(ROOT, 'data', fn)
        if not os.path.exists(fp) or open(fp, encoding='utf-8').read() != body:
            open(fp, 'w', encoding='utf-8').write(body)
    texts_json = json.dumps(texts, ensure_ascii=False, separators=(',', ':'))
    detail_json = json.dumps(detail, ensure_ascii=False, separators=(',', ':'))
    DET = os.path.join(ROOT, 'data', 'detail.json')
    if not os.path.exists(DET) or open(DET, encoding='utf-8').read() != detail_json:
        open(DET, 'w', encoding='utf-8').write(detail_json)
    # The same records in 64 small files (17 Dec 2026): a work opened before detail.json has landed fetches only its
    # own file (about 75 KB gzipped) and shows its note at once. Bucket = the number in the id, mod 64 (pvDetailFor in index.html).
    DDIR = os.path.join(ROOT, 'data', 'd')
    os.makedirs(DDIR, exist_ok=True)
    buckets = [dict() for _ in range(64)]
    for wid, d in detail.items():
        m = re.search(r'(\d+)', wid)
        buckets[(int(m.group(1)) if m else 0) % 64][wid] = d
    for i, b in enumerate(buckets):
        bj = json.dumps(b, ensure_ascii=False, separators=(',', ':'))
        BP = os.path.join(DDIR, '%d.json' % i)
        if not os.path.exists(BP) or open(BP, encoding='utf-8').read() != bj:
            open(BP, 'w', encoding='utf-8').write(bj)
    TEXTS = os.path.join(ROOT, 'data', 'texts.json')
    if not os.path.exists(TEXTS) or open(TEXTS, encoding='utf-8').read() != texts_json:
        open(TEXTS, 'w', encoding='utf-8').write(texts_json)
    SITE_DATA = os.path.join(ROOT, 'data', 'site.js')
    if not os.path.exists(SITE_DATA) or open(SITE_DATA, encoding='utf-8').read() != site_js:
        open(SITE_DATA, 'w', encoding='utf-8').write(site_js)
    # Stamp the data file's version into index.html so a push never runs fresh code on a cached library.
    import hashlib
    # data/placards.json is fetched with the same stamp, so a change to it changes the stamp too
    PLAC = os.path.join(ROOT, 'data', 'placards.json')
    plac = open(PLAC, encoding='utf-8').read() if os.path.exists(PLAC) else ''
    DIP = os.path.join(ROOT, 'data', 'diptych.json')   # the diptych's pair lists (tools/pairs/build_diptych.py) share the stamp
    dip = hashlib.sha1(open(DIP, 'rb').read()).hexdigest() if os.path.exists(DIP) else ''
    CUTJ = os.path.join(ROOT, 'data', 'cuts.json')   # the Cutting table's cutouts (tools/cutouts/build_cuts.py) share the stamp
    cutj = hashlib.sha1(open(CUTJ, 'rb').read()).hexdigest() if os.path.exists(CUTJ) else ''
    ver = hashlib.sha1((site_js + texts_json + detail_json + plac + wall_js + rest_js + dip + cutj + mv_json).encode('utf-8')).hexdigest()[:10]
    ip = os.path.join(ROOT, 'index.html')
    ih = open(ip, encoding='utf-8').read()
    ih2 = re.sub(r'<script src="data/(?:works|site|wall)\.js(\?v=[0-9a-f]+)?"></script>', f'<script src="data/wall.js?v={ver}"></script>', ih)
    ih2 = re.sub(r"data/wall\.js\?v=[0-9a-f]+(?=')", f'data/wall.js?v={ver}', ih2)   # the written tag (20 Dec 2026, bandwidth)
    # The tool rooms load on demand from js/*.js (window.pvLoad in pvDoors); their own stamp, so a code change there reaches returning visitors.
    import glob
    jsv = hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(os.path.join(ROOT, 'js', '*.js'))))).hexdigest()[:10]
    ih2 = re.sub(r'(<script id="pvDoors" data-jsv=")[^"]*(")', lambda m: m.group(1) + jsv + m.group(2), ih2)
    if ih2 != ih:
        open(ip, 'w', encoding='utf-8').write(ih2)

    # Each art page lists its picture too (image sitemap, 19 Dec 2026): most pictures live on the holders' servers,
    # and this is how Google Images ties them to our page.
    def pic(w):
        u = '' if w.get('itemType') == 'literature' else (w.get('imageUrl') or '')
        u = u if u.startswith('http') else (SITE + u if u else '')
        return f'<image:image><image:loc>{html.escape(u, quote=False)}</image:loc></image:image>' if u else ''
    rows = [(SITE, ''), (f'{SITE}rights.html', '')] + [(u, '') for u in mv_urls] + [(f'{SITE}w/{w["slug"]}.html', pic(w)) for w in works]
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + ''.join(f'<url><loc>{u}</loc>{im}</url>\n' for u, im in rows) + '</urlset>\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
    print(len(works), 'pages')

if __name__ == '__main__':
    main()
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'works_split.py')], check=True)
