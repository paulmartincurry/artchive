import json,re,sys
p='/home/claude/artchive/data/works.js'; src=open(p,encoding='utf-8').read()
a0=src.index('['); a1=src.rindex(']')+1; works=json.loads(src[a0:a1]); byid={w['id']:w for w in works}
EN=re.compile(r'\b(the|of|and|with|in|on|at|from|by|an|for|to|portrait|view|landscape|study)\b',re.I)
tr={}
for f in ('t1.json','t2.json','t3.json'):
    for k,v in json.load(open(f)).items(): tr['VAULT-'+k]=(v,'claude')
auto=json.load(open('auto.json'))
for k,(kind,v) in auto.items():
    if k in tr: continue
    w=byid.get(k)
    if not w or '\r' in v or '\n' in v: continue
    if kind=='gloss' and EN.search(w['title']): continue
    v=v.strip().rstrip(',')
    if not v: continue
    if kind=='gloss':
        SM={'a','an','the','and','of','in','on','at','with','by','for','to','from','or','near','over','under'}
        ws=v.split(' ')
        v=' '.join(x if (i>0 and x.lower() in SM) else (x[:1].upper()+x[1:]) for i,x in enumerate(ws))
    tr[k]=(v,'holder' if kind=='holder' else 'gloss')
def norm(t): return re.sub(r'\s+',' ',re.sub(r'\([^)]*\)','',t)).strip().lower()
new={}
for k,(en,how) in tr.items():
    w=byid[k]; orig=w.get('titleOriginal') or w['title']
    if en.strip().lower()==orig.strip().lower(): continue
    o=re.sub(r'\s*\(([^)]*)\)',r', \1',orig).strip()
    new[k]=(en+' ('+o+')',orig,how)
# collision check
seen={}
for w in works:
    t=new[w['id']][0] if w['id'] in new else w['title']
    key=(norm(t),(w.get('artist') or '').lower())
    seen.setdefault(key,[]).append(w['id'])
coll=[(k,v) for k,v in seen.items() if len(v)>1 and any(i in new for i in v)]
CITY={'Neue Pinakothek':'Munich','Alte Pinakothek':'Munich','Sammlung Moderne Kunst':'Munich','Lenbachhaus':'Munich','Karlsruhe':'Karlsruhe','Hamburg':'Hamburg','Rijksmuseum':'Amsterdam','Belvedere':'Vienna','Wien Museum':'Vienna'}
for key,ids in coll:
    for i in ids:
        if i not in new: continue
        w=byid[i]; others=[byid[j] for j in ids if j!=i]
        y=w.get('yearNum')
        if y and all(o.get('yearNum')!=y for o in others): suf=str(y)
        else: suf=next((c for k2,c in CITY.items() if k2 in (w.get('museum') or '')), 'second version')
        t,orig,how=new[i]; en=t[:t.rindex(' (')]; new[i]=(en+', '+suf+t[t.rindex(' ('):],orig,how)
seen={}
for w in works:
    t=new[w['id']][0] if w['id'] in new else w['title']
    seen.setdefault((norm(t),(w.get('artist') or '').lower()),[]).append(w['id'])
coll=[(k,v) for k,v in seen.items() if len(v)>1 and any(i in new for i in v)]
print('to change',len(new),'collisions',len(coll))
for c in coll[:30]: print(c)
if '--apply' in sys.argv:
    note={'claude':"English title translated by Claude from the holder's title (Paul, 1 Dec 2026); the holder's title follows in brackets.",
          'holder':"English title from the holder's own English page (1 Dec 2026); the holder's original title follows in brackets.",
          'gloss':"English title from the English gloss recorded at the round (1 Dec 2026); the holder's title follows in brackets."}
    for k,(t,orig,how) in new.items():
        w=byid[k]; w['titleOriginal']=orig; w['title']=t
        al=w.get('aliases') or []
        al=al if isinstance(al,list) else [al]
        if orig not in al: al.append(orig)
        w['aliases']=al
        w['auditNote']=(w.get('auditNote') or '').rstrip()+' '+note[how]
    open(p,'w',encoding='utf-8').write(src[:a0]+json.dumps(works,ensure_ascii=False,separators=(',',':'))+src[a1:])
    print('applied')
