import json,os,time,urllib.request
P=json.load(open('picks.json')); os.makedirs('rec',exist_ok=True)
for p in P:
    fn='rec/'+p['o'].rsplit('/',1)[1]+'.json'
    if os.path.exists(fn): continue
    for t in range(3):
        try:
            d=urllib.request.urlopen(urllib.request.Request(p['o'],headers={'User-Agent':'ArtchiveBuild/1.0','Accept':'application/json'}),timeout=40).read(); open(fn,'wb').write(d); break
        except Exception as e: time.sleep(3)
    time.sleep(0.3)
print('ok',len(os.listdir('rec')))
