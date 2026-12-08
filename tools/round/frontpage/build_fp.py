import json,re,sys,os,subprocess,time
from PIL import Image
import numpy as np
APPLY='--apply' in sys.argv
F=[
('trib12','New-York Tribune','16 April 1912',1912,'New-York Tribune, 16 April 1912: 1,340 Perish as Titanic Sinks','Skulls & Death','Dread','titanic sinking 1912 front page newspaper headline iceberg shipwreck map','A newspaper front page under a two-line banner headline, with a drawn map of the North Atlantic showing the Titanic and the liners steaming to her, and photographs of her captain and the ship below. Feel: stark, urgent, grey, crowded.'),
('eveworld12','The Evening World (New York)','15 April 1912',1912,'The Evening World, 15 April 1912, final edition: Disabled Ship Under Tow After Hitting Big Iceberg','Skulls & Death','Dread','titanic 1912 front page newspaper headline wrong report towed halifax evening world','A newspaper front page with a banner above the masthead and a large photograph of the Titanic\'s bow, under headlines that have the ship in tow. Feel: loud, black, mistaken, tense.'),
('trib15','New-York Tribune','8 May 1915',1915,'New-York Tribune, 8 May 1915: 1,300 Die as Lusitania Goes to Bottom','Rebellion & War','Dread','lusitania 1915 front page newspaper headline torpedo world war i','A newspaper front page with a three-line italic banner headline over a large photograph of the four-funnelled Lusitania at sea. Feel: grave, grey, heavy, shocked.'),
('trib18','New-York Tribune','11 November 1918',1918,'New-York Tribune, 11 November 1918, 6 a.m. extra: Germany Has Surrendered','Rebellion & War','Resolve','armistice 1918 front page newspaper headline extra world war i ends','A newspaper front page marked Extra, 6 A.M., its two-line banner headline in heavy capitals across eight columns of grey type. Feel: plain, huge, relieved, grey.'),
('star27','The Sunday Star (Washington)','22 May 1927',1927,'The Sunday Star, 22 May 1927: Paris Wildly Acclaims Lindbergh','Mirrors & Gardens','Sublime','lindbergh 1927 front page newspaper headline paris transatlantic flight aviation','A newspaper front page with a one-line banner headline, stacked sub-headlines down the left and a political cartoon at upper right. Feel: jubilant, busy, black, crisp.'),
]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]
for key,paper,date,y,title,subj,mood,tags,see in F:
    j=json.load(open(f'/home/claude/r193/ca/{key}.json')); pg=[p for p in j['page'] if p.get('mimetype')=='image/jp2'][0]; W,H=pg['width'],pg['height']
    base=pg['info'].replace('/info.json','')
    im=Image.open(f'/home/claude/r193/ca/{key}.jpg').convert('L'); a=np.asarray(im).astype(float); h,w=a.shape
    cols=np.where(a.mean(0)>110)[0]; rows=np.where(a.mean(1)>110)[0]
    x0,x1,y0,y1=cols[0]/w,(cols[-1]+1)/w,rows[0]/h,(rows[-1]+1)/h
    crop=(x1-x0<0.985 or y1-y0<0.985)
    reg=f'pct:{x0*100:.2f},{y0*100:.2f},{(x1-x0)*100:.2f},{(y1-y0)*100:.2f}' if crop else 'full'
    cw=int(W*(x1-x0)) if crop else W; ch=int(H*(y1-y0)) if crop else H
    img=f'{base}/{reg}/1200,/0/default.jpg'; hi=f'{base}/{reg}/pct:50/0/default.jpg'
    src=j['resource']['url']+'?sp=1'
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':title,'artist':paper,'dateLabel':date,'yearNum':y,'eraBucket':'1800–1920' if y<=1920 else '1920–Now','graphicForm':'Full-Bleed Color','craftSpec':'','region':'United States (New York)' if 'New' in paper else 'United States (Washington, D.C.)',
      'medium':'Newspaper front page (letterpress and halftone on newsprint), from the library\'s microfilm','subjectShort':subj,'emotionShort':mood,'macroRegion':'Americas','macroMedium':'Print','imageUrl':img,'highResUrl':hi,'sourceUrl':src,
      'museum':'Library of Congress, Chronicling America, Washington','note':'','iconicScore':215,'searchTags':tags,'isSeed':True,'audit':'verified','grow':'frontpage',
      'rights':'The Library of Congress believes the newspapers in Chronicling America are in the public domain or have no known copyright restrictions; this issue is over 95 years old.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(cw/ch,3),
      'auditNote':f"Headlines round, 8 Dec 2026: front pages printed before 1931, to stand beside the headline cards in the writing. The Library of Congress's scan of page 1 (Chronicling America, {src}), made from microfilm; title is the paper, the date and the page's main headline, read from the page. Maker is the newspaper. "+("Trimmed to the page by an IIIF region (the microfilm frame's dark border left off). " if crop else '')+"Screen file 1,200 px wide; the full-size link is the scan at half size (the full scan is "+f"{W} × {H} px). Image looked at."}
    if crop: rec['crop']=[round(x0,4),round(y0,4),round(x1,4),round(y1,4)]; rec['rawImageUrl']=f'{base}/full/1200,/0/default.jpg'; rec['rawHighResUrl']=f'{base}/full/pct:50/0/default.jpg'
    print(vid,title[:60],reg,rec['ar'])
    if APPLY:
        fn=f'/home/claude/vis/img/{vid}.jpg'
        subprocess.run(['curl','-s','-m','120',f'{base}/{reg}/!500,500/0/default.jpg','-o',fn]); time.sleep(4); Image.open(fn).verify()
        subprocess.run(['curl','-s','-m','120','-o','/dev/null','-w','%{http_code} ',img]); time.sleep(4)
    d.append(rec); desc.append({'id':vid,'d':see})
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    os.makedirs('/home/claude/vis/desc',exist_ok=True); open('/home/claude/vis/desc/frontpage.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
