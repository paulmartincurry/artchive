#!/usr/bin/env python3
"""American spelling in notes (19 Dec 2026). BRAND.md: American spelling in everything a visitor reads.

Rewrites British spellings in `note` only. It adds no claim, so evidence and noteSource stand.
Left alone: anything inside quotation marks, and any capitalized word that is not the first word of a
sentence followed by a lowercase word (names and titles: Theatre Royal, Centre Pompidou, Lady Jane Grey).
Run: python3 tools/notes/spelling/american.py [--apply]   then build_pages.
"""
import json, re, sys, os, collections
ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../..'); P = ROOT + '/data/works.js'
# stem rewrites, applied inside a word (longest first)
STEM = [('colour', 'color'), ('favour', 'favor'), ('honour', 'honor'), ('labour', 'labor'), ('harbour', 'harbor'), ('neighbour', 'neighbor'),
        ('armour', 'armor'), ('parlour', 'parlor'), ('rumour', 'rumor'), ('humour', 'humor'), ('splendour', 'splendor'), ('saviour', 'savior'),
        ('vapour', 'vapor'), ('valour', 'valor'), ('behaviour', 'behavior'), ('plough', 'plow'), ('mould', 'mold'), ('moustache', 'mustache'),
        ('jewellery', 'jewelry'), ('jewelle', 'jewele'), ('travelle', 'travele'), ('travelling', 'traveling'), ('modelle', 'modele'), ('modelling', 'modeling'),
        ('labelle', 'labele'), ('labelling', 'labeling'), ('enamelle', 'enamele'), ('enamelling', 'enameling'), ('panelle', 'panele'), ('panelling', 'paneling'),
        ('chiselle', 'chisele'), ('quarrelle', 'quarrele'), ('cancelle', 'cancele'), ('signalle', 'signale'), ('counsellor', 'counselor'),
        ('theatre', 'theater'), ('centre', 'center'), ('metre', 'meter'), ('fibre', 'fiber'), ('sceptre', 'scepter'), ('lustre', 'luster'), ('sombre', 'somber'), ('sabre', 'saber'),
        ('defence', 'defense'), ('offence', 'offense'), ('licence', 'license'), ('programme', 'program'), ('judgement', 'judgment'), ('draught', 'draft'),
        ('chequer', 'checker'), ('ageing', 'aging'), ('sulphur', 'sulfur'), ('aluminium', 'aluminum'), ('wilful', 'willful'), ('sceptic', 'skeptic'), ('misspelt', 'misspelled'),
        ('practis', 'practic'), ('grey', 'gray')]
WHOLE = {'centred': 'centered', 'centring': 'centering', 'storey': 'story', 'storeys': 'stories', 'towards': 'toward', 'enrol': 'enroll', 'tyre': 'tire', 'tyres': 'tires',
         'humourist': 'humorist', 'colourant': 'colorant', 'practise': 'practice'}
ISE = 'special styl organ recogn bapt critic unauthor author ideal popular oxid serial canon memor real unreal sensit synchron natural dehuman romantic terror civil fictional hypnot traumat theor sympath apolog modern public unrecogn colon industrial'.split()
KEEP = {'greyhound', 'greyhounds', 'sombrero', 'sombreros', 'modello', 'draughts'}   # same in American English, or another word
NAMES = {'Grey', 'Greys', 'Storey', 'Mould', 'Tyre', 'Marvell', 'Jewell'}          # surnames and places: never touched when capitalized
def fix(word):
    lw = word.lower()
    if lw in KEEP: return word
    if lw in WHOLE: out = WHOLE[lw]
    else:
        out = lw
        for a, b in STEM:
            if a in out: out = out.replace(a, b)
        m = re.fullmatch(r'(.+?)is(e|ed|es|ing|ation|ations)', out)
        if m and m.group(1) in ISE: out = m.group(1) + 'iz' + m.group(2)
        if out == lw: return word
    return out.capitalize() if word[0].isupper() else out
# a caption or lettering given word for word without quote marks: (id, word) pairs left as written
ASIS = {('VAULT-14746', 'splendour'), ('VAULT-23226', 'theatre')}
def american(t, title='', wid=''):
    spans = [m.span() for m in re.finditer(r'“[^”]*”|"[^"]*"', t)]
    def sub(m):
        w = m.group(0); i = m.start()
        if any(a <= i < b for a, b in spans) or (wid, w) in ASIS: return w
        if w[0].isupper():
            if w in NAMES or w.isupper() or title.startswith(w): return w     # the work's own title: Ploughing
            start = i == 0 or re.search(r'[.!?]\s+$', t[:i]) is not None
            if re.search(r'\b[A-Z]\.\s+$', t[:i]): start = False      # after an initial: George A. Armour
            nxt = re.match(r"\s+([A-Za-zÀ-ÿ])", t[m.end():])
            if not start or (nxt and nxt.group(1).isupper()): return w
        return fix(w)
    return re.sub(r"[A-Za-zÀ-ÿ]+", sub, t)
if __name__ == '__main__':
    s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
    n = 0; c = collections.Counter(); caps = []
    for w in d:
        t = w.get('note') or ''; u = american(t, w.get('title') or '', w['id'])
        if u != t:
            n += 1
            for x, y in zip(re.findall(r"[A-Za-zÀ-ÿ]+", t), re.findall(r"[A-Za-zÀ-ÿ]+", u)):
                if x != y:
                    c[x + '>' + y] += 1
                    if x[0].isupper(): caps.append((w['id'], x, t[max(0, t.find(x) - 30):t.find(x) + 50]))
            w['note'] = u
    print(n, 'notes changed'); print(sorted(c.items(), key=lambda x: -x[1]))
    json.dump(caps, open('/tmp/caps.json', 'w'), ensure_ascii=False, indent=0)
    if '--apply' in sys.argv:
        open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:]); print('applied')
