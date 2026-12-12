# Missing-and-free round from the persona tests (12 Dec 2026, overnight). Six famous paintings people search for, via Commons (PD-Art).
# Labels from each painting's Wikipedia infobox (en, or fr where en uses Wikidata); licence read from each Commons file page.
import json,sys,shutil
from PIL import Image
APPLY='--apply' in sys.argv
R='/home/user/artchive'; P=R+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
U=json.load(open('/home/claude/r200/U.json'))
W=[ # key,title,artist,date,year,era,region,museum,dims,wp,subj,mood,see,tags,aliases,lic
 ('west','The Death of General Wolfe','Benjamin West','1770',1770,'1650–1800','England','National Gallery of Canada, Ottawa','151 × 213 cm','https://en.wikipedia.org/wiki/The_Death_of_General_Wolfe','Rebellion & War','Melancholy',
  'A dying general in red lies in the arms of officers under a stormy sky and a torn flag; a Native warrior sits in thought at the left and a messenger runs up with news of the battle. Feel: grave, staged, heroic.',
  'general wolfe quebec 1759 plains of abraham seven years war death battle british army flag','Death of Wolfe','PD-Art (Commons file page)'),
 ('durand','Kindred Spirits','Asher Brown Durand','1849',1849,'1800–1920','United States','Crystal Bridges Museum of American Art, Bentonville, Arkansas','116.8 × 91.4 cm','https://en.wikipedia.org/wiki/Kindred_Spirits_(painting)','Mirrors & Gardens','Sublime',
  'Two men stand on a rock ledge over a gorge in the Catskills, framed by a leaning tree, with a waterfall and blue hills beyond. Feel: hushed, golden, reverent.',
  'thomas cole william cullen bryant hudson river school catskills kaaterskill clove gorge waterfall landscape friends','','PD-Art (Commons file page)'),
 ('klimt','Hope II','Gustav Klimt','1907–1908',1907,'1800–1920','Austria','Museum of Modern Art, New York','110.5 × 110.5 cm','https://en.wikipedia.org/wiki/Hope_II','Gods & Cosmos','Tender',
  'A pregnant woman with bowed head stands in a robe of gold, red and patterned circles, a skull at her belly and three women praying at her feet, on a dark green-gold ground. Feel: hushed, ornate, uneasy.',
  'pregnant pregnancy mother vienna secession gold pattern skull hope vision','Die Hoffnung II, Vision','PD-Art-two-auto (Commons file page)'),
 ('sorolla','Walk on the Beach','Joaquín Sorolla y Bastida','1909',1909,'1800–1920','Spain','Sorolla Museum, Madrid','205 × 200 cm','https://en.wikipedia.org/wiki/Walk_on_the_Beach','Sea & Storms','Tender',
  'Two women in long white dresses walk along a sunny beach in the wind, one holding a straw hat, their veils and skirts blowing, the sea behind. Feel: bright, breezy, light.',
  'beach seaside valencia white dress women wind summer sun parasol paseo a orillas del mar','Strolling along the Seashore, Paseo a orillas del mar','PD-Art (Commons file page)'),
 ('monetw','Women in the Garden','Claude Monet','c. 1866',1866,'1800–1920','France','Musée d\'Orsay, Paris','255 × 205 cm','https://en.wikipedia.org/wiki/Women_in_the_Garden','Mirrors & Gardens','Tender',
  'Four women in full white and striped summer dresses gather flowers in a sunlit garden, one seated on the grass with a parasol, a path curving away under the trees. Feel: sunny, fresh, still.',
  'impressionism garden women dresses flowers summer camille doncieux plein air','Femmes au jardin','PD-Art (Commons file page)'),
 ('monetp','Poppies','Claude Monet','1873',1873,'1800–1920','France','Musée d\'Orsay, Paris','50 × 65 cm','https://fr.wikipedia.org/wiki/Les_Coquelicots','Mirrors & Gardens','Tender',
  'A sloping summer field scattered with red poppies under a cloudy sky, a woman with a parasol and a child walking through it in the foreground and again higher up. Feel: warm, drifting, light.',
  'impressionism poppy field red poppies argenteuil summer meadow woman parasol child','Les Coquelicots, Poppy Field, Wild Poppies near Argenteuil','PD-Art (Commons file page)'),
]
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]
titles={(w.get('title','').lower(),w.get('artist','')) for w in d}
for k,t,a,dl,y,era,reg,mus,dim,wp,subj,mood,see,tags,al,lic in W:
    assert (t.lower(),a) not in titles, t
    im=Image.open(f'/home/claude/r200/im/{k}.jpg'); n+=1; vid=f'VAULT-{n}'
    rec={'id':vid,'itemType':'art','title':t,'artist':a,'dateLabel':dl,'yearNum':y,'eraBucket':era,'graphicForm':'Full-Bleed Color','region':reg,'medium':'Oil on canvas',
      'subjectShort':subj,'emotionShort':mood,'macroRegion':'Americas' if reg=='United States' else 'Europe','macroMedium':'Painting','sourceUrl':wp,'museum':mus,'dimensions':dim,
      'imageUrl':U[k]['thumb'],'highResUrl':U[k]['orig'],'note':'','labelOnly':True,'iconicScore':220,'audit':'verified','grow':'missing','rightsTier':'free',
      'searchTags':(tags+' '+t.lower())[:400],'seeText':see,'ar':round(im.size[0]/im.size[1],3),
      'auditNote':f"Missing-and-free round, 12 Dec 2026: named as missing by the persona tests of 11 Dec. Title, maker, date, medium, size and holder from the painting's Wikipedia infobox ({wp}); image is the Commons file {U[k]['file']}, licence {lic}."}
    if al: rec['aliases']=al
    if APPLY: im.copy().resize((500,round(500/rec['ar']))).save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
    d.append(rec); desc.append({'id':vid,'d':see}); print(vid,t,rec['ar'])
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/missing1.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
