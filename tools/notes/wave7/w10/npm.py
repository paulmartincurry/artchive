import re,html,subprocess,os,time,sys
sys.path.insert(0,'.'); from lab import label_only
xs=label_only(host='npm.gov.tw'); print(len(xs)); n=0
for w in xs:
    if os.path.exists(f"src/{w['id']}.m.txt"): continue
    m=re.search(r'id=(\d+)&dep=(\w)',w['sourceUrl'])
    if not m: continue
    s=subprocess.run(['curl','-s','-m','40',f'https://digitalarchive.npm.gov.tw/opendata/Pub/DetailEng/{m.group(1)}?dep={m.group(2)}&mode=full'],capture_output=True,text=True).stdout
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t));t=re.sub(r'\n\s*\n+','\n',t)
    blocks=re.findall(r'\nDescription\n\s*(.+?)(?=\n(?:Description|內容簡介|參考書目|References)\n|$)',t,re.S)
    blocks=[re.sub(r'\s+',' ',b).strip() for b in blocks if re.search(r'[A-Za-z]{4}',b) and len(b)>80]
    out='\n'.join(blocks)
    open(f"src/{w['id']}.m.txt",'w').write(out); n+=len(out)>150; time.sleep(0.6)
print('with text',n)
