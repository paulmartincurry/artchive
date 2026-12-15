import json,urllib.request,urllib.parse,time,os,collections,sys
key=open(os.path.expanduser('~/.config/artchive/si_key')).read().strip()
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
def q(qq,start=0,rows=100):
    u='https://api.si.edu/openaccess/api/v1.0/search?'+urllib.parse.urlencode({'q':qq,'rows':rows,'start':start,'api_key':key})
    return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read())['response']
out={}
for c in sys.argv[1:]:
    rows=[];start=0
    while True:
        try: r=q(f'place:"{c}" AND online_media_type:Images AND media_usage:CC0 AND unit_code:(SAAM OR NMAI OR CHNDM OR NMAfA OR NPG OR NMAH OR ACM OR HMSG OR FSG OR SAAM OR NMAAHC OR NPM OR AAA)',start)   # CC0 only
        except Exception as e: print(c,'ERR',str(e)[:80]); break
        rows+=r['rows']; start+=100
        if start>=min(r['rowCount'],600): break
        time.sleep(0.5)
    out[c]=rows
    print(c,len(rows),collections.Counter(x['content']['descriptiveNonRepeating'].get('unit_code') for x in rows).most_common(8),flush=True)
    time.sleep(0.5)
json.dump(out,open('si_'+'_'.join(a.replace(' ','') for a in sys.argv[1:3])+'.json','w'))
