"""Movement pages (19 Dec 2026, Paul picked "all three" from the designer mocks).

A door for people who start from design and art history: movements.html lists every movement with a dozen works or
more, grouped, and m/<slug>.html shows one movement's works, its years, its makers and its colours. The site
calls them movements, never schools (Paul read "school" as a building). Everything on these pages comes from the
works' own records: the years are the middle 80% of its dated works, the colours are drawn from its best-known
pictures' measured palettes, and "Around the same time" lists movements in the same group whose years overlap. No
written description: nothing here is authored, so nothing can be a wrong fact.

build_pages calls pick() before it writes the work pages (so a work's movement line can link to its page) and
write() after. data/movements.json carries the same facts for the in-app header on a movement search.

People never see these pages (Paul, 19 Dec 2026: "a weird fake version of the wall"): a script at the top sends a
browser to the wall with the movement searched. The HTML stays whole for crawlers that read without running scripts
(most AI search crawlers); Google runs the script and will likely treat the page as a redirect to the wall."""
import json, os, re, unicodedata
from collections import Counter

MIN_WORKS = 12
NO_MAKER = re.compile(r'^(?:Maker unknown|Anonymous|Unknown|Traditional|Various|Attributed|Workshop|Circle|Follower|After)\b', re.I)
# design and illustration: the movements a designer reaches for first, whatever medium their works are in
DESIGN = {'Arts and Crafts movement', 'Aestheticism', 'Art Nouveau', 'Vienna Secession', 'Jugendstil', 'Wiener Werkstätte', 'Art Deco',
          'Bauhaus', 'Golden Age of Illustration', 'Plakatstil', 'Constructivism', 'De Stijl', 'Glasgow Style', 'Photochrom',
          'Beggarstaffs', 'Aesthetic Movement', 'Russian avant-garde', 'Suprematism', 'Futurism', 'Vorticism', 'Shin-hanga',
          'Federal Art Project', 'WPA Federal Art Project', 'Sōsaku-hanga', 'Nabis', 'Kelmscott Press', 'Private press movement'}
ASIA = {'East Asia', 'South Asia', 'Southeast Asia', 'Central Asia'}
GROUPS = [('design', 'Design and illustration'), ('painting', 'Painting and sculpture'), ('asia', 'Asia'),
          ('world', 'Africa, the Americas and the Middle East'), ('ancient', 'Ancient and medieval'), ('photo', 'Photography')]


def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:70]


def shown(name):
    return re.sub(r' movement$', '', name)


def _hex(c):
    return int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)


