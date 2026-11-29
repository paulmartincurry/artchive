import json,re,html
F=json.load(open('final.json')); out={}
for k in F:
    s=open(f'pg/{k}.html',errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' | ',t)))
    body=t[t.find('| Details |'):t.find('Audit Information')]
    P=[p.strip() for p in body.split('|') if p.strip() and p.strip() not in('Show more','Show less','Details','/')]
    def sec(a,b):
        try: i=P.index(a); j=P.index(b,i); return P[i+1:j]
        except ValueError: return []
    title=sec('Title','Description'); desc=sec('Description','Keywords'); rights=sec('Usage Rights','Show more details')
    def one(name):
        try: i=P.index(name); return P[i+1]
        except ValueError: return ''
    out[k]=dict(title=title[0] if title else '',desc=desc,rights=' '.join(rights),h=one('Height'),w=one('Width'),unit=one('Unit'),credit=one('Credit Line'))
    print(k,'|',out[k]['title'][:60],'|',' ¦ '.join(desc[1:5])[:150],'|',out[k]['h'],out[k]['w'],out[k]['unit'],'|',out[k]['rights'][:28])
json.dump(out,open('rec.json','w'))
