import re,glob,subprocess,time,os,json
ids=set()
for f in glob.glob('/tmp/lb/*.html'): ids|=set(re.findall(r'collection-online/detail/([^"?]+)',open(f).read()))
ids=sorted(ids); print(len(ids))
for s in ids:
    f=f'det/{s}.html'
    if os.path.exists(f) and os.path.getsize(f)>20000: continue
    subprocess.run(['curl','-sL','-o',f,f'https://www.lenbachhaus.de/en/digital/collection-online/detail/{s}']); time.sleep(1)
