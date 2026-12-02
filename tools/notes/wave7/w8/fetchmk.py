import json,os,re,time,urllib.request,urllib.parse
UA={'User-Agent':'ArtchiveNotes/1.0 (https://paulmartincurry.github.io/artchive/)'}
for t in json.load(open('makers.json')):
    f='mk/'+t.replace('/','_')+'.wt'
    if os.path.exists(f): continue
    u='https://en.wikipedia.org/w/index.php?title='+urllib.parse.quote(t.replace(' ','_'))+'&action=raw'
    for i in range(4):
        try:
            x=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read().decode()
            if re.match(r'#redirect',x,re.I):
                m=re.search(r'\[\[([^\]|#]+)',x); u='https://en.wikipedia.org/w/index.php?title='+urllib.parse.quote(m.group(1).replace(' ','_'))+'&action=raw'; continue
            open(f,'w').write(x); break
        except Exception as e:
            if '404' in str(e): open(f,'w').write(''); break
            time.sleep(15)
    time.sleep(0.8)
print('done')
