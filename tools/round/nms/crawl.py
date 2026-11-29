import re,html,json,time,subprocess,urllib.parse
UA='ArtchiveBot/1.0 (https://www.paulmartincurry.com/artchive/; site maintenance, slow crawl)'
out={}
for cat in ['2016-10','2017-11','2022-05','2023-06']:
    url='https://commons.wikimedia.org/wiki/Category:Media_contributed_by_Nationalmuseum_Stockholm:_'+cat
    n=0
    while url:
        s=subprocess.run(['curl','-s','-m','60','-A',UA,url],capture_output=True,text=True).stdout
        fs=re.findall(r'<a href="/wiki/(File:[^"]+)" class="galleryfilename',s)
        if not fs and 'mw-category' not in s: print('stop',cat,len(s),s[:200].replace('\n',' ')); time.sleep(30); break
        for f in fs: out[urllib.parse.unquote(f)]=cat
        n+=len(fs)
        m=re.search(r'<a href="(/w/index\.php\?title=Category:[^"]*?filefrom=[^"]*)"[^>]*>next page',s)
        url='https://commons.wikimedia.org'+html.unescape(m.group(1)) if m else None
        time.sleep(4)
    print(cat,n,flush=True); json.dump(out,open('files.json','w'))
