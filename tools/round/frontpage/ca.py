import json,subprocess,time,os,sys
L=[l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for row in L:
    key,lccn,date=row[:3]; sp=row[3] if len(row)>3 else '1'
    jf=f'ca/{key}.json'
    if not os.path.exists(jf) or os.path.getsize(jf)<500:
        subprocess.run(['curl','-s','-m','60',f'https://www.loc.gov/resource/{lccn}/{date}/ed-1/?sp={sp}&fo=json','-o',jf]); time.sleep(8)
    try: d=json.load(open(jf))
    except Exception as e: print(key,'BAD'); continue
    im=(d.get('resource') or {}).get('image','')
    if not im: print(key,'noimg'); continue
    base=im.split('/full/')[0]
    for nm,u in (('',base+'/full/pct:12.5/0/default.jpg'),('_t',base+'/pct:0,0,100,45/pct:25/0/default.jpg')):
        fn=f'ca/{key}{nm}.jpg'
        if not os.path.exists(fn) or os.path.getsize(fn)<3000:
            subprocess.run(['curl','-s','-m','90',u,'-o',fn]); time.sleep(4)
    print(key,d['item'].get('title'),os.path.getsize(f'ca/{key}.jpg'),flush=True)
