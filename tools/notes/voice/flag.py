"""Voice pass (Paul, 21 Dec 2026): flag notes that read stiff, passive or catalogue-like.
Writes /tmp/voice/queue.json in priority order: front-of-house pool, then iconicScore (art), then writing.
A flag is only a candidate: every note is read, and many are left as they are.
usage: flag.py [-v]   (-v prints counts per tell)"""
import json, re, os, sys, collections
t = open('data/works.js').read()
W = json.loads(t[t.index('['):t.rindex(']') + 1])
s = open('index.html').read(); i = s.index('function frontOfHouse')
FOH = set(re.findall(r"VAULT-\d+", s[i:i + 8000]))
PP = r"(?:\w+ed|made|given|bought|sold|built|shown|drawn|taken|found|known|cut|kept|held|left|sent|hung|done|begun|written|struck|woven|cast|paid|spent|seen|brought|won|lost|torn|stolen|hidden|chosen|thought|said|told|put|set|laid|worn|broken|eaten|run|led|meant)"
TELLS = {
    'passive_by': re.compile(r"\b(?:was|were|is|are|been|being)\s+(?:\w+ly\s+)?" + PP + r"\s+by\b", re.I),
    'passive_spent': re.compile(r"\b(?:was|were)\s+spent\b|\bwere\s+(?:produced|issued|printed|distributed)\b", re.I),
    'carries': re.compile(r"\b(?:canvas|panel|sheet|plate|paper|board|print|page|leaf|vessel|it)\b[^.]{0,40}\bcarries\b", re.I),
    'gives_to': re.compile(r"\bgives? (?:the|this|it)\b[^.]{0,30}\bto\b|\bnow gives? it to\b", re.I),
    'fragment': re.compile(r"(?:^|(?<=[.!?]) )(?:Published|Printed|Made|Painted|Drawn|Engraved|Issued|Designed|Commissioned|Bought|Given) (?:by|in|for|at)\b"),
    'and_he_died': re.compile(r", and (?:he|she) died in \d{3,4}\b"),
    'impression': re.compile(r"\bThis impression\b"),
    'it_is_the_work': re.compile(r"\bis the work of\b|\bthe work is\b", re.I),
}
PASS = re.compile(r"\b(?:was|were|is|are|been|being)\s+(?:\w+ly\s+)?" + PP + r"\b", re.I)
done = set()
for p in ('tools/notes/voice/done.json',):
    if os.path.exists(p): done = set(json.load(open(p)))
out = []; cnt = collections.Counter()
for w in W:
    n = (w.get('note') or '').strip()
    if not n or w['id'] in done: continue
    hit = [k for k, r in TELLS.items() if r.search(n)]
    sents = [x for x in re.split(r'(?<=[.!?])\s+', n) if x]
    if len(PASS.findall(n)) >= 2: hit.append('passive_heavy')
    if len(sents) >= 3 and sum(len(x.split()) < 7 for x in sents) >= 2: hit.append('choppy')
    if not hit: continue
    for h in hit: cnt[h] += 1
    art = w.get('itemType') == 'art'
    pri = (0 if art else 1, 0 if w['id'] in FOH else 1, -(w.get('iconicScore') or 0))
    out.append((pri, w['id'], hit))
out.sort()
os.makedirs('/tmp/voice', exist_ok=True)
json.dump([[i, h] for _, i, h in out], open('/tmp/voice/queue.json', 'w'))
print(len(out), 'candidates;', sum(1 for o in out if o[0][0] == 0), 'art,', sum(1 for o in out if o[0][0] == 1), 'writing')
if '-v' in sys.argv: print(dict(cnt))
