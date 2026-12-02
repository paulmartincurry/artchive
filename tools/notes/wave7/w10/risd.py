import re,html,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='risdmuseum.org'); print(len(xs))
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    h=subprocess.run(['curl','-s','-m','40',w['sourceUrl']],capture_output=True,text=True).stdout
    m=re.search(r'field--name-field-description(.*?)</div>\s*</div>',h,re.S)
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(1)))).strip(' ">') if m else ''
    open(f"src/{w['id']}.m.txt",'w').write(t); time.sleep(0.6)
