import json,re,urllib.request,concurrent.futures as cf,html
pg=json.load(open('pages.json'))
ids=open('keep.ids').read().split()
out={}
try: out={k:v for k,v in json.load(open('dlg.json')).items() if v['links']}
except: pass
def get(i):
    dl=pg[i]['ims'][0]['dl']
    import subprocess; r=subprocess.run(["curl","-s","--max-time","60","-H","Accept: application/json","https://risdmuseum.org"+dl],capture_output=True,text=True).stdout
    j=json.loads(r);h=''
    for c in j:
        if isinstance(c,dict) and c.get('data'): h+=c['data'] if isinstance(c['data'],str) else ''
    links=re.findall(r'href="(https://risdmuseum\.cdn\.picturepark\.com/d/[^"]+)"[^>]*>\s*<span[^>]*>([^<]+)</span>',h)
    if not links: links=[(u,'?') for u in re.findall(r'href="(https://risdmuseum\.cdn\.picturepark\.com/d/[^"]+)"',h)]
    txt=re.sub(r'<[^>]+>','\n',h);txt=html.unescape(re.sub(r'\n\s*\n+','\n',txt)).strip()
    return i,{'links':links,'text':txt[:2500]}
with cf.ThreadPoolExecutor(2) as ex:
    for i,v in ex.map(get,[i for i in ids if i not in out]):
        out[i]=v
json.dump(out,open('dlg.json','w'),indent=0,ensure_ascii=False)
print(len(out)); k=next(iter(out)); print(out[k])
