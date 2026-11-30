import json,re,html,glob,collections
out=[]
for f in glob.glob('pg/*.html'):
    i=f[3:-5]; t=open(f).read()
    title=html.unescape(re.search(r'<title>(.*?) &ndash; Wien',t).group(1)) if re.search(r'<title>(.*?) &ndash; Wien',t) else ''
    t2=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    s=html.unescape(re.sub(r'<[^>]+>','|',t2)); s=re.sub(r'\s*\|[\s|]*','|',s)
    seg=s[s.find('Artists/Producer'):]
    def field(k,stop=None):
        j=seg.find('|'+k+'|')
        if j<0: return ''
        rest=seg[j+len(k)+2:]
        return rest
    ap=field('Role'); ppl=[]
    if ap:
        parts=ap.split('|')
        for a,b in zip(parts[0::2],parts[1::2]):
            if a in('Inventory number','Classification','Date'): break
            ppl.append((a,b))
    def one(k):
        r=field(k); return r.split('|')[0] if r else ''
    def many(k,ends):
        r=field(k)
        if not r: return []
        o=[]
        for x in r.split('|'):
            if x in ends: break
            o.append(x)
        return o
    ENDS={'Date','Technique','Material','Dimensions','Literature','Inscription','Subjects','Iconclass Codes','External Links','Audio','Info/Text','On display','Provenance','Credit line','Exhibitions','Have you found a possible mistake or have additional information about this object?'}
    lic='CC0' if 'publicdomain/zero' in t else ('CC BY' if 'creativecommons.org/licenses/by' in t else '?')
    full=re.findall(r'images/objects/\d+/(\d+)_full\.jpg',t)
    out.append(dict(id=i,title=title,people=ppl,inv=one('Inventory number'),cls=many('Classification',ENDS),date=one('Date'),tech=many('Technique',ENDS),mat=many('Material',ENDS),dims=many('Dimensions',ENDS),lic=lic,img=full[0] if full else '',onview='On display' in seg))
json.dump(out,open('recs.json','w'),ensure_ascii=False)
print(len(out),collections.Counter(o['lic'] for o in out),sum(1 for o in out if o['img']))
c=collections.Counter(o['people'][0][0] if o['people'] else '?' for o in out); print(c.most_common(60))
