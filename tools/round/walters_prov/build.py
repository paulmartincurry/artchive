# Walters provenance re-pull (30 Nov 2026). Reads /home/claude/r90 (final2.json, crops/).
import json,re,sys,os,csv
from PIL import Image
RD='/home/claude/r90'; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ann.py')).read())
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
W='/home/claude/waltersartmuseum/api-thewalters-org/'
R={x['AccessionNumber']:x for x in csv.DictReader(open(W+'art.csv',encoding='utf-8'))}
CR={x['id']:x for x in csv.DictReader(open(W+'creators.csv',encoding='utf-8'))}
FIN=json.load(open(RD+'/final2.json'))
REG={'ETH':('Ethiopia','Africa, Oceania & Indigenous Americas'),'Tibetan':('Tibet','East & Inner Asia'),'Nepalese':('Nepal','Near East & South Asia'),
 'Himalayan':('Tibet','East & Inner Asia'),'Javanese':('Indonesia (Java)','East & Inner Asia'),'Japanese':('Japan','East & Inner Asia'),'Islamic':('Iran','Near East & South Asia'),'Tsapa':('Tibet','East & Inner Asia')}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl') for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for o in FIN:
    acc=o['acc']; x=R[acc]; subj,mood,see,tags,score=A[acc]
    src=f'https://art.thewalters.org/object/{acc}/'
    assert src not in srcs,acc
    t0=x['Title'].replace('""','"').strip(); t=t0
    names=[(CR.get(i) or {}).get('name','') for i in x['Creators'].split('|') if i]
    artist='Maker unknown'
    cul=x['Culture']+' '+' '.join(names)+' '+x['CollectionID']
    if 'Ethiopian' in cul or 'ETH' in cul: reg=REG['ETH']
    else: reg=next(REG[k] for k in REG if k in cul)
    dl0=x['DateText'].strip()
    dl=re.sub(r'\s*\((?:Stephanite|Solomonic|Gondarine|early Gondarine|Kamakura period \(1185–1333\)|Safavid; Qajar)\)\s*$','',dl0)
    if acc=='W.611.192B': dl='1649'
    dl=re.sub(r'^ca\.\s*','c. ',dl).replace('1st half','first half'); dl=re.sub(r'(\d)\s*-\s*(\d)',r'\1–\2',dl); dl=re.sub(r'(?<=th|st|nd|rd)\s*-\s*','–',re.sub(r'century\s*-\s*','century–',dl))
    yb,ye=int(x['DateBeginYear'] or 0),int(x['DateEndYear'] or 0)
    if acc=='F.120': yb,ye=1175,1299
    y0=(yb+ye)//2; assert 600<y0<=1930 and ye<=1930,(acc,yb,ye)
    rough=not re.fullmatch(r'(c\. )?\d{4}',dl)
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(acc,t); have.add(key(t,artist))
    med=x['Medium'].strip(); med=med[0].upper()+med[1:]
    dim=x['Dimensions'].strip()
    coll=x['CollectionID']
    if 'MSS' in coll or acc.startswith(('W.','36.10')): mm='Scroll & Paper'
    elif re.search(r'copper|bronze|brass|gold|silver|wood, lacquer',med,re.I) and not acc.startswith('37.'): mm='Sculpture & Metalwork'
    else: mm='Painting'
    url='https://art.thewalters.org/images/art/'+o['f']
    cw,ch=o['wh']; ar=round(cw/ch,3)
    n+=1; vid=f'VAULT-{n}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg[0],'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':reg[1],'macroMedium':mm,
      'sourceUrl':src,'museum':'Walters Art Museum, Baltimore','note':'','noteSource':src,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' walters art museum baltimore')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Walters Art Museum, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':url,'highResUrl':url}
    if dim: rec['dimensions']=dim
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's provenance policy of 30 Nov: a museum-owned, shown, freely released work comes in without early paperwork unless returned, seized or in a criminal case). "
          f"Title, date, medium and size from the Walters' open-data record ({acc}, github.com/WaltersArtMuseum/api-thewalters-org); the museum's rights page says it has adopted CC0 for its digital images. "
          f"Provenance on the record: {x['Provenance'].strip()[:400]} Screened for the dealers and cases named in the policy: none. "
          f"The record names no painter or maker beyond {'; '.join(n_ for n_ in names if n_) or 'nothing'} (a culture label, the text's author or a name without a role); culture on the record: {x['Culture'] or coll}.")
    if dl!=dl0: note+=f" Holder's date line: {dl0}."
    if rough: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    if acc=='F.120': note+=" The record's year fields are empty; the timeline year is placed from its date line."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    rec['auditNote']=note+" Image looked at in the museum's own file, in Paul's Chrome."
    d.append(rec); added.append((vid,acc,t[:40],dl,y0,mm[:6],reg[0][:10],ar)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=Image.open(f'{RD}/crops/{acc}.png').convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x_) for x_ in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/walters_prov.jsonl','w').write('\n'.join(json.dumps(x_,ensure_ascii=False) for x_ in desc)); print('APPLIED')
