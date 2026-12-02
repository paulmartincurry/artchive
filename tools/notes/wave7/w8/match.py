from mlib import *
lab=json.load(open('lab.json')); C={}
for w in lab:
    t=w.get('makerWiki')
    if not t: continue
    f='mk/'+t.replace('/','_')+'.wt'
    if not os.path.exists(f) or not os.path.getsize(f): continue
    if t not in C: C[t]=sents(clean(open(f).read()))
    S=C[t]; kt=keytitle(w['title']); y=re.search(r'\d{4}',w.get('dateLabel') or '')
    hits=[]
    if len(kt)>=6 and kt.lower() not in GEN and len(kt.split())>=2 or (len(kt)>=8 and kt.lower() not in GEN):
        hits=[i for i,s in enumerate(S) if kt.lower() in s.lower()]
    yh=[i for i,s in enumerate(S) if y and re.search(r'\b'+y.group(0)+r'\b',s)] if y and re.fullmatch(r'(c\. ?)?\d{4}',w['dateLabel'].strip()) else []
    w['tHits']=hits; w['yHits']=yh
json.dump(lab,open('lab2.json','w'),ensure_ascii=False)
th=[w for w in lab if w.get('tHits')]; yh=[w for w in lab if w.get('yHits') and not w.get('tHits')]
print('title hits',len(th),'year only',len(yh))
