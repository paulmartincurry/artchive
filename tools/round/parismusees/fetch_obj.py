#!/usr/bin/env python3
# fetch_obj.py — for every pick: the object page (CC0 check, label fields) and the holder's full file.
# One request every 10.5 s to www.parismuseescollections.paris.fr (robots Crawl-delay 10). Run only while crawl.py is stopped.
import json, os, re, subprocess, time, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pm import parse
B = 'https://www.parismuseescollections.paris.fr'
LOG = open('fetch_obj.log', 'a', buffering=1)
def log(*a): LOG.write(time.strftime('%H:%M:%S ') + ' '.join(map(str, a)) + '\n')
last = [0.0]
def get(url, out, html=True, tries=5):
    for i in range(tries):
        w = 10.5 - (time.time() - last[0])
        if w > 0: time.sleep(w)
        last[0] = time.time()
        args = ['curl', '-s', '--http1.1', '-m', '180', '-L', url, '-o', out]
        if html: args.insert(3, '--compressed')
        subprocess.run(args)
        if os.path.exists(out) and os.path.getsize(out) > 2000:
            if not html:
                with open(out, 'rb') as f: head = f.read(3)
                if head[:2] == b'\xff\xd8': return True
            else:
                t = open(out, encoding='utf-8', errors='replace').read()
                if 'Service indisponible' not in t[:3000] and ('</html>' in t[-3000:] or ('field-musee' in t and 'pm_diaporama_zoom' in t and 'field-oeuvre-dimensions' in t)): return True
        log('retry', i, url); time.sleep([15,15,60,120,300,300][min(i,5)])
    return False
os.makedirs('obj', exist_ok=True); os.makedirs('raw', exist_ok=True)
P = json.load(open('picks.json'))
for node, p in P.items():
    ho = f'obj/{node}.html'; jo = f'obj/{node}.json'
    if not os.path.exists(jo):
        if not get(B + p['url'], ho): log('page fail', node); continue
        r = parse(open(ho, encoding='utf-8', errors='replace').read())
        r['node'] = node; r['url'] = p['url']
        json.dump(r, open(jo, 'w'), ensure_ascii=False)
        log('page', node, r['cc0'], len(r['imgs']), r['title'][:40])
    r = json.load(open(jo))
    if not r['cc0'] or not r['imgs']: continue
    fo = f'raw/{node}.jpg'
    if os.path.exists(fo) and os.path.getsize(fo) > 5000: continue
    if get(B + '/sites/default/files/' + r['imgs'][0], fo, html=False): log('file', node, os.path.getsize(fo))
    else: log('file fail', node)
log('done')
