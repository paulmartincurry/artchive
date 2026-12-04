import re,unicodedata
def load(id):
    t=open(f'/home/claude/r96/src/{id}.txt',encoding='utf8',errors='replace').read().replace('\r','')
    s=t.find('*** START'); e=t.find('*** END')
    if s>0: t=t[t.find('\n',s)+1:]
    if e>0: t=t[:t.find('*** END')]
    return t
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).replace('’',"'"))
def paras(t): return [p for p in re.split(r'\n\s*\n',t) if p.strip()]
def find(id,phrase,n=1,w=700):
    t=load(id); P=paras(t); q=norm(phrase); out=[]
    for i,p in enumerate(P):
        if q in norm(p): out.append((i,p))
    return out
def show(id,phrase,w=700,ctx=0):
    t=load(id); P=paras(t); q=norm(phrase)
    for i,p in enumerate(P):
        if q in norm(p):
            for j in range(max(0,i-ctx),min(len(P),i+ctx+1)):
                print(f'[{j}]',re.sub(r'\s*\n\s*',' / ' if P[j].startswith('    ') or '\n    ' in P[j] else ' ',P[j].strip())[:w])
            print('---')
