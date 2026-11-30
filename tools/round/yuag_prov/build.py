# Yale University Art Gallery provenance re-pull, 30 Nov 2026: Javanese gold and bronzes and a Timor club the 29 Nov round left out (owned works only; promised gifts and loans, ILE numbers, stay out because the gallery does not own them yet). Reads /home/claude/r89.
import json,re,sys
from PIL import Image
APPLY='--apply' in sys.argv; RD='/home/claude/r89'
MG='Mirrors & Gardens'; GD='Gods & Cosmos'; DB='Demons & Beasts'; SD='Skulls & Death'; RW='Rebellion & War'
S='Sublime'; Y='Yearning'; R='Resolve'; M='Melancholy'; F='Fury'; H='Dark Humor'
A={37:(MG,S,'A gold ornament of a ribbon bent into undulating waves. Feel: fluid, gleaming, simple, precious.','java gold ornament ribbon',170),
 38:(DB,S,'A gold ear ornament of a crowned Garuda, wings and tail swirling. Feel: ornate, gleaming, mythic, fierce.','java gold garuda ear ornament',190),
 48:(MG,S,'A gold ear ornament of curling scrolls and flames. Feel: ornate, gleaming, delicate, precious.','java gold ear ornament',170),
 49:(MG,S,'A small gold ornament of a cone and a bud set with stones. Feel: delicate, precious, gleaming, crafted.','java gold ornament bud',160),
 50:(GD,S,'A gold pendant of a seated teacher with a flame halo. Feel: gleaming, sacred, delicate, precious.','java gold guru pendant',180),
 75:(MG,S,'A gold lid for a water vessel, domed and stepped like a small temple roof. Feel: gleaming, ordered, precious, calm.','java gold kendi lid',175),
 77:(MG,S,'A gold lime container chased with lotus petals. Feel: gleaming, refined, precious, calm.','java gold lime container lotus',175),
 78:(DB,S,'A gold spout shaped as a makara, a sea monster with curling snout. Feel: fierce, gleaming, mythic, ornate.','java gold makara spout',185),
 80:(DB,F,'A gold rattle shaped as the grinning face of the kala demon. Feel: grotesque, fierce, gleaming, potent.','java gold kala demon rattle',190),
 84:(GD,S,'A tall repoussé gold finial covered in tiers of ornament. Feel: ornate, gleaming, sacred, tall.','java gold finial repousse',175),
 85:(DB,F,'A gold kris handle shaped as a crouching demon with bulging eyes. Feel: fierce, gleaming, grotesque, potent.','java gold kris handle demon',190),
 87:(GD,S,'A round gold pendant stamped with a coin design. Feel: gleaming, simple, ancient, precious.','java gold coin pendant',165),
 88:(DB,S,'A gold pendant shaped as a tortoise with a patterned shell. Feel: gleaming, playful, precious, ancient.','java gold tortoise pendant',175),
 92:(GD,S,'A thin crescent of gold incised with fine ornament, worn on the head. Feel: radiant, delicate, regal, precious.','java gold crescent head ornament',180),
 96:(GD,S,'A small gold temple model with stepped roof and spire. Feel: gleaming, ordered, sacred, delicate.','java gold temple model',185),
 107:(DB,S,'A thin gold votive sheet cut as a tortoise. Feel: delicate, gleaming, simple, sacred.','java gold votive offering tortoise',165),
 116:(SD,M,'A thin hammered gold mask of a calm face with closed eyes. Feel: eerie, serene, gleaming, ancient.','java gold funeral mask',200),
 117:(GD,S,'A bronze four-armed bodhisattva standing on a lotus with a halo. Feel: serene, graceful, sacred, ancient.','java bronze padmapani bodhisattva',185),
 118:(GD,S,'A bronze Buddha standing on a lotus under a small parasol. Feel: serene, upright, sacred, ancient.','java bronze buddha parasol',180),
 121:(GD,S,'A bronze Buddha standing in an arched niche flanked by two bodhisattvas. Feel: ordered, serene, sacred, ancient.','java bronze buddha triad',190),
 122:(GD,S,'A gilt bronze Buddha seated in meditation before a dark halo. Feel: radiant, calm, sacred, golden.','java bronze seated buddha',185),
 123:(GD,Y,'A bronze female bodhisattva seated at ease on a lotus. Feel: graceful, serene, sacred, warm.','java bronze female bodhisattva',180),
 124:(GD,S,'A bronze Avalokiteshvara seated on a throne with a pointed back. Feel: serene, ordered, sacred, ancient.','java bronze avalokitesvara',180),
 125:(GD,S,'A gold cone-shaped cover for the crown of a Buddha, covered in tiny bumps. Feel: gleaming, strange, sacred, precious.','java gold usnisha cover',185),
 126:(DB,F,'A gold torque hung with gold tiger claws. Feel: fierce, gleaming, regal, wild.','java gold tiger claw necklace',190),
 127:(MG,S,'A gold ring set with a double lotus. Feel: gleaming, refined, precious, calm.','java gold lotus ring',165),
 129:(RW,F,'A metal club head with spiked flanges, green with age. Feel: brutal, ancient, strange, heavy.','timor club metal',175),
 130:(GD,R,'A painted leather shadow puppet of the hero Bima with long arms and a gilded body. Feel: proud, intricate, theatrical, bold.','wayang kulit bima shadow puppet',190),
 131:(GD,S,'A painted leather shadow puppet of Kresna with a dark face and gilded costume. Feel: elegant, intricate, theatrical, regal.','wayang kulit kresna shadow puppet',185)}
