import json,re
M=json.load(open('meta.json'))
DROP=set('r221 r37 r108 r112 r179 r365 r393 r413 r460 r463 r518 r538 r545 r612 k122 k131 k161 k237 r107 k33 k46 k85 r143 k126 k128 k113 r90 r133'.split())
OV={'k283':('c. 1661–62',1661,'the date is from the Wikipedia article on the painting'),'k81':('1869',1869,'the date is from the Wikipedia article on the painting'),'k179':('c. 1804–1808',1804,'the date is from the Wikipedia article on the painting')}
def cdate(d):
    d=d.strip()
    if re.fullmatch(r'\d{4}',d): return d,int(d)
    m=re.fullmatch(r'\{?(\d{4})\s*-\s*(\d{4})\}?',d)
    if m: return f'{m.group(1)}–{m.group(2)}',int(m.group(1))
    m=re.match(r'\{\{other date\|(-|between)\|(\d{4})\|(\d{4})\}\}',d)
    if m: return f'{m.group(2)}–{m.group(3)}',int(m.group(2))
    m=re.match(r'\{\{other date\|(c|circa|ca)\|(\d{4})\}\}',d)
    if m: return f'c. {m.group(2)}',int(m.group(2))
    m=re.match(r'\{\{other date\|decade\|(\d{4})\}\}',d)
    if m: return f'{m.group(1)}s',int(m.group(1))
    return None
out={}; dropped=[]
for t,m in M.items():
    if t in DROP: continue
    raw=open(f"raw/{m['h']}.txt",encoding='utf8',errors='ignore').read()
    af=re.search(r'\|\s*artist\s*=(.*)',raw); af=af.group(1) if af else ''
    if re.search(r'(?i)\|\s*(after|attrib|workshop|circle|follower|school|copy|manner|studio)',af) or re.search(r'(?i)copy after|^after ',m['title']): dropped.append((t,'attr',af[:60],m['title'][:40])); continue
    src=''; dl=None
    if t in OV: dl=(OV[t][0],OV[t][1]); src=OV[t][2]
    elif 'From A Home' in m['title']: dl=('By 1899',1899); src='the Commons record gives no date; the watercolour belongs to the series published as Ett hem (A Home) in 1899, the year given in the Wikipedia article on Carl Larsson'
    else:
        dl=cdate(m['date']) if m['date'] else None
        if dl: src=''
        else:
            for d in m['wd'].get('inc',[]):
                if not d['ref']: continue
                y=int(d['time'][1:5]); e=d.get('earliest'); l=d.get('latest'); c='circ' in d
                if d['prec']>=9: dl=((('c. ' if c else '')+str(y)),y)
                elif d['prec']==8: dl=(f'{y//10*10}s',y//10*10) if not (e and l) else (f'{e[1:5]}–{l[1:5]}',int(e[1:5]))
                elif e and l and int(l[1:5])-int(e[1:5])<=30: dl=(f'{e[1:5]}–{l[1:5]}',int(e[1:5]))
                if dl: src="the date is from the work's Wikidata record, which cites the Nationalmuseum (the Commons record gives none)"; break
    if not dl: dropped.append((t,'undated',m['artist'],m['title'][:40],m['date'][:30])); continue
    if dl[1]>1930: dropped.append((t,'post1930',m['artist'],dl)); continue
    m['dl'],m['y'],m['dsrc']=dl[0],dl[1],src
    if not m['artist'] or not m['title']: m['needwd']=True
    out[t]=m
json.dump(out,open('final.json','w'),ensure_ascii=False,indent=0)
print(len(out)); [print('DROP',d) for d in dropped]
from collections import Counter
print(Counter(m['artist'] for m in out.values()).most_common(30))
print([ (t,m['wd'].get('creator'),m['wd'].get('label')) for t,m in out.items() if m.get('needwd')])
print([(t,m['title'][:30],m['medium'][:60]) for t,m in out.items() if '{{sv' in m['medium'] and '{{en' not in m['medium']][:60])
