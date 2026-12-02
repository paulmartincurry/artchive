import re,html,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='pinakothek.de'); print(len(xs))
for w in xs:
    out=f"src/{w['id']}.m.txt"
    if os.path.exists(out): continue
    code=re.search(r'/artwork/([A-Za-z0-9]+)/',w['sourceUrl']).group(1)
    h=subprocess.run(['curl','-s','-m','40',f'https://www.sammlung.pinakothek.de/en/artwork/{code}'],capture_output=True,text=True).stdout
    m=re.search(r'accordion__wrapper[^>]*>(.*?)</div>',h[h.find('About the work'):],re.S) if 'About the work' in h else None
    t=''
    if m: t=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))); t=re.sub(r'\s+',' ',t).strip()
    open(out,'w').write(t); time.sleep(0.5)
