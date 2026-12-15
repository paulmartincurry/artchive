# Thin-countries lap two, round six (15 Dec 2026): Kenya from the Library of Congress (Matson collection, 1936), Senegal from the New York Public Library.
# Inputs: ../loc/<item>.json (LoC item records), ../ny/<imageID>.json (NYPL MODS), ../kv/c<item>.jpg and ../sv/c<imageID>.jpg (the crops, looked at)
import json,re,sys,os
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
def era(y): return '1800–1920' if y<=1920 else '1920–Now'
AF='Africa, Oceania & Indigenous Americas'
MAT=" It belongs to the East Africa photographs the Matson Photo Service made in 1936 on an Imperial Airways flight that followed the Nile to Lake Victoria."
K=[ # item, matpc path, crop, title, region, subj, mood, score, see, tags, note, fragments
('2019691655','00300/00384',[0.10,0.07,0.92,0.92],'Mount Kenya, Snow-capped, No. 8411','Mount Kenya, Kenya','Sea & Storms','Sublime',150,"Black and white photograph of flat-topped acacia trees on open grassland, with the snowy peak of Mount Kenya showing above a band of cloud. Feel: wide, still, far-off.","mount kenya, acacia, savanna, snow, kenya, landscape, matson, photograph",
 "Mount Kenya's snow-capped peak shows above a band of cloud, behind flat-topped acacias on open grassland. The Matson Photo Service took it with a telephoto lens in 1936, on a glass dry plate.","Snow-capped, telephoto;;glass, dry plate;;[1936]"),
('2019691624','00300/00386',[0.09,0.05,0.95,0.93],'Mount Kenya, Snow-capped, No. 8413','Mount Kenya, Kenya','Sea & Storms','Sublime',151,"Black and white photograph of the jagged peak of Mount Kenya over a dark ridge, with a line of pale, glowing trees on the plain below. Feel: stark, luminous, quiet.","mount kenya, peak, mountain, kenya, landscape, matson, photograph, infrared",
 "The peak of Mount Kenya rises over a dark ridge, with a line of pale trees on the plain below. It was taken with a telephoto lens in 1936."+MAT,"Snow-capped, telephoto;;taken on a flight with Imperial Airways on a World Trunk route following the Nile;;[1936]"),
('2019708340','17500/17563',[0.06,0.08,0.94,0.90],'Rift Valley, Sunset Scene','Rift Valley, Kenya','Sea & Storms','Yearning',152,"Black and white photograph of a single tall tree beside a curving dirt track, the low sun glowing through mist over a plain dotted with small trees. Feel: hazy, hushed, glowing.","rift valley, sunset, tree, mist, road, kenya, landscape, matson, photograph",
 "A single tree stands beside a dirt track as the sun sinks into mist over the Rift Valley. The Matson Photo Service made the negative in Kenya in 1936, on nitrate film.","Rift Valley and en route to Nairobi. Sunset scene;;negative : nitrate;;[1936]"),
('2019708341','17500/17564',[0.07,0.07,0.93,0.92],'Rift Valley, Sunset along the Escarpment','Rift Valley, Kenya','Sea & Storms','Melancholy',149,"Black and white photograph of the sun setting behind a bar of low cloud beyond a dark sloping hillside, with a valley fading into haze below. Feel: dusky, wide, calm.","rift valley, sunset, escarpment, hillside, kenya, landscape, matson, photograph",
 "The sun sets behind low cloud beyond a dark hillside, seen from the escarpment of the Rift Valley on the way to Nairobi. The negative dates from 1936."+MAT,"Sunset scene along the escarpment;;[1936];;taken on a flight with Imperial Airways"),
('2019708345','17500/17568',[0.10,0.10,0.91,0.89],'Kikuyu Girl on the Road to Nairobi','Kenya (road to Nairobi)','Mirrors & Gardens','Resolve',153,"Black and white photograph of a young woman smiling sideways at the camera on a grassy roadside, one hand raised to her head, wearing big hoop earrings, layers of bead necklaces and bangles, with a dark bundle on her back. Feel: sunlit, lively, direct.","kikuyu, woman, portrait, beads, earrings, kenya, nairobi, matson, photograph",
 "A young Kikuyu woman smiles at the camera on the road to Nairobi, one hand raised to her head. She wears large hoop earrings, bead necklaces and bangles, and carries a load on her back. The photographer's catalogue calls her a Kikuyu girl and does not name her. The picture was taken in 1936.","Kikuyu girl on road to Nairobi;;[1936]"),
('2019708385','17600/17608',[0.09,0.08,0.92,0.94],'Woman Picking Coffee with a Baby on Her Back','Kenya','Mirrors & Gardens','Resolve',151,"Black and white photograph of a woman in a white wrap picking coffee cherries from a leafy bush, a baby tied to her back looking out at the camera. Feel: close, busy, tender.","coffee, picking, plantation, woman, baby, kenya, work, matson, photograph",
 "A woman picks coffee from a bush with a baby tied to her back in a white cloth. The picture was taken close up on a plantation in Kenya in 1936. The catalogue does not name her.","Plantations in Kenya Colony;;picking coffee with baby on her back. Close up;;[1936]"),
('2019708413','17600/17636',[0.10,0.10,0.91,0.94],'Cattle Herder in Namanga Forest','Namanga, Kenya','Mirrors & Gardens','Resolve',150,"Black and white photograph of a tall, slim herder standing barefoot in a grassy clearing, smiling, wrapped in a cloth and holding a spear and sticks. Feel: upright, easy, sunlit.","herder, cattle herder, namanga, maasai, spear, kenya, portrait, matson, photograph",
 "A cattle herder stands smiling in a clearing in Namanga forest, holding a spear and sticks. The Matson Photo Service photographed him in 1936 in what its catalogue calls the southern game reserve. The catalogue does not name him.","Cattle herder in Namanga forest;;Namanga, southern game reserve;;[1936]"),
('2019708412','17600/17635',[0.06,0.10,0.90,0.93],'A Herd of Cattle in Namanga Forest','Namanga, Kenya','Demons & Beasts','Yearning',149,"Black and white photograph of pale and dark cattle grazing under spreading thorn trees, with the sun breaking through the branches and hills behind. Feel: dappled, slow, warm.","cattle, herd, namanga, thorn trees, kenya, landscape, matson, photograph",
 "Cattle graze under thorn trees in Namanga forest, with the sun behind the branches. The picture was taken in 1936 in what the catalogue calls the southern game reserve of Kenya."+MAT,"A herd of cattle in Namanga forest;;Namanga, southern game reserve;;taken on a flight with Imperial Airways"),
('2019691622','00300/00357',[0.07,0.08,0.93,0.88],"Thomson's Falls",'Thomson\'s Falls, Kenya','Sea & Storms','Sublime',152,"Black and white photograph of a waterfall dropping in two white streams down a dark cliff into a wooded gorge, with trees along the rim under a cloudy sky. Feel: sheer, loud, deep.","thomsons falls, waterfall, gorge, nyahururu, kenya, landscape, matson, photograph",
 "Thomson's Falls drops in two white streams down a dark rock face into a wooded gorge. The Matson Photo Service photographed it in 1936 on a glass dry plate, on the way through the Rift Valley to Nairobi.","The Thomsons Falls;;glass, dry plate;;[1936]"),
('2019691620','00300/00359',[0.09,0.07,0.92,0.91],'In the Rift Valley, Lake Naivasha in the Distance','Rift Valley, Kenya','Demons & Beasts','Sublime',150,"Black and white photograph of a herd of cattle crossing a grassy slope between two gnarled trees, with a wide valley and a far hill under big clouds. Feel: open, breezy, pastoral.","rift valley, lake naivasha, cattle, trees, kenya, landscape, matson, photograph",
 "A herd of cattle crosses a grassy slope between two old trees in the Rift Valley, with Lake Naivasha in the distance. The photographer's caption adds that the place is mentioned in the writings of Rider Haggard. It was taken in 1936.","Lake Naivasha in distance;;Mentioned in the writings of Rider Haggard;;[1936]"),
]
S=[ # imageID, crop, title, titleOriginal, artist, dateLabel, year, region, macroMedium, medium, subj, mood, score, see, tags, note, fragments
('1954718',[0.03,0.02,0.97,0.98],'Cheikh Amadou Bamba','Cheikh Amadou Bamba (Muslim Leader, Senegal)','Maker unknown','Published 1917',1917,'Senegal','Photograph & Film','Photograph, printed in a book','Gods & Cosmos','Resolve',152,"Black and white photograph of a man standing against a wall of wooden planks in a long white robe, his head and the lower half of his face wrapped in a white scarf. Feel: still, veiled, bright against dark.","amadou bamba, cheikh ahmadou bamba, mouride, sufi, senegal, portrait, white robe, photograph",
 "Cheikh Amadou Bamba stands in front of a wooden wall in a white robe, his head and lower face wrapped in a white scarf. The photograph was printed in Paul Marty's study of Islam in Senegal, published in Paris in 1917. Bamba lived from 1852 to 1927. The library files the picture under the Murīdīyah.","Cheikh Amadou Bamba (Muslim Leader, Senegal);;Marty, Paul, 1882-1938;;dateIssued: 1917;;Bāmbā, Aḥmadū, 1852-1927;;Murīdīyah"),
('1266687',[0.01,0.0,0.99,0.875],'Wolof Woman of Cayor, Senegal (Femme Ouolof du Cayor)','Femme Ouolof du Cayor (Sénégal).','Maker unknown','Published 1914',1914,'Cayor, Senegal','Photograph & Film','Photograph, printed in a book','Mirrors & Gardens','Resolve',151,"Black and white photograph of a woman seated in front of a reed fence with a small child on her lap; she wears a checked headwrap, a patterned robe and long necklaces and looks straight at the camera. Feel: steady, close, grave.","wolof, cayor, woman, mother and child, portrait, senegal, headwrap, photograph",
 "A Wolof woman from Cayor sits in front of a reed fence with a small child on her lap. She wears a checked headwrap, a patterned robe and long necklaces. The photograph was printed in Maurice Delafosse's survey of the languages of Africa, published in Paris in 1914. The record does not name her.","Femme Ouolof du Cayor;;Delafosse, Maurice, 1870-1926;;dateIssued: 1914;;Esquisse générale des langues de l'Afrique"),
('1267560',[0.0,0.0,0.985,0.895],'Bridge over the Senegal at Saint-Louis (Brücke über den Senegal bei Saint-Louis)','Brücke über den Senegal bei Saint-Louis.','Maker unknown','1884',1884,'Saint-Louis, Senegal','Print & Woodcut','Engraving','Sea & Storms','Yearning',149,"Engraving of men in a long dugout canoe on calm water, two standing to pole it, with a long low bridge, thatched roofs and palm trees along the far bank. Feel: calm, grey, distant.","saint-louis, senegal river, bridge, canoe, pirogue, engraving, senegal, travel book",
 "Men cross the Senegal River in a long canoe, two of them standing to pole it. Behind them a long bridge leads to Saint-Louis, with roofs and palms along the bank. The engraving illustrated the travel book Timbuktu, published by F. A. Brockhaus in Leipzig in 1884.","Brücke über den Senegal bei Saint-Louis;;dateIssued: 1884;;publisher: F. A. Brockhaus;;Timbuktu; Reise durch Marokko"),
]
def flat(o,p=''):
    out=[]
    if isinstance(o,dict):
        if '$' in o: out.append(p.split('/')[-1]+': '+str(o['$']))
        for k,v in o.items():
            if k!='$': out+=flat(v,p+'/'+k)
    elif isinstance(o,list):
        for v in o: out+=flat(v,p)
    return out
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}; HAVE={w.get('sourceUrl') for w in d}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
pc=lambda c: ','.join(('%g'%round(v*100,2)) for v in (c[0],c[1],c[2]-c[0],c[3]-c[1]))
def ev_for(src,fr,i):
    tt=re.sub(r'\s+',' ',src); ev=[]
    for x in fr.split(';;'):
        x=re.sub(r'\s+',' ',x).strip(); p=tt.find(x)
        if p<0: print('MISSING',i,x); continue
        m=re.match(r'.*?[.!?|](?=\s|$)',tt[p+len(x)-1:]); ev.append(tt[p:p+len(x)-1+(m.end() if m else 0)][:400])
    return ev
