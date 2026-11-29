import subprocess,re,html,json,time
B='https://dams.birminghammuseums.org.uk/asset-bank/action/browseItems?categoryTypeId=2&pageSize=200&categoryId='
out={}
for cat,n in (('1724',1112),('1205',1312),('2199',2216)):
    for p in range((n+199)//200):
        s=subprocess.run(['curl','-s','-L','-m','60','-b','jar.txt','-c','jar.txt',f'{B}{cat}&page={p}'],capture_output=True,text=True).stdout
        items=re.findall(r'id="thumbnail-asset-link-(\d+)".*?<img\s+src="([^"]+)"(.*?)</li>',s,flags=re.S)
        for i,src,rest in items:
            alt=re.search(r'alt="([^"]*)"',rest); 
            t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',rest))).strip()
            o=out.setdefault(i,{'cats':[],'th':html.unescape(src),'t':t[:200]}); o['cats'].append(cat)
        print(cat,p,len(items),len(out),flush=True); time.sleep(1)
json.dump(out,open('list.json','w'))
