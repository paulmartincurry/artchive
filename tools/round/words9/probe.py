import sys,json,re; sys.path.insert(0,'/home/claude/r96'); from lib import *
S=json.load(open('/home/claude/r96/sitetext.json'))
def P(id,ph,w=300):
    t=load(id); q=norm(ph); site=[k for k,v in S.items() if q[:60] in v]
    hits=[p for p in paras(t) if q in norm(p)]
    print(f'## {id} [{ph[:40]}] hits={len(hits)} site={site}')
    for p in hits[:2]: print('   ',re.sub(r'\s+',' ',p)[:w])
for line in open(sys.argv[1]):
    if '|' in line: i,ph=line.split('|',1); P(i.strip(),ph.strip())