R0={r['i']:r for r in json.load(open(f'{RD}/rec.json'))}
Pw='/home/claude/artchive/data/works.js'; s=open(Pw,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def yr(t):
    t=t.replace('–','-'); bce='B.C.' in t
    m=re.search(r'(\d+)(?:st|nd|rd|th)?(?: century)?\s*(?:to|-)\s*(\d+)(?:st|nd|rd|th) century',t)
    if m: return (int(m.group(1))+int(m.group(2)))*50-50
    m=re.search(r'(\d+)(?:st|nd|rd|th) century',t)
    if m: y=(int(m.group(1))-1)*100+50; return y+30 if 'late' in t else y
    if 'millennium' in t: return 200
    m=re.search(r'(\d{3,4})',t); return int(m.group(1))
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in sorted(A):
    r=R0[i]; md=r['md']; subj,mood,see,tags,score=A[i]
    assert md['Copyright Statement'][0]=='Public domain' and not md['Object Number'][0].startswith('ILE')
    t=md['Title'][0]; artist='Maker unknown'; acc=md['Object Number'][0]
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    dl=md['Date'][0].replace('ca.','c.'); dl=dl[0].upper()+dl[1:] if not dl.startswith('c.') else dl; ym=yr(dl) if i!=116 else -150
    if i==116: dl='500 BCE–200 CE'
    reg='Indonesia (Java)' if md.get('Culture',[''])[0] in ('Java','Yogyakarta') else 'Indonesia (Timor)'
    if md.get('Culture',[''])[0]=='Yogyakarta': reg='Indonesia (Java, Yogyakarta)'
    svc=r['svc']; n0+=1; vid=f'VAULT-{n0}'; url=f"https://artgallery.yale.edu/collections/objects/{r['id']}"
    med=md.get('Medium',[''])[0]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':'Ancient & Medieval' if ym<1400 else '1400–1650' if ym<1650 else '1800–1920','graphicForm':'3D Totem & Silhouette','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'East & Inner Asia','macroMedium':'Sculpture & Metalwork',
      'imageUrl':f'{svc}/full/1200,/0/default.jpg','highResUrl':f'{svc}/full/full/0/default.jpg','sourceUrl':url,'museum':'Yale University Art Gallery, New Haven','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' yale university art gallery')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Yale University Art Gallery, Open Access). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if md.get('Dimensions'): rec['dimensions']=re.sub(r'.*\(([^)]*cm)\).*',r'\1',md['Dimensions'][0])
    if not med: rec['mediumBlank']=True
    rec['auditNote']=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including antiquities without early paperwork; returned, seized or criminal-case objects stay out). "
        f"The 29 Nov Yale round left out the Javanese gold and the Indo-Pacific gallery's archaeological pieces; this pass takes the ones the gallery owns ({acc}; {md.get('Creditline',[''])[0]}), and leaves out the promised gifts (ILE numbers), which it does not own yet. "
        f"Title, date, culture, medium and size from the gallery's IIIF manifest; copyright statement Public domain. Holder's culture: {md.get('Culture',[''])[0]}. The year used for the timeline ({ym}) is a rough placing within that date. Image looked at on a contact sheet.")
    im=Image.open(f"{RD}/th/{r['id']}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],dl,ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY: v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(Pw,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/yuagprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
