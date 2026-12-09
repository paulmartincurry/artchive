import sys,re
L=open('/home/claude/r96/src/1322.txt',encoding='utf-8').read().replace('\r','').split('\n')
for q in sys.argv[1:]:
    ks=[k for k,l in enumerate(L) if l.startswith('  ') and l.strip().lower().startswith(q.lower())]
    if not ks: print('## NONE',q); continue
    k=ks[0]; t=k-1
    while not L[t].strip() or L[t].startswith(' '): t-=1
    e=k
    while e<len(L) and (not L[e].strip() or L[e].startswith(' ')): e+=1
    body=[l for l in L[k:e]]
    while body and not body[-1].strip(): body.pop()
    print(f'## [{len(ks)}] T: {L[t]} | n={len(body)}'); print('\n'.join(body))
