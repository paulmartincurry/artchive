import sys,json,urllib.request,urllib.parse,time
def run(q,out):
    for a in range(5):
        try:
            r=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q,'format':'json'}).encode(),headers={'User-Agent':'art-archive-research/1.0 (python-urllib)','Accept':'application/sparql-results+json'})
            d=json.loads(urllib.request.urlopen(r,timeout=120).read()); json.dump(d['results']['bindings'],open(out,'w')); print(out,len(d['results']['bindings'])); return True
        except Exception as e:
            print('err',getattr(e,'code',e)); time.sleep(65)
    return False
if __name__=='__main__': run(open(sys.argv[1]).read(),sys.argv[2])
