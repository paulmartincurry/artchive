import json,re,html,time,urllib.request,sys,os
UA={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)','Content-Type':'application/json'}
def page(rt,i,size=90):
    body=json.dumps({"RegisterType":rt,"RegisterTypeEng":None,"IndexYear":None,"WestBeginYear":0,"WestEndYear":0,"YearDisplay":"","SearchContent":None,"PageInfo":{"PageIndex":i,"PageSize":size,"PageCount":0}}).encode()
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request('https://digitalarchive.npm.gov.tw/opendata/Pub/SearchEng',data=body,headers=UA),timeout=90).read().decode('utf8','replace')
        except Exception as e: time.sleep(8)
    return ''
out=json.load(open('list.json')) if os.path.exists('list.json') else {}
for rt,n in [('絲繡',438),('繪畫',16698),('琺瑯器',2521),('漆器',762)]:
    pages=(n+89)//90
    for i in range(1,pages+1):
        if f'{rt}:{i}' in out.get('_done',[]): continue
        h=page(rt,i)
        items=re.findall(r"onclick=\"Detail(?:Eng)?\('(\d+)', '(\w)'\)\" class=\"card\">\s*<div class=\"card-img\">\s*<img src=\"/opendata/Image/GetImage\?imageId=(\d+)&(?:amp;)?randomCode=(\d+)\"[^>]*>\s*</div>\s*<div class=\"card-title\">([^<]*)<",h)
        for cid,dep,im,code,t in items: out[f'{dep}{cid}']={'cid':cid,'dep':dep,'im':im,'code':code,'t':html.unescape(t).strip(),'cat':rt}
        out.setdefault('_done',[]).append(f'{rt}:{i}')
        if i%10==0 or i==pages: json.dump(out,open('list.json','w'),ensure_ascii=False); print(rt,i,pages,len(out),len(items),flush=True)
        time.sleep(1.0)
json.dump(out,open('list.json','w'),ensure_ascii=False); print('done',len(out))