def chk(note,i):
    if len(note.split())>66: print('LONG',i,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>26: print('SENT',i,len(sn.split()),sn[:50])
for (it,path,c,t,reg,sj,emo,score,see,tags,note,fr) in K:
    j=json.load(open(f'../loc/{it}.json'))['item']; url=f'https://www.loc.gov/pictures/collection/matpc/item/{it}/'
    assert url not in HAVE and nk(t,'Matson Photo Service') not in KEYS,t; KEYS.add(nk(t,'Matson Photo Service'))
    iid='service:pnp:matpc:'+path.replace('/',':')+'v'; raw=f'https://tile.loc.gov/storage-services/service/pnp/matpc/{path}v.jpg'
    im=Image.open(f'../kv/c{it}.jpg'); vid=f'VAULT-{nid}'; nid+=1
    med='Glass dry plate negative' if 'glass' in j['medium'][0] else 'Nitrate negative'
    rights=re.sub(r'\s+',' ',j.get('rights_advisory') if isinstance(j.get('rights_advisory'),str) else ' '.join(j.get('rights_advisory') or []))
    w={'id':vid,'itemType':'art','title':t,'artist':'Matson Photo Service','dateLabel':'1936','yearNum':1936,'eraBucket':'1920–Now','graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,
       'subjectShort':sj,'emotionShort':emo,'macroRegion':AF,'macroMedium':'Photograph & Film',
       'imageUrl':f'https://tile.loc.gov/image-services/iiif/{iid}/pct:{pc(c)}/1200,/0/default.jpg','highResUrl':f'https://tile.loc.gov/image-services/iiif/{iid}/pct:{pc(c)}/full/0/default.jpg',
       'crop':c,'rawImageUrl':raw,'rawHighResUrl':raw,'sourceUrl':url,'museum':'Library of Congress, Prints and Photographs Division',
       'iconicScore':score,'searchTags':f"{tags}, {t.lower()} library of congress",'isSeed':True,'audit':'verified','grow':'countries6','rights':'Public domain. Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3),
       'auditNote':f"Thin-countries lap two, round six, 15 Dec 2026: chosen by eye from the Library of Congress's G. Eric and Edith Matson Photograph Collection for Kenya, which the site held nothing from. Image and catalogue data from the Library's record ({url}; {j.get('call_number')}); rights statement: {rights} Holder's full title: {j['title']}. The title here is shortened from it. The scan shows the whole negative with its black edge and handwritten caption; it is cropped to the picture (box in crop, the uncropped file in rawImageUrl). The picture is shown the way round the Library's file has it; some of the handwritten captions on these negatives read mirrored and some do not, so the orientation could not be confirmed either way."}
    out.append(w); desc.append({'id':vid,'d':see})
    src=f"Title: {j['title']} | Date: {j.get('created_published')} | Medium: {j.get('medium')} | Maker: {j.get('contributor_names')} | Call number: {j.get('call_number')} | Notes: "+' | '.join(j.get('notes') or [])+f" | Rights: {rights}"
    open(f'w/src/{vid}.txt','w',encoding='utf8').write(src); chk(note,it); notes[vid]={'note':note,'ev':ev_for(src,fr,it),'src':url}
    if APPLY: t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
U=json.load(open('../ny/uuids.json'))
for (iid,c,t,t0,artist,dl,y,reg,mm,med,sj,emo,score,see,tags,note,fr) in S:
    m=json.load(open(f'../ny/{iid}.json'))['nyplAPI']['response']['mods']; url=f'https://digitalcollections.nypl.org/items/{U[iid]}'
    assert url not in HAVE and nk(t,artist) not in KEYS,t; KEYS.add(nk(t,artist))
    im=Image.open(f'../sv/c{iid}.jpg'); vid=f'VAULT-{nid}'; nid+=1
    raw=f'https://iiif.nypl.org/iiif/2/{iid}/full/!960,960/0/default.jpg'
    src=' | '.join(x for x in flat(m) if not re.match(r'(identifier|url|shelfLocator|recordIdentifier|recordContentSource|recordOrigin|languageOfCataloging|recordCreationDate|recordChangeDate)',x))
    book=[x.split(': ',1)[1] for x in flat(m.get('relatedItem',{})) if x.startswith('title: ')]
    w={'id':vid,'itemType':'art','title':t,'titleOriginal':t0,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Full-Bleed Color' if mm.startswith('Photo') else 'Line & Cut','craftSpec':'','region':reg,'medium':med,
       'subjectShort':sj,'emotionShort':emo,'macroRegion':AF,'macroMedium':mm,
       'imageUrl':f'https://iiif.nypl.org/iiif/2/{iid}/pct:{pc(c)}/!960,960/0/default.jpg','highResUrl':f'https://iiif.nypl.org/iiif/2/{iid}/pct:{pc(c)}/max/0/default.jpg',
       'crop':c,'rawImageUrl':raw,'rawHighResUrl':f'https://iiif.nypl.org/iiif/2/{iid}/full/max/0/default.jpg','sourceUrl':url,'museum':'The New York Public Library',
       'iconicScore':score,'searchTags':f"{tags}, {t.lower()} new york public library",'isSeed':True,'audit':'verified','grow':'countries6','rights':'Public domain. Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3),
       'auditNote':f"Thin-countries lap two, round six, 15 Dec 2026: chosen by eye from the New York Public Library Digital Collections for Senegal, which the site held nothing from. Image and catalogue data from the Library's record ({url}, image {iid}); NYPL marks it public domain in the United States, and it was published in {y}. Holder's title: {t0} From: {book[0] if book else ''}. English title by Claude, the holder's kept in titleOriginal. The scan shows the printed page with its caption; it is cropped to the picture (box in crop, the uncropped file in rawImageUrl). The Library's online file is 760 px on its long side, which is the full size offered here."}
    out.append(w); desc.append({'id':vid,'d':see})
    open(f'w/src/{vid}.txt','w',encoding='utf8').write(src); chk(note,iid); notes[vid]={'note':note,'ev':ev_for(src,fr,iid),'src':url}
    if APPLY: t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/p.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'],out[-1]['id']); print(out[0]['imageUrl']); print(out[-1]['imageUrl']); print(open(f"w/src/{out[-3]['id']}.txt").read()[:700])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open('/home/claude/vis/desc/countries6.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
