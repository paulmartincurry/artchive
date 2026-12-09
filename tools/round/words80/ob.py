import sys,re,json
sys.path.insert(0,'/home/claude/r96'); from lib import *
L=load(66619).split('\n')
def info(a):
    st=[k for k,l in enumerate(L) if norm(l).startswith(norm(a))]
    if not st: return None
    k=st[0]
    h=k
    while not re.match(r'\s*_\d+_?\._?',L[h]): h-=1
    title=L[h].strip()
    # subtitle lines between h and k
    sub=[x.strip() for x in L[h+1:k] if x.strip()]
    au=h
    while not (re.fullmatch(r"[A-Z ,.'’\-ÈÉ()]+",L[au].strip()) and len(L[au].strip())>5 and L[au].strip()==L[au].strip().upper() and not L[au].startswith(' ')): au-=1
    dates=''
    for x in L[au+1:au+4]:
        if x.strip(): dates=x.strip(); break
    e=k
    while e<len(L)-1 and not re.match(r'\s*_\d+_?\._? _',L[e+1]) and not (L[e+1].strip() and L[e+1].strip()==L[e+1].strip().upper() and not L[e+1].startswith(' ') and len(L[e+1].strip())>5 and re.fullmatch(r"[A-Z ,.'’\-ÈÉ()]+",L[e+1].strip())): e+=1
    body=[x for x in L[k:e+1] if x.strip() and not re.match(r'\s*_\d+\._ ',x)]
    return dict(a=a,title=title,sub=sub,author=L[au].strip(),dates=dates,n=len(body),last=body[-1].strip(),last2=body[-2].strip() if len(body)>1 else '',gl=[x.strip() for x in L[k:e+1] if re.match(r'\s*_\d+\._ ',x)])
if __name__=='__main__':
    for a in json.load(open(sys.argv[1])):
        r=info(a); print(r['a'][:28],'|',r['title'][:40],'|',r['sub'][:2],'|',r['author'],'|',r['dates'],'|',r['n'],'|',r['last'][:60],'| gl',len(r['gl']))
