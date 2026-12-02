import json,re,sys
from put import put,skip
A=json.load(open('/home/claude/w8/age.json'))
Q=re.compile(r'\b(Attributed|After|Workshop|Follower|Circle|School|Studio|Copy|Style|Manner|Imitator|Possibly)\b',re.I)
good=[a for a in A if not Q.search(a['artist'] or '') and a['artist'] and a['artist']!='Maker unknown']
bad=[a['id'] for a in A if a not in good]
def short(n):
    n=re.sub(r'\s*\(.*?\)','',n).strip()
    return n.split()[-1] if len(n.split())>1 else n
N={}
for k,a in enumerate(good):
    nm=re.sub(r'\s*\(.*?\)','',a['artist']).strip(); s=short(a['artist'])
    if s.lower() in ('elder','younger','i','ii','sr.','jr.'): s=nm
    y,b,d=a['y'],a['b'],a['d']; age=y-b
    core=a['span'].strip('()').split(';')[-1].strip()
    if d==y: n=f"It dates from {y}, the last year of {nm}'s life."
    elif d-y==1: n=f"{nm} turned {age} in {y}, the year it was made, and died the next year."
    elif d-y==2: n=f"It dates from {y}, two years before {nm}'s death."
    else:
        n=[f"It dates from {y}, the year {nm} turned {age}.",f"{nm} turned {age} in {y}, the year it was made.",f"It was made in {y}; {nm} turned {age} that year."][k%3]
    N[a['id']]=(n,[core])
put(sys.argv[1],N); skip(bad)
print(len(N),len(bad))
