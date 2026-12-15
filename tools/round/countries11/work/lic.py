import sys,re,json,urllib.request,urllib.parse,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
os.makedirs('raw',exist_ok=True)
def raw(t):
    import hashlib
    f='raw/'+hashlib.md5(t.encode()).hexdigest()+'.txt'
    if os.path.exists(f): return open(f).read()
    for k in range(4):
        try:
            s=urllib.request.urlopen(urllib.request.Request('https://commons.wikimedia.org/w/index.php?'+urllib.parse.urlencode({'title':t,'action':'raw'}),headers=UA),timeout=40).read().decode('utf8','replace');open(f,'w').write(s);time.sleep(1);return s
        except Exception as e: time.sleep(6+6*k)
    return ''
def info(t):
    s=raw(t)
    lic=re.findall(r'\{\{\s*((?:self\|)?(?:cc-[^}|]*|PD[^}|]*|CC0[^}|]*|Cc-[^}|]*|GFDL[^}|]*|FAL|Attribution[^}|]*|Licensed-PD[^}|]*|Art Photo[^}|]*|Brooklyn[^}|]*|Flickr[^}|]*|KIT-license[^}|]*|No known[^}|]*))[|}]',s,re.I)
    lic+=re.findall(r'self\|([^}]*)\}\}',s)
    g=lambda k:(re.search(r'\|\s*%s\s*=\s*(.*)'%k,s,re.I) or [None,''])[1][:160]
    return {'lic':lic,'author':g('author') or g('photographer'),'source':g('source'),'date':g('date'),'desc':g('description')[:200]}
if __name__=='__main__':
    for t in [l.rstrip('\n') for l in open(sys.argv[1]) if l.strip()]:
        i=info(t);print(t[5:80],'\n   ',i['lic'],'|',i['author'][:70],'|',i['date'][:30],'\n   ',i['desc'][:160],flush=True)
