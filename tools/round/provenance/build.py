import json,re,sys,os,io,subprocess
from PIL import Image
os.chdir('/home/claude/r81'); exec(open('ann.py').read())
APPLY='--apply' in sys.argv
S=json.load(open('picks3.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'clevelandart' in w.get('sourceUrl','')}
REG=[ # (regex on culture, region, macro)
 (r'Benin Kingdom','Nigeria (Benin Kingdom)','A'),(r'Asante','Ghana (Asante)','A'),(r'Ghana','Ghana (Akan)','A'),
 (r'Angola','Angola (Chokwe)','A'),(r'Congo','Democratic Republic of the Congo','A'),(r"Côte d.Ivoire or Liberia","Côte d'Ivoire or Liberia (Dan)",'A'),
 (r"Côte d.Ivoire","Côte d'Ivoire",'A'),(r'Liberia','Liberia (Mano)','A'),(r'Mali','Mali (Inland Niger Delta)','A'),(r'Sierra Leone','Sierra Leone (Sapi)','A'),
 (r'Sudan','Sudan (Kush, Napatan)','A'),(r'Roman Empire \(Egypt\)','Egypt (Roman)','A'),(r'Egypt','Egypt','A'),
 (r'Paracas','Peru (Paracas)','M'),(r'Tiwanaku','Bolivia (Tiwanaku)','M'),(r'Lambayeque','Peru (Sicán)','M'),(r'Recuay','Peru (Recuay)','M'),(r'Chimú','Peru (Chimú-Inka)','M'),
 (r'Moche','Peru (Moche)','M'),(r'Wari','Peru (Wari)','M'),(r'Cupisnique|Jequetepeque','Peru (north coast)','M'),(r'Chavín','Peru (Chavín)','M'),(r'Nasca','Peru (Nasca)','M'),(r'Inka','Peru (Inka, colonial)','M'),
 (r'Olmec','Mexico (Olmec)','M'),(r'Aztec','Mexico (Aztec)','M'),(r'Teotihuac','Mexico (Teotihuacan)','M'),(r'Panama','Panama','M'),(r'Costa Rica','Costa Rica','M'),
 (r'Copán','Honduras (Maya, Copán)','M'),(r'Maya','Maya (Mexico and Guatemala)','M'),(r'Sinú','Colombia (Sinú)','M'),(r'Cholula|Mixteca','Mexico (Mixteca-Puebla)','M'),
 (r'Veracruz','Mexico (Classic Veracruz)','M'),(r'Jalisco','Mexico (Jalisco)','M'),(r'Acoma','New Mexico (Acoma Pueblo)','M'),(r'Zuni','New Mexico (Zuni Pueblo)','M'),(r'Arizona','Arizona (Pueblo)','M'),
 (r'Tibet','Tibet','E'),(r'Suzhou','China (Suzhou)','E'),(r'China','China','E'),
 (r'Scythian','Western Asia (Scythian)','N'),(r'Hittite','Anatolia (Hittite)','N'),(r'Sarmatian','Iran or Afghanistan (Sarmatian)','N'),(r'Achaemenid','Iran (Achaemenid)','N'),(r'Luristan','Iran (Luristan)','N'),
 (r'Marlik','Iran (Marlik)','N'),(r'Sasanian','Iran (Sasanian)','N'),(r'Nimrud','Assyria (Nimrud)','N'),(r'Parthian','Mesopotamia (Parthian)','N'),(r'Sumerian','Iraq (Sumer)','N'),
 (r'Seljuq|Khurasan','Iran (Khurasan)','N'),(r'Nishapur','Iran (Nishapur)','N'),(r'Iznik','Turkey (Iznik)','N'),(r'^Iran','Iran','N'),
 (r'Rhodian','Greece (Rhodes)','U'),(r'Etruscan','Etruria','U'),(r'Villanova','Etruria (Villanovan)','U'),(r'Taranto|South Italian|Apulian','Southern Italy (Greek)','U'),(r'Attic','Greece (Attic)','U'),
 (r'Boeotia','Greece (Boeotia)','U'),(r'Arcadian','Greece','U'),(r'Alexandria','Egypt (Hellenistic Alexandria)','A'),(r'Greek|Greece','Greece','U'),(r'Italy','Roman Empire','U'),
 (r'Gandhara|Afghanistan or Pakistan','Pakistan (Gandhara)','S'),(r'Cambodia','Cambodia (Angkor)','E'),(r'Thailand','Thailand (Dvaravati)','E'),(r'Ladakh|Western Himalayas','Western Himalayas','S'),
 (r'Nepal','Nepal','S'),(r'Kashmir','India (Kashmir)','S'),(r'Mathura','India (Mathura)','S'),(r'Tamil Nadu|South India|Southern India','India (Tamil Nadu)','S'),(r'Pahari','India (Pahari kingdoms)','S'),
 (r'Bengal','India (Bengal)','S'),(r'Bihar','India (Bihar)','S'),(r'Rajasthan','India (Rajasthan)','S'),(r'Karnataka','India (Karnataka)','S'),(r'Mughal','India (Mughal)','S'),(r'India','India','S'),
]
MACRO={'A':'Africa, Oceania & Indigenous Americas','M':'Americas','E':'East & Inner Asia','N':'Near East & South Asia','S':'Near East & South Asia','U':'Europe'}
def region(c):
    for rx,r,m in REG:
        if re.search(rx,c): return r,MACRO[m]
    raise Exception(c)
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
MM={'Ceramic':'Sculpture & Metalwork','Sculpture':'Sculpture & Metalwork','Metalwork':'Sculpture & Metalwork','Jewelry':'Sculpture & Metalwork','Mask':'Sculpture & Metalwork','Ivory':'Sculpture & Metalwork',
    'Painting':'Painting','Print':'Print & Woodcut','Vessels':'Sculpture & Metalwork','Enamel':'Sculpture & Metalwork','Funerary Equipment':'Sculpture & Metalwork','Furniture and woodwork':'Sculpture & Metalwork',
    'Jade':'Sculpture & Metalwork','Glass':'Sculpture & Metalwork','Stone':'Sculpture & Metalwork','Textile':'Diagram, Cyanotype & Textile','Wood':'Sculpture & Metalwork','Cosmetic Objects':'Sculpture & Metalwork'}
def maker(p):
    c=p['creators']
    if not c: return 'Maker unknown'
    n=[re.sub(r'\s*\((?!name vase).*$','',x['description']).strip() for x in c]
    n=[re.sub(r'\s*\(name vase.*$','',x) for x in n]
    n=[x[0].upper()+x[1:] for x in n]
    return ' and '.join(n)
def fdate(t):
    t=re.sub(r'(?<=[\ds])-(?=[\dce])','–',t)
    return re.sub(r'\bca?\.\s','c. ',t)
BENIN={'1938.6':'The head was in the royal palace of Ọba Ovọnramwẹn in Benin City and was brought to Europe after the British attack on the city in 1897. It passed through dealers in London and Paris, and the Cleveland Museum of Art bought it from Louis Carré in Paris in 1938.',
 '1953.425':'The plaque belonged to Ọba Ovọnramwẹn in the royal palace at Benin City until the British attack on the city in 1897, and may then have been owned by Admiral Sir Harry Rawson, who led the attack. The Cleveland Museum of Art bought it from John Wise Ltd., New York.',
 '1999.1':'The plaque was taken from the royal palace at Benin City after the British attack in 1897 and sent to England by Sir Ralph Moor. It went to the British Museum, which sold it through an agent in 1950. The Cleveland Museum of Art bought it in 1999.'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('img',exist_ok=True)
for i,p in enumerate(S):
    if i in DROP: continue
    subj,mood,see,tags,score=A[i]
    acc=p['acc']; assert acc not in srcs,acc
    t=re.sub(r'\s+',' ',p['title']).strip(); artist=maker(p)
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    y0,y1=int(p['y0']),int(p['y1']); assert y1<=1930,(i,p['date']); ym=(y0+y1)//2
    reg,mac=region(p['culture'])
    dl=fdate(p['date'])
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if MM[p['type']].startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':p['tech'] or '','subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':MM[p['type']],
      'imageUrl':p['web'],'highResUrl':p['print'] or p['web'],'sourceUrl':p['url'],'museum':'Cleveland Museum of Art','note':'','noteSource':p['url'],'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' cleveland').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if p['meas']: rec['dimensions']=p['meas'].split(';')[0].strip()
    if not rec['medium']: rec['mediumBlank']=True
    if acc in BENIN: rec['note']=BENIN[acc]; rec['labelOnly']=False
    prov=' / '.join(re.sub(r'\s+',' ',x.get('description') or '').strip() for x in p['prov'])
    note=(f"Provenance round, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including colonial-era seizures and antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Title, culture, date, medium and size from the Cleveland Museum of Art's open-access record ({acc}, CC0); on view ({p['loc']}). "
          f"Culture as the record gives it: {p['culture']}. Holder's provenance: {prov[:900]}.")
    if dl!=p['date']: note+=f" Holder's date line: {p['date']}."
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    if acc in BENIN: note+=" The note states how the work left Benin City, from the holder's own provenance, as the 30 Nov policy asks."
    rec['auditNote']=note+" Image looked at in the holder's own file."
    im=Image.open(f"th/{p['id']}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,acc,t[:40],reg,dl)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/prov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
