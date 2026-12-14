import json,re,sys,collections
sys.path.insert(0,'.')
C={d['k']:d for d in json.load(open('cand2.json'))}; W=json.load(open('wd.json')); S=json.load(open('sizes.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
print(collections.Counter(w.get('region') for w in d if 'Scot' in (w.get('region') or '') or w.get('country')=='Scotland').most_common(8))
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']):w['id'] for w in d}
files={re.sub(r'.*/','',(w.get('highResUrl') or '')) for w in d}
import urllib.parse
def date(k):
    c=C[k]; w=W[c['q']]; raw=open(f'raw/{k}.txt').read()
    inc=sorted(set(int(x[:4]) for x in w.get('inc',[]) if x[:4].isdigit())); pr=[int(x) for x in w.get('incp',['9'])]
    e=[int(x[:4]) for x in w.get('earliest',[])]; l=[int(x[:4]) for x in w.get('latest',[])]; ci='c. ' if w.get('circa') else ''
    if inc:
        if e and l and min(e)!=max(l): return f'{ci}{min(e)}–{max(l)}',min(e),'wd'
        if min(pr)==8: return f'{inc[0]//10*10}s',inc[0]//10*10,'wd'
        if min(pr)<=7: return f'{(inc[0]-1)//100+1}th century',inc[0]-50 if inc[0]%100==0 else inc[0],'wd'
        if len(inc)>1: return f'{ci}{inc[0]}–{inc[-1]}',inc[0],'wd'
        return f'{ci}{inc[0]}',inc[0],'wd'
    cd=re.search(r'\|\s*[Dd]ate\s*=\s*(.*)',raw); cd=cd.group(1).strip() if cd else ''
    cy=[int(x) for x in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',cd)]
    if cy:
        ci='c. ' if re.search(r'circa|\|c\||ca\.|c\.',cd) else ''
        return (f'{ci}{cy[0]}' if len(set(cy))==1 else f'{ci}{min(cy)}–{max(cy)}'),min(cy),'commons'
    return None
if __name__=='__main__':
    colls=collections.Counter()
    for l in open('ann.txt',encoding='utf8'):
        if not l.strip(): continue
        f=l.split('|'); assert len(f)==6,l[:40]; k='d'+f[0].zfill(3); c=C[k]; w=W.get(c['q'],{})
        dt=date(k); sz=S.get(c['img'].replace('_',' ')); art='; '.join(w.get('crLabel') or [c['artist']])
        fl=[]
        if not dt: fl.append('NODATE')
        elif dt[1]>1930: fl.append('LATE')
        if not sz: fl.append('NOSIZE')
        elif min(int(x) for x in sz.split('x'))<700: fl.append('SMALL '+sz)
        if key(c['title'],art) in have: fl.append('HAVE '+have[key(c['title'],art)])
        if urllib.parse.quote(c['img']) in files or c['img'] in files: fl.append('HAVEFILE')
        hs=[x for x in (w.get('collLabel') or []) if not x.startswith('http')]; colls[hs[0] if hs else '']+=1
        if len(set(w.get('crLabel') or []))>1: fl.append('MULTI '+art)
        if fl or '-v' in sys.argv: print(k,c['c'],'|',art,'|',c['title'][:50],'|',dt and dt[0],'|',sz,'|',' '.join(fl))
    json.dump(colls,open('colls.json','w'),ensure_ascii=False,indent=0); print(len(colls))
