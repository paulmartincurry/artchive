import sys,re
a=sys.argv[1:]
for i in range(0,len(a),2):
    f,pat=a[i],a[i+1]
    t=re.sub(r'\s+',' ',open(f'w/src/VAULT-{f}.txt',encoding='utf8').read())
    ms=list(re.finditer(pat,t))
    if not ms: print(f,'-- none:',pat,'| len',len(t))
    for m in ms[:1]:
        print(f,'>>',t[max(0,m.start()-110):m.start()+260],'\n')
