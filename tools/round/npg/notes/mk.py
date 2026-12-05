import json,re
S=json.load(open('../srcs.json'));N={}
s=open('/home/claude/artchive/data/works.js').read();W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1]) if w.get('grow')=='npg'}
SRC='https://npg.si.edu/'
def n(v,note,*ev): N['VAULT-'+str(v)]={'note':note,'ev':list(ev),'src':SRC}
# auto: sitter age or years since death, from the record's Sitter and Date lines
for v,t in S.items():
    sl=[l for l in t.split('\n') if l.startswith('Sitter: ')][0]; dl=[l for l in t.split('\n') if l.startswith('Date: ')][0]
    w=W[v]; nm=w['sitter']
    ys=re.findall(r'(?<!\d)1\d{3}(?!\d)',sl); d=dl[6:]
    if len(ys)<2 or not re.fullmatch(r'(c\. )?\d{4}|[A-Z][a-z]+ \d{4}|[A-Z][a-z]+ \d+, \d{4}|September \d{4}',d.strip()): continue
    y=int(re.findall(r'\d{4}',d)[-1]); b,dd=int(ys[0]),int(ys[1]); circa=d.startswith('c.') or sl.split(',',1)[1].strip().startswith('c.')
    self_='Self-Portrait' in w['title'] or (w['artist']!='Maker unknown' and w['artist'].split()[-1] in nm)
    verb={'Painting':'painted','Photograph & Film':'photographed','Drawing':'drawn','Print & Woodcut':'made'}.get(w['macroMedium'],'made')
    who=nm.split(' (')[0]
    if 'Black Hawk' in who or 'Keokuk' in who or 'Osceola' in who: continue
    if y>dd: note=(f"This was made the year after {who}'s death." if y-dd==1 else f"{who} had been dead for {y-dd} years when this was made.")
    elif self_: note=(f"{who} was about {y-b} when he made this portrait of himself." if circa else f"{who} made this portrait of himself in {y}, the year he turned {y-b}.") if not who.startswith(('Frances','Gertrude','Edmonia')) else None
    else: note=(f"{who} was about {y-b} when this was {verb}." if circa else f"This was {verb} in {y}, the year {who} turned {y-b}.")
    if note: n(v[6:],note,sl,dl)
# hand notes from labels and provenance (override)
H=json.load(open('hand.json')) if __import__('os').path.exists('hand.json') else {}
exec(open('hand.py').read())
json.dump(N,open('notes/a.json','w'),ensure_ascii=False,indent=0); print(len(N))
