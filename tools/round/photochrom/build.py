import json,re,sys,os,urllib.request,io
from PIL import Image
exec(open('ann.py').read())
APPLY='--apply' in sys.argv
P={p['k']:p for p in json.load(open('picks.json'))}
W='/home/claude/artchive/data/works.js'; s=open(W,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}; srcs={w.get('sourceUrl') for w in d}
C=[('Algeria','Algeria'),('Holland','Netherlands'),('Switzerland','Switzerland'),('Italy','Italy'),('Wales','Wales'),('Belgium','Belgium'),('Turkey','Turkey'),('Riviera','Monaco'),('France','France'),('Channel Islands','Channel Islands'),('Ireland','Ireland'),('Isle of Man','Isle of Man'),('Norway','Norway (Svalbard)'),('Yellowstone','United States'),('Arizona','United States'),('N.M.','United States'),('Colorado','United States'),('Florida','United States'),('Lake Superior','United States'),('Mission Santa','United States'),("Pike's Peak",'United States')]
def reg(t):
  for k,v in C:
    if k in t: return v
  return 'Scotland' if 'highland' in t.lower() else 'Europe'
def macro(c): return {'Algeria':'Africa, Oceania & Indigenous Americas','Turkey':'Near East & South Asia','United States':'Americas'}.get(c,'Europe')
def era(y): return '1800–1920'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); out=[]; desc=[]
for k,(subj,mood,see) in A.items():
  p=P[k]; rid=p['id'].rstrip('/').rsplit('/',1)[1]; it=json.load(open(f'rec/{rid}.json'))['item']
  cp=(it.get('created_published') or [''])[0].strip(' .[]')
  m=re.match(r'between ca\. (\d{4}) and ca\. (\d{4})',cp); m2=re.match(r'ca\. (\d{4})',cp); m3=re.match(r'c(\d{4})',cp); m4=re.match(r'between (\d{4}) and (\d{4})',cp)
  if m: dl,y=f'c. {m[1]}–{m[2]}',(int(m[1])+int(m[2]))//2
  elif m2: dl,y=f'c. {m2[1]}',int(m2[1])
  elif m3: dl,y=m3[1],int(m3[1])
  elif m4: dl,y=f'{m4[1]}–{m4[2]}',(int(m4[1])+int(m4[2]))//2
  else: raise Exception(cp)
  notes=it.get('notes') or []
  nt=' '.join(notes)
  art='Detroit Photographic Company' if ('Copyright' in nt and 'Detroit Photographic' in nt) or 'Detroit Photographic Co., catalogue' in nt else ('Detroit Publishing Company' if 'Detroit Publishing Co., catalogue' in nt or 'Detroit Publishing Co., Catalogue' in nt else 'Maker unknown')
  t=p['title'].strip().strip('[]').strip()
  t=re.sub(r'\s*\(i\.e\., ([^)]+)\)',r' (\1)',t)
  if key(t,art) in have: t+=f', {dl}'
  assert key(t,art) not in have,t; have.add(key(t,art))
  src=f'https://www.loc.gov/pictures/item/{rid}/'
  assert src not in srcs and p['id'] not in srcs
  iu=[x for x in p['image_url'] if 'v.jpg' in x][0].split('#')[0]
  hi=[f['url'] for r in json.load(open(f'rec/{rid}.json')).get('resources',[]) for fl in r['files'] for f in fl if f['url'].endswith('.tif')]
  c=reg(p['title']); n0+=1; vid=f'VAULT-{n0}'
  rec={'id':vid,'itemType':'art','title':t,'artist':art,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':'Full-Bleed Color','craftSpec':'',
    'region':c,'medium':'Photochrom print','subjectShort':subj,'emotionShort':mood,'macroRegion':macro(c),'macroMedium':'Photograph & Film',
    'imageUrl':iu,'highResUrl':hi[0] if hi else iu,'sourceUrl':src,'museum':'Library of Congress, Prints and Photographs Division, Washington',
    'note':'','iconicScore':225,'searchTags':('photochrom colour photograph postcard view '+t.lower())[:400],'isSeed':True,'audit':'verified','grow':'photochrom',
    'rights':'No known restrictions on publication (Library of Congress).','rightsTier':'free','labelOnly':True,'seeText':see,
    'auditNote':f"Photochrom round, 5 Dec 2026 (the run to 20,000): colour photochrom prints chosen by eye from the Library of Congress's Photochrom Prints collection (7,501 records, ranked by colour, about 240 looked at at 640 px). Title, date and medium from the holder's record ({(it.get('call_number') or [''])[0] if isinstance(it.get('call_number'),list) else it.get('call_number')}), marked '{it.get('rights_advisory')}'. Holder's date line: {cp}. Maker from the record's notes: {notes[0] if notes else 'none given'}. Square brackets in the holder's title (a title the cataloguer supplied) dropped."}
  if m: rec['auditNote']+=f" The year used for the timeline ({y}) is the middle of the holder's range."
  fn=f'big/{k}.jpg'
  if not os.path.exists(fn):
    os.makedirs('big',exist_ok=True); open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request(iu,headers={'User-Agent':'ArtchiveBuild/1.0'}),timeout=60).read())
  im=Image.open(fn); rec['ar']=round(im.size[0]/im.size[1],3)
  out.append(rec); desc.append({'id':vid,'d':see})
  if APPLY: im.convert('RGB').save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
for x in out: print(x['id'],x['title'][:55],'|',x['artist'],'|',x['dateLabel'],'|',x['region'])
print(len(out))
if APPLY:
  d+=out; open(W,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
  open('/home/claude/vis/desc/photochrom.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
