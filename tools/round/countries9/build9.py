# Thin-countries lap two, round nine (15 Dec 2026): painters for the countries still at nothing or nearly, from Wikidata and Wikimedia Commons.
# Inputs beside this file: items.json (from make_items.py), ann.txt (key|subject|emotion|score|see|tags|note|evidence;;fragments). IMG is the folder of 500 px working images <key>.jpg.
import json,re,sys,os
from PIL import Image
APPLY='--apply' in sys.argv
IMG='/home/claude/cr9/m'
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
IT={o['key']:o for o in json.load(open('items.json'))}
A=[l.split('|') for l in open('ann.txt',encoding='utf8').read().split('\n') if l.strip()]
assert len(A)==len(IT) and {l[0] for l in A}==set(IT),set(IT)^{l[0] for l in A}
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def MR(r): return 'Americas' if r.startswith('Trinidad') else 'Near East & South Asia' if re.match('Azerbaijan|Georgia',r) else 'Europe'
NS={'195':'https://sl.wikipedia.org/wiki/Ivana_Kobilca','287':'https://sl.wikipedia.org/wiki/Anton_A%C5%BEbe'}   # the note's facts come from the Slovene article, not the English one
EXTRA={'17':" Filed under Moldova first: Lochakow was born in Orhei and is described as a Bessarabian painter of the School of Paris, where he worked.",'18':" Filed under Moldova first: Lochakow was born in Orhei and is described as a Bessarabian painter of the School of Paris, where he worked.",
 '49':" Filed under Malta, the maker's own country; the scene is Istanbul, where he lived.",'50':" Filed under Malta, the maker's own country; the scene is Istanbul, where he lived.",
 '6':" Wikidata labels the maker Georgi Donev; the Commons record and the Macedonian article call him Gjorgji Andonov, which is used.",
 '391':" The maker is Kanuty Rusiecki in Polish; the site already files him as Kanutas Ruseckas under Lithuania.",
 '287':" The gallery's title, Zamorka, is an old Slovene word for a Black woman; the English title is Claude's.",
 '61':" The Wikidata image shows the frame; Commons' cropped copy of the same photograph is used.",
 '345':" No dependable date on record: the Commons file name says 1912 and its description 1908; the label says by 1913, the year the maker died.",
 '363':" The Commons record dates it 1896; the English article on Bukovac calls it the 1895 theatre curtain, so the note says the mid-1890s.",
 '169':" The Commons photograph is the uploader's own, offered under CC BY-SA 4.0 beside the public-domain tag for the painting.",'403':" The Commons photograph is the uploader's own, offered under CC BY-SA 3.0; the painting itself is in the public domain (the maker died in 1922).",
 '167':" Medium left off: Commons says oilcloth and Wikidata cardboard.",'171':" The Commons record dates it between 1895 and 1903 in one field and gives none in another; the label says before 1918, the year the maker died."}
blob=s
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
for l in A:
    key,sj,emo,score,see,tags,note,fr=l; o=IT[key]
    assert o['sourceUrl'] not in blob and o['highResUrl'] not in blob and o['q']+')' not in blob,('already on site',key)
    assert re.search('public domain|cc0|cc by',o['lic'],re.I) and o['tag'],(key,o['lic'])
    assert int(o['died'])<1956 and o['year']<1931,(key,'dates')
    t=o['title']; artist=o['artist']; assert nk(t,artist) not in KEYS,(key,t); KEYS.add(nk(t,artist))
    mm=o['mm']; im=Image.open(f'{IMG}/{key}.jpg'); vid=f'VAULT-{nid}'; nid+=1; y=o['year']
    bysa='BY-SA' in o['lic'].upper()
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':o['dateLabel'],'yearNum':y,'eraBucket':era(y),'graphicForm':'Full-Bleed Color','craftSpec':'','region':o['region'],
       'medium':o['medium'],'subjectShort':SUBJ[sj],'emotionShort':emo,'macroRegion':MR(o['region']),'macroMedium':mm,
       'imageUrl':o['imageUrl'],'highResUrl':o['highResUrl'],'sourceUrl':o['sourceUrl'],'museum':o['museum'],
       'iconicScore':int(score),'searchTags':(f"{tags}, {t.lower()} {o['museum'].lower()}")[:400],'isSeed':True,'audit':'verified','grow':'countries9',
       'rights':'Public domain. Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    if not o['medium']: w['mediumBlank']=True
    if o['dims']: w['dimensions']=o['dims']
    if o['title0']: w['titleOriginal']=o['title0']
    w['auditNote']=(f"Thin-countries lap two, round nine, 15 Dec 2026: chosen by eye from Wikidata's paintings by makers of countries the site holds little or nothing from. Title, date, medium and holder from the work's Wikidata record ({o['q']}) and its Wikimedia Commons file ({o['file']}), which carries a public-domain tag ({o['tag']}; Commons' licence line: {o['lic']}). "
        +f"The maker died in {o['died']} (Wikidata), more than 70 years ago, and the work dates from before 1931. "
        +("The English title is Claude's translation of the title on record, which is kept in brackets. " if o['title0'] and '(' in t else '')
        +(f"The year used for the timeline ({y}) is a rough placing within the date on record ({o['dateLabel']}). " if str(y) not in o['dateLabel'] else '')
        +("No holder on record: the picture came to Commons from a sale catalogue or a private collection. " if not o['museum'] else '')
        +f"The picture is Commons' {'960 px rendering' if o['w']>960 else 'own file'} and the full-size link is the original file ({o['w']:,} × {o['h']:,} px). Image looked at on a contact sheet of Commons thumbnails and again larger."+EXTRA.get(key,''))
    out.append(w); desc.append({'id':vid,'d':see})
    src=o['text']; open(f'w/src/{vid}.txt','w',encoding='utf8').write(src)
    tt=re.sub(r'\s+',' ',src); ev=[]
    for x in fr.split(';;'):
        x=re.sub(r'\s+',' ',x.replace('¦','|')).strip(); p=tt.find(x)
        if p<0: print('MISSING',key,x); continue
        m=re.match(r'.*?[.!?](?=\s|$)',tt[p+len(x)-1:]); ev.append(tt[p:p+len(x)-1+(m.end() if m else 0)][:400])
    if len(note.split())>66: print('LONG',key,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>26: print('SENT',key,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli[sz]e|symbolic|stunning|masterpiece|exquisite|remarkable',note+see,re.I): print('WORD',key)
    notes[vid]={'note':note.strip(),'ev':ev,'src':NS.get(key,o['noteSource'])}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump([(w['id'],w['title'],w['artist'],w['dateLabel'],w['yearNum'],w['region'],w['macroMedium'],w.get('dimensions')) for w in out],open('dry.json','w'),ensure_ascii=False,indent=0)
print(len(out),out[0]['id'],out[-1]['id'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open('/home/claude/vis/desc/countries9.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
