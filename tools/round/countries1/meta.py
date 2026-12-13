import json,re
C=json.load(open('cand2.json')); W=json.load(open('wd.json'))
def date(k):
    d=C[k]; w=W[d['q']]; raw=open(f'raw/{k}.txt').read()
    inc=sorted(set(int(x[:4]) for x in w.get('inc',[]))); pr=[int(x) for x in w.get('incp',['9'])]
    e=[int(x[:4]) for x in w.get('earliest',[])]; l=[int(x[:4]) for x in w.get('latest',[])]; c='c. ' if w.get('circa') else ''
    if inc:
        if e and l and min(e)!=max(l): return f'{c}{min(e)}–{max(l)}',min(e),'wd'
        if min(pr)==8: return f'{inc[0]//10*10}s',inc[0]//10*10,'wd'
        if min(pr)<=7: return f'{(inc[0]-1)//100+1}th century',inc[0]-50 if inc[0]%100==0 else inc[0],'wd'
        if len(inc)>1: return f'{c}{inc[0]}–{inc[-1]}',inc[0],'wd'
        return f'{c}{inc[0]}',inc[0],'wd'
    cd=re.search(r'\|\s*[Dd]ate\s*=\s*(.*)',raw); cd=cd.group(1).strip() if cd else ''
    cy=[int(x) for x in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',cd)]
    if cy:
        ci='c. ' if re.search(r'circa|\|c\||ca\.|c\.',cd) else ''
        return (f'{ci}{cy[0]}' if len(set(cy))==1 else f'{ci}{min(cy)}–{max(cy)}'),min(cy),'commons'
    return None
if __name__=='__main__':
    L=json.load(open('look.json')); lines=[]
    for i,k in enumerate(L):
        d=C[k]; w=W[d['q']]; dt=date(k)
        lines.append(f"{i} {k} {d['c'][:4]}|{d['artist'][:20]}|{d['title'][:46]}|{dt[0]}|{'; '.join(w.get('collLabel',w.get('locLabel',[])))[:26]}|d{max(int(x[:4]) for x in w['death'])}")
    open('look.txt','w').write('\n'.join(lines)); print('\n'.join(lines[:48]))
