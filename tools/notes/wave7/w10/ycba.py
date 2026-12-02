import re,json,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='britishart.yale.edu'); print(len(xs))
n=0
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    tid=re.search(r'tms:(\d+)',w['sourceUrl']).group(1)
    r=subprocess.run(['curl','-s','-m','40',f'https://collections.britishart.yale.edu/catalog/tms:{tid}.json'],capture_output=True,text=True).stdout
    try: d=json.loads(r); d=d.get('response',d).get('document',d)
    except Exception: continue
    g=' '.join(d.get('gallery_label_txt') or []); p=' '.join(d.get('provenance_txt') or [])
    open(f"src/{w['id']}.m.txt",'w').write(g.strip()); open(f"src/{w['id']}.prov.txt",'w').write(p.strip())
    n+=bool(g.strip()); time.sleep(0.6)
print('labels',n)
