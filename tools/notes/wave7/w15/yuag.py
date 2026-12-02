import json,re,html,subprocess,time,sys,os
t=open('/home/claude/artchive/data/works.js').read();a=json.loads(t[t.index('['):t.rindex(']')+1])
done=set(json.load(open('/home/claude/w8/done.json')))
L=[w for w in a if w.get('itemType')=='art' and not (w.get('note') or '').strip() and 'Yale University Art' in (w.get('museum') or '') and w['id'] not in done]
def clean(t):
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);s=html.unescape(re.sub(r'<[^>]+>','\n',s))
    return '\n'.join(x.strip() for x in s.split('\n') if x.strip())
out={}
for w in L:
    u=w.get('sourceUrl','')
    m=re.search(r'objects/(\d+)',u)
    if not m:
        m2=re.search(r'(\d{4}\.\d+[\.\d]*)',u); print('noid',w['id'],u); continue
    h=subprocess.run(['curl','-s','--max-time','40',f'https://artgallery.yale.edu/collections/objects/{m.group(1)}'],capture_output=True,text=True).stdout
    s=clean(h)
    i=s.find('\nMedium\n'); j=s.find('Provenance\nProvenance'); k=s.find('\nBibliography',j)
    body=s[:i]; 
    # curator text: longest paragraph before Medium
    paras=[p for p in body.split('\n') if len(p)>150]
    prov=s[j+len('Provenance\nProvenance'):k].strip() if j>0 else ''
    if paras: open(f'src/{w["id"]}.m.txt','w').write('\n'.join(paras))
    if len(prov)>40: open(f'src/{w["id"]}.prov.txt','w').write(prov)
    out[w['id']]=(len('\n'.join(paras)),len(prov))
    time.sleep(1)
json.dump(out,open('yuag_res.json','w'))
print(len(L),sum(1 for v in out.values() if v[0]),sum(1 for v in out.values() if v[1]>40))
