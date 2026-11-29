import json,subprocess,os,time,urllib.parse
UA='ArtchiveBot/1.0 (https://www.paulmartincurry.com/artchive/; site maintenance, slow)'
F=json.load(open('final.json')); out={}
for t,m in F.items():
    p=f"big/{m['h']}.jpg"; q=urllib.parse.quote(m['file'][5:])
    for a in range(4):
        r=subprocess.run(['curl','-s','-L','-m','120','-A',UA,'-o',p,'-w','%{http_code} %{url_effective}','https://commons.wikimedia.org/wiki/Special:FilePath/'+q+'?width=1920'],capture_output=True,text=True).stdout
        code,_,url=r.partition(' ')
        if code=='200': out[t]=url.split('?')[0]; time.sleep(2); break
        time.sleep(30)
    else: print('fail',t,flush=True)
    json.dump(out,open('big.json','w'))
print('done',flush=True)
