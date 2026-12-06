# Rijksmuseum objects round three, 6 Dec 2026: unlooked candidates of round one's pool with curator text. Reads /home/claude/r101.
import json,re,sys
from PIL import Image
RD='/home/claude/r101'; exec(open(RD+'/ann4.py').read())
APPLY='--apply' in sys.argv
F=json.load(open(f'{RD}/final4.json')); R={json.loads(l)['id']:json.loads(l) for l in open(f'{RD}/recs.jsonl')}
I=json.load(open(f'{RD}/imgs.json')); PL=json.load(open(f'{RD}/places4.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def datefix(x):
    x=x.strip(); x=re.sub(r'\bca\.\s*','c. ',x); x=re.sub(r'\s*-\s*','–',x)
    m=re.match(r'^c\. (\d{4})–c\. (\d{4})$',x)
    if m: x=f'c. {m.group(1)}–{m.group(2)}'
    return x
def yr(t): m=re.match(r'(-?\d{1,4})',t or ''); return int(m.group(1))
REG={}
MAC={}
CROP={11:[0,0,1,0.955],38:[0,0,1,0.925]}
MAKER.update({25:'Willem de Pannemaker, after Michiel Coxie',14:'Manufacture Royale des Gobelins, after Charles-Antoine Coypel',13:'Manufacture Royale des Gobelins'})
def medium(m):
    m=[re.sub(r'\s*\((material|metal|alloy|plant material|mineral|textile|coating|fabric weave|hardwood|wood|clay material)\)','',x) for x in m]
    m=[x for x in dict.fromkeys(m) if x not in('ceramics','textile materials','dye')]
    if not m: return ''
    t=', '.join(m); return t[0].upper()+t[1:]
def dims(r):
    for t,l in r['texts']:
        if 'aat/300388277' in str(l) and re.match(r'^(height|length|diameter|width|depth)\s[\d.]+ ?cm',t):
            parts=re.findall(r'(height|length|diameter|width|depth|thickness)\s([\d.]+)\s?cm',t)
            seen=[];out=[]
            for n,v in parts:
                if n in seen or float(v)==0: continue
                seen.append(n); out.append((n,v))
            out=out[:3]
            if not out: return None
            if any(n=='diameter' for n,v in out): return '; '.join(f"{n.capitalize()} {v} cm" for n,v in out)
            return ' × '.join(v for n,v in out)+' cm'
    return None
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];idmap={}
for k in sorted(A):
    i=F[k]; r=R[i]; t,mk,reg0,mac,mm,subj,mood,see,tags,score=A[k]
    mk=MAKER.get(k,mk)
    if not mk:
        ms=[x for x in r['makers'] if x.lower()!='anonymous']
        mk=ms[0] if ms else 'Maker unknown'
    reg=REG.get(k,reg0); mac=MAC.get(reg,mac)
    dl=datefix(r['date']).replace('na 1567','after 1567'); y0,y1=yr(r['beg']),yr(r['end']); ym=(y0+y1)//2; assert y1<=1930,(k,dl)
    if key(t,mk) in have: t=f'{t}, {r["acc"]}'
    assert key(t,mk) not in have,(k,t); have.add(key(t,mk))
    n0+=1; vid=f'VAULT-{n0}'; idmap[i]=vid
    img=I[i]; acc=r['acc']; url=f'https://www.rijksmuseum.nl/en/collection/{acc}'
    med=medium(r['mats']).replace('oil paint (paint)','oil paint').replace('Silver, oil paint','Oil paint on silver')
    rec={'id':vid,'itemType':'art','title':t,'artist':mk,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':img.replace('/full/max/','/full/960,/'),'highResUrl':img,'sourceUrl':url,'museum':'Rijksmuseum, Amsterdam','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' rijksmuseum amsterdam')[:400],'isSeed':True,'audit':'verified','grow':'rijks6',
      'rights':'Public domain (Rijksmuseum). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    m=re.search(r'\(([^()]*)\)\s*$',t)
    nl=[n for n,l in r['names'] if 'aat/300388256' in str(l)]
    en=[n for n,l in r['names'] if 'aat/300388277' in str(l)]
    if m and nl and m.group(1) in [x for x in nl]: rec['titleOriginal']=m.group(1)
    dm=dims(r)
    if k in (45,4,18,5,7,41): dm=None
    if dm: rec['dimensions']=dm
    if not med: rec['mediumBlank']=True
    note=(f"Rijksmuseum objects round three, 6 Dec 2026 (run to 20,000). Title, maker, date, materials, size and place from the Rijksmuseum's own Linked Art record ({acc}, https://id.rijksmuseum.nl/{i}); the image is the museum's IIIF file, public domain. "
          f"Holder's titles: {' | '.join(n for n,l in r['names'])}. Holder's makers: {', '.join(r['makers']) or 'none given'}. Holder's date: {r['date']}. Holder's place: {', '.join(PL.get(str(k),[])) or 'none given'}.")
    if not en: note+=" The English title is Claude's translation of the holder's Dutch title (kept in brackets and in titleOriginal), per Paul's call of 1 Dec 2026."
    else: note+=" The English title is the holder's own."
    if reg!=reg0 or k in REG: note+=f" Region set from the holder's place where it names one; otherwise kept broad."
    note+=f" The year used for the timeline ({ym}) is the middle of the holder's date range." if y0!=y1 else ''
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/l4/{k}.jpg').convert('RGB')
    if k in CROP:
        b=CROP[k]; W_,H_=im.size; im=im.crop((int(b[0]*W_),int(b[1]*H_),int(b[2]*W_),int(b[3]*H_)))
        reg_=f"pct:{b[0]*100:g},{b[1]*100:g},{(b[2]-b[0])*100:g},{(b[3]-b[1])*100:g}"
        rec['rawImageUrl']=rec['imageUrl']; rec['rawHighResUrl']=rec['highResUrl']; rec['crop']=b
        rec['imageUrl']=img.replace('/full/max/',f'/{reg_}/960,/'); rec['highResUrl']=img.replace('/full/max/',f'/{reg_}/max/')
        rec['auditNote']+=' Cropped to the work by IIIF region (a colour bar under the photograph); the raw addresses are kept.'
    rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:55],mk[:25],dl,reg,med[:30],dm))
    desc.append({'id':vid,'d':see})
    if APPLY: im.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
json.dump(idmap,open(f'{RD}/idmap4.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/rijks6.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    print('APPLIED')
