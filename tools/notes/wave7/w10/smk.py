import re,json,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='smk.dk'); print(len(xs))
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    on=w['sourceUrl'].rstrip('/').split('/')[-1]
    r=subprocess.run(['curl','-s','-m','40',f'https://api.smk.dk/api/v1/art/?object_number={on}&lang=en'],capture_output=True,text=True).stdout
    try: d=json.loads(r)['items'][0]
    except Exception: continue
    labs=d.get('labels') or []
    en=[l['text'] for l in labs if (l.get('language') or '').lower().startswith('en')]
    da=[l['text'] for l in labs if not (l.get('language') or '').lower().startswith('en')]
    t=re.sub(r'\s+',' ',' '.join(en or da)).strip()
    open(f"src/{w['id']}.m.txt",'w').write(t); open(f"src/{w['id']}.lang",'w').write('en' if en else 'da')
    time.sleep(0.4)
