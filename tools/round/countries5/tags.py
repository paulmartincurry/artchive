import json,re,os
C=json.load(open('cand.json')); out=[]
for d in C:
    p=f"raw/{d['k']}.txt"
    if not os.path.exists(p): continue
    t=open(p).read()
    tg=sorted({m.lower().strip() for m in re.findall(r'\{\{\s*([^|{}\n]+)',t)})
    lic=[x for x in tg if re.match(r'(pd-|pd$|licensed-pd|cc0|cc-zero|cc-by|art photo|copyrighted|gfdl|fal|attribution)',x)]
    # licence inside {{Licensed-PD-Art|PD-old|cc-by...}} or {{Art Photo}} wrappers
    inner=[m.lower() for m in re.findall(r'\{\{\s*(?:Licensed-PD-Art|PD-Art|PD-scan|Art Photo)\s*\|([^{}]*)',t,re.I)]
    d['tags']=lic; d['inner']=inner
    pd=any(x.startswith(('pd-','licensed-pd','cc0','cc-zero')) or x=='pd' for x in lic)
    bad=any(('nc' in x.split('-') or 'nd' in x.split('-')) for x in lic)
    d['pd']=bool(pd and not bad and t!='404')
    out.append(d)
json.dump(out,open('cand2.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(out),sum(d['pd'] for d in out)); print(Counter(d['c'] for d in out if d['pd']))
print(Counter(tuple(d['tags']) for d in out if not d['pd']).most_common(15))
