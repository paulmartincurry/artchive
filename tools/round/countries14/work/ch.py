import re,json,urllib.request,urllib.parse,time,sys,os,html
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read().decode('utf8','replace')
        except Exception as e: time.sleep(5+5*t)
    return ''
def search(q,n=100):
    for t in range(8):
        h=get('https://commons.wikimedia.org/w/index.php?'+urllib.parse.urlencode({'title':'Special:Search','search':q,'ns6':1,'limit':n,'fulltext':1}))
        if 'too busy' not in h: break
        time.sleep(20)
    else: print('BUSY',q,flush=True)
    out={}
    for m in re.finditer(r'<li class="mw-search-result.*?</li>',h,re.S):
        b=m.group(0);t=re.search(r'title="(File:[^"]+)"',b);s=re.search(r'([\d,]+) × ([\d,]+)',b)
        if t: out[html.unescape(t.group(1))]={'w':int(s.group(1).replace(',','')) if s else 0,'h':int(s.group(2).replace(',','')) if s else 0,'q':q}
    return out
def cat(c):
    out={};u='https://commons.wikimedia.org/w/index.php?'+urllib.parse.urlencode({'title':'Category:'+c})
    h=get(u)
    for m in re.finditer(r'<li class="gallerybox".*?</li>',h,re.S):
        b=m.group(0);t=re.search(r'title="(File:[^"]+)"',b);s=re.search(r'([\d,]+) × ([\d,]+)',b)
        if t: out[html.unescape(t.group(1))]={'w':int(s.group(1).replace(',','')) if s else 0,'h':int(s.group(2).replace(',','')) if s else 0,'q':'cat:'+c}
    subs=[html.unescape(x) for x in re.findall(r'<a href="/wiki/Category:[^"]+" title="Category:([^"]+)">',h.split('mw-subcategories')[1].split('mw-category-media')[0])] if 'mw-subcategories' in h else []
    return out,subs
if __name__=='__main__':
    os.makedirs('ch',exist_ok=True)
    for line in open(sys.argv[1]):
        if not line.strip(): continue
        key,q=line.rstrip('\n').split('\t');f='ch/%s.json'%key
        res=json.load(open(f)) if os.path.exists(f) else {}
        if q.startswith('cat:'):
            x,subs=cat(q[4:]);print(key,q,len(x),'subs:',subs[:25],flush=True)
        else:
            x=search(q);print(key,q,len(x),flush=True)
        for k,v in x.items(): res.setdefault(k,v)
        json.dump(res,open(f,'w'),ensure_ascii=False);time.sleep(1.5)
    print('DONE')
