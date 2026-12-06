import json,subprocess,os,time,re,html
for k in json.load(open('keep.json')):
    p=f'pg/{k}.html'
    if not (os.path.exists(p) and os.path.getsize(p)>5000):
        subprocess.run(['curl','-s','-m','40','-L','-o',p,f'https://artgallery.yale.edu/collections/objects/{k}']); time.sleep(0.8)
    s=open(p,encoding='utf-8',errors='replace').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>','\n',t))
    lines=[l.strip() for l in t.split('\n') if l.strip()]
    try: a=lines.index('Disclaimer')
    except ValueError: a=0
    b=next((i for i,l in enumerate(lines) if l=='Object copyright'),len(lines))
    body=lines[a:b]
    # also capture descriptive text before Medium (curator label)
    try: m=lines.index('Medium')
    except ValueError: m=0
    pre=lines[:m]
    open(f'pg/{k}.txt','w').write('\n'.join(pre[-12:])+'\n====\n'+'\n'.join(body))
print('ok')