def pick(works):
    art = [w for w in works if w.get('itemType') != 'literature']
    by = {}
    for w in art:
        for m in (w.get('movement') or '').split(' · '):
            m = m.strip()
            if m: by.setdefault(m, []).append(w)
    out = {}
    used = set()
    for m, ws in by.items():
        if len(ws) < MIN_WORKS:
            continue
        ws = sorted(ws, key=lambda w: -float(w.get('taste') or w.get('iconicScore') or 0))
        ys = sorted(w['yearNum'] for w in ws if isinstance(w.get('yearNum'), (int, float)))
        y0 = ys[len(ys) // 10] if ys else None
        y1 = ys[-(len(ys) // 10) - 1] if ys else None
        makers = [a for a, _ in Counter(w.get('artist') for w in ws if w.get('artist') and not NO_MAKER.match(w['artist'])).most_common(5)]
        pal = []
        for w in ws[:60]:
            for c in (w.get('palette') or [])[:3]:
                if not re.fullmatch(r'#[0-9A-Fa-f]{6}', c or ''): continue
                if all(sum(abs(a - b) for a, b in zip(_hex(c), _hex(p))) > 90 for p in pal):
                    pal.append(c.upper())
            if len(pal) >= 8: break
        places = Counter(w.get('place') for w in ws)
        meds = Counter(w.get('medGroup') for w in ws)
        top_place = places.most_common(1)[0][0] if places else None
        mid = ys[len(ys) // 2] if ys else 1800
        if m in DESIGN: g = 'design'
        elif meds.most_common(1)[0][0] == 'Photograph': g = 'photo'
        elif mid < 1400: g = 'ancient'
        elif top_place in ASIA: g = 'asia'
        elif top_place not in ('Europe', 'North America', None): g = 'world'
        else: g = 'painting'
        s = slugify(shown(m)) or 'movement'
        while s in used: s += '-2'
        used.add(s)
        out[m] = {'name': m, 'show': shown(m), 'slug': s, 'y0': y0, 'y1': y1, 'n': len(ws), 'makers': makers, 'pal': pal[:8],
                  'group': g, 'works': ws}
    return out


def span(i):
    a, b = i['y0'], i['y1']
    if a is None: return ''
    f = lambda y: f'{-y} BC' if y < 0 else str(y)
    return f(a) if a == b else f'{f(a)}–{f(b)}'


CSS = '''body{margin:0;background:#0b0b0c;color:#eceae4;font-family:Inter,-apple-system,Helvetica,Arial,sans-serif;font-weight:300;line-height:1.6}
header,main,footer{max-width:1180px;margin:0 auto;padding-left:22px;padding-right:22px}
header{display:flex;align-items:center;justify-content:space-between;gap:20px;padding-top:22px;font-family:Inter,-apple-system,Helvetica,Arial,sans-serif}
.wm{font-family:'Cormorant Garamond',Georgia,serif;font-weight:500;font-size:1rem;letter-spacing:.3em;text-transform:uppercase;text-decoration:none;white-space:nowrap}
header input{width:170px;max-width:42vw;background:none;border:0;border-bottom:1px solid #3a3936;color:#eceae4;font:inherit;font-size:.85rem;padding:6px 2px;border-radius:0;outline:0}
header input:focus{border-bottom-color:#eceae4}header input::placeholder{color:#9e9a92}
main{padding-top:40px;padding-bottom:20px}
a{color:#eceae4}
.eb,h2,.tabs a,.facts,.swp,.yr{font-family:Inter,-apple-system,Helvetica,Arial,sans-serif}
.eb{font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;color:#9e9a92;margin:0}
h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:400;font-size:clamp(2.2rem,6vw,3.6rem);line-height:1.05;margin:10px 0 16px}
.facts{font-size:.86rem;color:#a29e96;margin:0 0 6px}
.top{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:28px;padding-bottom:30px;border-bottom:1px solid #232220;margin-bottom:34px}
.sw{display:flex}.sw button{width:38px;height:56px;border:0;padding:0;cursor:pointer}
.swp{font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;color:#9e9a92;margin:0 0 8px}
.swp button{all:unset;cursor:pointer;margin-left:12px;color:#6f6c66}.swp button:hover{color:#eceae4}
.wall{columns:4 220px;column-gap:22px}
.wall a{display:block;break-inside:avoid;margin:0 0 22px;line-height:0;background:#141416}
.wall img{width:100%;display:block;font-size:0;color:transparent}
.go{font-family:Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.85rem;margin:18px 0 0}
.btn{display:inline-block;padding:10px 16px;border:1px solid #eceae4;text-decoration:none;font-size:.7rem;letter-spacing:.16em;text-transform:uppercase}.btn:hover{background:#eceae4;color:#0b0b0c}
section{margin-top:46px;padding-top:22px;border-top:1px solid #232220}
h2{font-weight:400;font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;color:#9e9a92;margin:0 0 18px}
.near a{margin-right:18px;font-size:1.05rem;text-decoration-color:#3a3936}
.tabs{display:flex;flex-wrap:wrap;gap:8px 26px;margin:0 0 34px}
.tabs a{font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:#a29e96;text-decoration:none}
.tabs a:hover{color:#eceae4}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:34px 30px}
.card{text-decoration:none;display:block}
.th{display:flex;gap:3px;height:150px;background:#141416}
.th span{flex:1;background:#141416 center/cover no-repeat}
.nm{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:10px}
.nm b{font-family:'Cormorant Garamond',Georgia,serif;font-weight:400;font-size:1.3rem;line-height:1.2}
.yr{font-size:.68rem;letter-spacing:.1em;color:#9e9a92;white-space:nowrap}
.az{columns:4 200px;column-gap:24px;font-size:.95rem}.az a{display:block;text-decoration:none;margin:0 0 6px;color:#cfccc5}
footer{margin-top:54px;padding-top:22px;padding-bottom:64px;border-top:1px solid #232220;font-family:Inter,-apple-system,Helvetica,Arial,sans-serif;font-size:.82rem;color:#9e9a92}
footer a{margin-left:10px}
.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);background:#1b1b1e;border:1px solid #2c2b29;padding:8px 14px;font:12px Inter,-apple-system,Helvetica,Arial,sans-serif;opacity:0;transition:opacity .2s}
.toast.on{opacity:1}'''

COPY_JS = '''<script>(function(){var t=document.createElement('div');t.className='toast';document.body.appendChild(t);
function say(s){t.textContent=s;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(function(){t.classList.remove('on')},1400)}
function cp(s,m){(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(function(){say(m)},function(){say(s)})}
document.querySelectorAll('[data-hex]').forEach(function(b){b.addEventListener('click',function(){cp(b.dataset.hex,'Copied '+b.dataset.hex)})});
var a=document.querySelector('[data-all]');if(a)a.addEventListener('click',function(){cp(a.dataset.all,'Copied all colours')});
var c=document.querySelector('[data-css]');if(c)c.addEventListener('click',function(){cp(c.dataset.css,'Copied as CSS')});
document.querySelectorAll('img').forEach(function(i){function h(){i.parentNode.style.display='none'}i.addEventListener('error',h);if(i.complete&&!i.naturalWidth&&i.currentSrc)h()});})()</script>'''


def head(title, desc, url, img, site, move, esc, ld=None, go=''):
    og = (f'<meta property="og:image" content="{esc(img)}">' if img else
          f'<meta property="og:image" content="{site}images/og-artchive.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">')
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{move}
{f'<script>location.replace({json.dumps(go)})</script>' if go else ''}
{f'<script type="application/ld+json">{ld}</script>' if ld else ''}
<link rel="icon" href="{site}favicon.svg" type="image/svg+xml"><link rel="icon" href="{site}favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{site}apple-touch-icon.png">
<title>{esc(title)} · The Artchive</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="{url}"><meta property="og:site_name" content="The Artchive">{og}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@300;400&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body>'''


def bar(up):
    return (f'<header><a class="wm" href="{up}index.html">The Artchive</a><form action="{up}index.html" method="get" role="search">'
            '<input type="search" name="q" placeholder="Search" aria-label="Search The Artchive" autocomplete="off"></form></header>')


def foot(up):
    return f'<footer>An archive of art, works, and words.<a href="{up}movements.html">All movements</a><a href="{up}index.html">See the wall</a></footer>'


def write(info, root, site, move, thumb, esc):
    from urllib.parse import quote
    out = os.path.join(root, 'm')
    os.makedirs(out, exist_ok=True)
    keep, urls = set(), [f'{site}movements.html']
    gname = dict(GROUPS)
    order = sorted(info.values(), key=lambda i: (i['y0'] if i['y0'] is not None else 9999))
    for i in order:
        ws = i['works']
        pics = [w for w in ws if w.get('slug') and thumb(w)][:90]
        facts = [x for x in [span(i), f"{i['n']:,} works", ', '.join(i['makers'])] if x]
        near = [j for j in order if j is not i and j['group'] == i['group'] and j['y0'] is not None and i['y0'] is not None
                and j['y0'] <= i['y1'] and j['y1'] >= i['y0']]
        near.sort(key=lambda j: (-min(j['y1'], i['y1']) + max(j['y0'], i['y0']), -j['n']))
        pal = i['pal']
        css = ':root{' + ''.join(f'--{i["slug"]}-{k + 1}:{c};' for k, c in enumerate(pal)) + '}'
        sw = (f'<div><p class="swp">Its colours<button type="button" data-all="{" ".join(pal)}">Copy all</button><button type="button" data-css="{esc(css)}">CSS</button></p>'
              f'<div class="sw">' + ''.join(f'<button type="button" data-hex="{c}" title="{c}" aria-label="Copy {c}" style="background:{c}"></button>' for c in pal) + '</div></div>') if pal else ''
        desc = f"{i['show']}{', ' + span(i) if span(i) else ''}: {i['n']:,} works free to use" + (f", by {', '.join(i['makers'][:3])} and others." if i['makers'] else '.')
        url = f'{site}m/{i["slug"]}.html'
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': i['show'], 'url': url, 'description': desc,
                         'isPartOf': {'@type': 'WebSite', 'name': 'The Artchive', 'url': site}}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        img = thumb(pics[0]).replace('../', site) if pics else ''
        page = head(f"{i['show']} — {gname[i['group']]}", desc, url, img if img.startswith('http') else '', site, move, esc, ld, go='../index.html?q=' + quote(i['name'])) + bar('../') + '<main>' + \
            f'<div class="top"><div><p class="eb">Movement</p><h1>{esc(i["show"])}</h1><p class="facts">{esc(" · ".join(facts))}</p>' + \
            f'<p class="go"><a class="btn" href="../index.html?q={quote(i["name"])}">Open {esc(i["show"])} on the wall</a></p></div>{sw}</div>' + \
            '<div class="wall">' + ''.join(f'<a href="../index.html#w/{o["id"]}" title="{esc(o.get("title") or "")}{", " + esc(o["artist"]) if o.get("artist") else ""}"><img loading="lazy" decoding="async" src="{esc(thumb(o))}" alt="{esc(o.get("title") or "")}"></a>' for o in pics) + '</div>' + \
            (f'<section><h2>Around the same time</h2><p class="near">' + ''.join(f'<a href="{j["slug"]}.html">{esc(j["show"])}</a>' for j in near[:8]) + '</p></section>' if near else '') + \
            '</main>' + foot('../') + COPY_JS + '<script src="../site-config.js" defer></script></body></html>\n'
        fn = f'{i["slug"]}.html'
        keep.add(fn); urls.append(url)
        p = os.path.join(out, fn)
        if not os.path.exists(p) or open(p, encoding='utf-8').read() != page:
            open(p, 'w', encoding='utf-8').write(page)
    for fn in os.listdir(out):
        if fn.endswith('.html') and fn not in keep:
            os.remove(os.path.join(out, fn))

    # the index: one section per group, then every movement A to Z
    secs = []
    for g, label in GROUPS:
        gs = sorted((i for i in info.values() if i['group'] == g), key=lambda i: -i['n'] if g != 'design' else (i['y0'] or 0))
        if g != 'design':
            gs = sorted(gs[:400], key=lambda i: (i['y0'] if i['y0'] is not None else 9999))
        if not gs: continue
        cards = ''.join(
            f'<a class="card" href="m/{i["slug"]}.html"><div class="th">' +
            ''.join(f'<span style="background-image:url(&quot;{esc(thumb(o)).replace("../", "")}&quot;)"></span>' for o in [w for w in i['works'] if thumb(w)][:3]) +
            f'</div><div class="nm"><b>{esc(i["show"])}</b><span class="yr">{esc(span(i))} · {i["n"]:,}</span></div></a>' for i in gs)
        secs.append(f'<section id="{g}"><h2>{esc(label)}</h2><div class="cards">{cards}</div></section>')
    tabs = '<nav class="tabs">' + ''.join(f'<a href="#{g}">{esc(l)}</a>' for g, l in GROUPS if any(i['group'] == g for i in info.values())) + '<a href="#az">A–Z</a></nav>'
    az = '<section id="az"><h2>A–Z</h2><div class="az">' + ''.join(f'<a href="m/{i["slug"]}.html">{esc(i["show"])}</a>' for i in sorted(info.values(), key=lambda i: i['show'].lower())) + '</div></section>'
    desc = f'{len(info)} art movements and styles, from Art Nouveau and the Vienna Secession to Ukiyo-e and the Pre-Raphaelites, every work free to use.'
    page = head('Movements and styles', desc, f'{site}movements.html', '', site, move, esc, go='index.html') + bar('') + \
        '<main><p class="eb">The Artchive</p><h1>Movements and styles</h1>' + tabs + ''.join(secs) + az + '</main>' + foot('') + \
        '<script>document.querySelectorAll(".th span").forEach(function(s){var u=s.style.backgroundImage.slice(5,-2),i=new Image();i.onerror=function(){s.remove()};i.src=u})</script>' + \
        '<script src="site-config.js" defer></script></body></html>\n'
    p = os.path.join(root, 'movements.html')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != page:
        open(p, 'w', encoding='utf-8').write(page)

    # llms.txt (19 Dec 2026, Paul: be smart for AI search too): what the site is and where its pages are, facts only
    llms = ('# The Artchive\n\n> An archive of public domain art, works, and words, actively sourced from international museums and institutions.\n\n'
            f'- Search: {site}?q=<words> opens the collection with that search.\n'
            f'- Every work has its own page (title, maker, date, medium, holder, and for most a note written from a cited source): {site}w/<name>.html, all listed in {site}sitemap.xml\n'
            f'- What you may do with the pictures and the words: {site}rights.html\n\n'
            '## Movements and styles\n\n' +
            ''.join(f'- [{i["show"]}]({site}m/{i["slug"]}.html): {span(i) + ", " if span(i) else ""}{i["n"]:,} works\n'
                    for i in sorted(info.values(), key=lambda i: i['show'].lower())))
    p = os.path.join(root, 'llms.txt')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != llms:
        open(p, 'w', encoding='utf-8').write(llms)

    # the in-app header reads the same facts (index.html, movement header)
    mj = json.dumps({i['name']: [i['slug'], i['show'], i['y0'], i['y1'], i['n'], i['makers'], i['pal']] for i in info.values()},
                    ensure_ascii=False, separators=(',', ':'))
    p = os.path.join(root, 'data', 'movements.json')
    if not os.path.exists(p) or open(p, encoding='utf-8').read() != mj:
        open(p, 'w', encoding='utf-8').write(mj)
    return urls, mj
