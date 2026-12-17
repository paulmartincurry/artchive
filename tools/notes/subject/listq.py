"""Subject pass (12 Dec 2026): list art notes that may skip their subject or run on.
Writes /tmp/subj/queue.json in priority order: front-of-house pool, film stills, then iconicScore.
A candidate is only a candidate: every one is read (and its picture looked at) before a rewrite."""
import json, re, os
t = open('data/works.js').read()
W = json.loads(t[t.index('['):t.rindex(']') + 1])
s = open('index.html').read()
i = s.index('function frontOfHouse')
FOH = set(re.findall(r"VAULT-\d+", s[i:i + 8000]))
STOP = set('the a an of and in on at to with for from by his her their its de la le du des der die das van von after or no study untitled part leaf page plate frame'.split())
def words(x): return [w for w in re.findall(r"[a-zà-ÿ']+", x.lower()) if len(w) > 2 and w not in STOP]
done = set()
p = 'tools/notes/subject/done.json'
if os.path.exists(p): done = set(json.load(open(p)))
if os.path.exists('/tmp/subj/held.json') and not os.environ.get('WITH_HELD'): done |= set(json.load(open('/tmp/subj/held.json')))
out = []
for w in W:
    if w.get('itemType') != 'art' or not (w.get('note') or '').strip() or w['id'] in done: continue
    n = w['note']
    sents = re.split(r'(?<=[.!?])\s+', n)
    long_ = len(n.split()) > 60 or any(len(x.split()) > 30 for x in sents)
    tw = {x[:5] for x in words(re.sub(r'\(.*?\)', '', w['title']))}
    nw = {x[:5] for x in words(n)}
    miss = (not tw) or not (tw & nw) or w.get('grow') == 'film' or ', frame at' in w['title']
    if not (miss or long_): continue
    pri = (0 if w['id'] in FOH else 1, 0 if ', frame at' in w['title'] else 1, -(w.get('iconicScore') or 0))
    out.append((pri, w['id'], miss, long_))
out.sort()
os.makedirs('/tmp/subj', exist_ok=True)
json.dump([[i, m, l] for _, i, m, l in out], open('/tmp/subj/queue.json', 'w'))
print(len(out), 'candidates;', sum(1 for o in out if o[2]), 'subject,', sum(1 for o in out if o[3]), 'length;', sum(1 for o in out if o[0][0] == 0), 'front of house')
