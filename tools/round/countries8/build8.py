# Thin-countries lap two, round eight (15 Dec 2026): the Caribbean, Central America and small countries from the Smithsonian's open-access art museums and Cleveland by culture.
# Inputs beside this file: items.json (from make_items.py), ann.txt (key|subject|emotion|score|see|tags|note|evidence;;fragments). IMG is the folder of working images <key>.jpg at site size.
import json,re,sys,os
from PIL import Image
APPLY='--apply' in sys.argv
IMG='/home/claude/cr8/m'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
IT={o['key']:o for o in json.load(open('items.json'))}
A=[l.split('|') for l in open('ann.txt',encoding='utf8').read().split('\n') if l.strip()]
assert len(A)==len(IT) and {l[0] for l in A}==set(IT)
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def MR(r):
    if re.search('Yemen|Oman|Azerbaijan',r): return 'Near East & South Asia'
    if re.search('Luxembourg|Bosnia|Estonia|Bulgaria|Serbia|Albania|France',r): return 'Europe'
    if re.search('Sudan|Angola|Fiji',r): return 'Africa, Oceania & Indigenous Americas'
    return 'Americas'
DL=lambda x: (lambda y: y[0].upper()+y[1:])(x.replace("1800's",'1800s').replace('1700s - 1800s','1700s–1800s').replace('1700s-1800s','1700s–1800s'))
GF={'Sculpture & Metalwork':'3D Totem & Silhouette','Craft & Object':'3D Totem & Silhouette','Print & Woodcut':'Line & Cut'}
blob=s
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
WHY={'si':"chosen by eye from the Smithsonian Open Access API (CC0 images from its art and history museums, asked by place)",'cma':"chosen by eye from the Cleveland Museum of Art's open-access records, asked by culture"}
EXTRA={'si23':" Filed under Haiti: the sitter was born there and the museum gives Haiti as the cultural place; the photograph was taken in Baltimore.",
 'si218':" The record names Jamaica and Nassau, Bahamas, as places depicted; filed under the first.",
 'si234':" The record says made in USA, possibly depicting Nassau; filed under the United States rather than guess.",
 'si230':" The designer John Milton (1759–1805) is the medallist, not the poet; the dates are in the maker line so search does not confuse them.",
 'si377':" The record's second photograph (NMAfA-D20000084) is used because it shows the flag with its script upright.",
 'si357':" The museum's photograph shows the knife with its matching fork; the record is the knife's.",
 'cm29':" Filed under France, where the site files Soutine's other pictures. Soutine died in 1943.",
 'si0':" Hart died in 1933; the print was made in 1924.",'si229':" Hart died in 1933; the print was made in 1923.",
 'si345':" J. André Smith was an official artist of the American Expeditionary Forces; the sketch came to the museum from the War Department.",'si348':" J. André Smith was an official artist of the American Expeditionary Forces; the sketch came to the museum from the War Department.",
 'si349':" Peixotto died in 1940; made as an official artist of the American Expeditionary Forces.",'si352':" Peixotto died in 1940; made as an official artist of the American Expeditionary Forces."}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
for l in A:
    key,sj,emo,score,see,tags,note,fr=l; o=IT[key]
    assert o['sourceUrl'] not in blob and o.get('ids','\0') not in blob and (o['src']!='cma' or o['acc']+'/' not in blob),('already on site',key)   # the Kuressaare gloves were caught here and dropped
    assert re.search('CC0|Public domain|No known copyright',o['rightsLine']),(key,o['rightsLine'])
    t=o['title']; artist=o['artist']; assert nk(t,artist) not in KEYS,(key,t); KEYS.add(nk(t,artist))
    mm=o['mm']; im=Image.open(f'{IMG}/{key}.jpg'); vid=f'VAULT-{nid}'; nid+=1; y=o['year']
    med=o['medium']; med=med[0].upper()+med[1:] if med else ''
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':DL(o['dateLabel']),'yearNum':y,'eraBucket':era(y),'graphicForm':GF.get(mm,'Full-Bleed Color'),'craftSpec':'','region':o['region'],
       'medium':med,'subjectShort':SUBJ[sj],'emotionShort':emo,'macroRegion':MR(o['region']),'macroMedium':mm,
       'imageUrl':o['imageUrl'],'highResUrl':o['highResUrl'],'sourceUrl':o['sourceUrl'],'museum':o['museum'],
       'iconicScore':int(score),'searchTags':(f"{tags}, {t.lower()} {o['museum'].lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries8',
       'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.' if o['src']=='si' else 'Public domain. Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    if o['dims']: w['dimensions']=re.sub(r'^(Overall|H x W(?: x D)?(?: \([^)]*\))?|H x diam\.|L x W x D|sheet and image|sheet|image|plate|Diameter|Average|H): ','',o['dims'])
    if t!=o['title0']: w['titleOriginal']=o['title0']
    w['auditNote']=(f"Thin-countries lap two, round eight, 15 Dec 2026: {WHY[o['src']]}, for countries the site holds little or nothing from. Title, date, medium and size from the holder's own record ({o['acc']}; {o['credit']}). The holder's rights line: {o['rightsLine']}; the free tier rests on that mark: take down at once if a rights holder asks. "
        +(f"Holder's names: {o['names']}. " if o.get('names') else "No maker named by the holder. ")+(f"Holder's culture: {o['culture']}. " if o.get('culture') else '')
        +(f"The year used for the timeline ({y}) is a rough placing within the holder's date ({o['dateLabel']}). " if str(abs(y)) not in o['dateLabel'] else '')
        +(f"The holder's title is \"{o['title0']}\"; a place, date or number was added, or the capitals set, so the site does not fold it into another work of the same name. " if t!=o['title0'] else '')
        +(f"The picture is cropped to the work inside its mount or card (IIIF region pct:{','.join(str(x) for x in o['crop'])} of the holder's file). " if o.get('crop') else '')
        +"Image looked at on a contact sheet and again larger."+EXTRA.get(key,''))
    out.append(w); desc.append({'id':vid,'d':see})
    src=o['text']; open(f'w/src/{vid}.txt','w',encoding='utf8').write(src)
    tt=re.sub(r'\s+',' ',src); ev=[]
    for x in fr.split(';;'):
        x=re.sub(r'\s+',' ',x).strip(); p=tt.find(x)
        if p<0: print('MISSING',key,x); continue
        m=re.match(r'.*?[.!?](?=\s|$)',tt[p+len(x)-1:]); ev.append(tt[p:p+len(x)-1+(m.end() if m else 0)][:400])
    if len(note.split())>66: print('LONG',key,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>26: print('SENT',key,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable',note+see,re.I): print('WORD',key)
    notes[vid]={'note':note.strip(),'ev':ev,'src':o['sourceUrl']}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump([(w['id'],w['title'],w['artist'],w['dateLabel'],w['yearNum'],w['region'],w['macroMedium'],w.get('dimensions')) for w in out],open('dry.json','w'),ensure_ascii=False,indent=0)
print(len(out),out[0]['id'],out[-1]['id'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open('/home/claude/vis/desc/countries8.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
