import json,urllib.request,time,os
P=[292, 295, 293, 40, 41, 38, 39, 231, 232, 241, 233, 234, 240, 229, 235, 236, 238, 230, 239, 127, 162, 169, 170, 137, 81, 111, 124, 120, 123, 62, 64, 68, 82, 86, 113, 114, 115, 116, 122, 173, 192, 185, 103, 135, 182, 247, 248, 254, 243, 245, 244, 246, 250, 251, 252, 55, 54, 217, 219, 216, 210, 211, 213, 214, 272, 263, 264, 266, 269, 270, 328, 27, 274, 275, 276, 260, 257, 259, 261, 256, 308, 310, 323, 304, 306, 309, 282, 346, 363, 344, 361, 350, 359, 362, 369, 367, 339, 333, 334, 205, 206, 16, 24, 18, 8, 26, 5, 10, 20, 23, 223, 30, 285, 283, 35, 34, 36, 37]
sel=json.load(open('sel.json'));F=json.load(open('full.json')) if os.path.exists('full.json') else {}
for i in P:
    o=sel[i]
    if str(i) in F: continue
    F[str(i)]=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://openaccess-api.clevelandart.org/api/artworks/{o['id']}",headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=60).read())['data']
    json.dump(F,open('full.json','w')); time.sleep(0.5)
import re,html
clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t or ''))).strip()
for i in P:
    o=F[str(i)]
    print(f"## {i} | {o['title']} | {o['creation_date']} | {(o.get('culture') or [''])[0]} | {o.get('technique')} | {o['type']} | {o.get('measurements')}")
    for k in ('description','did_you_know'):
        if o.get(k): print('  ',k[:4]+':',clean(o[k]))
