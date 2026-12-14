import sys,re,urllib.request,urllib.parse,html,time
def search(q,n=12):
    u='https://commons.wikimedia.org/w/index.php?'+urllib.parse.urlencode({'search':q,'ns6':'1','fulltext':'1','limit':'40'})
    h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=60).read().decode('utf8','replace')
    out=[]
    for m in re.finditer(r'title="(File:[^"]+)"[^>]*>.*?</a>.*?(\d[\d,]*) × (\d[\d,]*) \(',h,re.S):
        out.append((int(m.group(2).replace(',','')),int(m.group(3).replace(',','')),html.unescape(m.group(1))))
    seen=set(); r=[]
    for x in sorted(out,reverse=True):
        if x[2] not in seen: seen.add(x[2]); r.append(x)
    return r[:n]
if __name__=='__main__':
    for q in sys.argv[1:]:
        print('##',q)
        try:
            for x in search(q): print('  ',x)
        except Exception as e: print('  err',e)
        time.sleep(3)
