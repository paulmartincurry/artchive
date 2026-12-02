import re,json,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='nationalmuseum.se'); print(len(xs)); n=0
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    m=re.search(r'objectId=(\d+)',w['sourceUrl']) or re.search(r'item/(\d+)',w['sourceUrl'])
    if not m: continue
    h=subprocess.run(['curl','-s','-m','40',f'https://collection.nationalmuseum.se/sv/collection/item/{m.group(1)}/'],capture_output=True,text=True).stdout
    t=''
    try:
        it=json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',h,re.S).group(1))['props']['pageProps']['data']['item']
        parts=[it.get(k) for k in ('ObjDescriptionTxt_en','ObjDescriptionUnderTxt_en','ObjDonationTxt_en') if it.get(k)]
        t='\n'.join(parts)
    except Exception as e: pass
    open(f"src/{w['id']}.m.txt",'w').write(t); n+=len(t)>150; time.sleep(0.5)
print('with text',n)
