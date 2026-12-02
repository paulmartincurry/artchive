import json,subprocess,os,time,sys,urllib.parse
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='colbase'); print(len(xs)); n=0
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    acc=w['sourceUrl'].rstrip('/').split('/')[-1]
    r=subprocess.run(['curl','-s','-m','40','https://jpsearch.go.jp/api/item/search/jps-cross?f-db=cobas&size=20&keyword='+urllib.parse.quote(acc)],capture_output=True,text=True).stdout
    try: L=json.loads(r)['list']
    except Exception: continue
    rec=[x for x in L if x['common'].get('linkUrl','').rstrip('/')==w['sourceUrl'].rstrip('/')]
    t=''
    if rec:
        c=rec[0]['common']; 
        r2=subprocess.run(['curl','-s','-m','40','https://jpsearch.go.jp/api/item/'+rec[0]['id']],capture_output=True,text=True).stdout
        try:
            d=json.loads(r2); c2=d.get('common',{})
            en=c2.get('descriptionEn') or c.get('descriptionEn') or []; ja=c2.get('description') or c.get('description') or []
            if isinstance(en,str): en=[en]
            if isinstance(ja,str): ja=[ja]
            t='\n'.join(en) + ('\n' if en and ja else '') + '\n'.join(ja)
        except Exception: pass
    open(f"src/{w['id']}.m.txt",'w').write(t); n+=bool(t.strip()); time.sleep(0.5)
print('with text',n)
