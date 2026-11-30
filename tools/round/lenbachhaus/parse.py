import re,html,glob,json
out=[]
for f in sorted(glob.glob('det/*.html')):
    t=open(f).read()
    if len(t)<20000: continue
    slug=f[4:-5]
    t2=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); x=html.unescape(re.sub(r'<[^>]+>','\n',t2)); x=re.sub(r'[ \t]+',' ',x); x=re.sub(r'\n\s*\n+','\n',x)
    m=re.search(r'\nMenu\n(.*?)\nby\n?(.*?)\n',x)
    lines=[l.strip() for l in x.split('\n') if l.strip()]
    J=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t2)))
    LAB=['Date','Classification','Medium','Dimensions','Signature and inscriptions','Inventory number','Acquisition','Persons / Institutions','Credit line','Citation / Permalink']
    def after(label):
        m=re.search(r'Details(?: .*?)? '+re.escape(label)+r' (.*?) (?:'+'|'.join(re.escape(l) for l in LAB if l!=label)+r') ',J)
        return m.group(1).strip() if m else ''
    i0=lines.index('Menu') if 'Menu' in lines else 0
    title=lines[i0+1]; by=lines[i0+2]
    maker=by[3:] if by.startswith('by ') else (lines[i0+3] if by=='by' else '')
    lic='CC0' if 'publicdomain/zero' in t else ('©' if '©' in ' '.join(lines[i0:i0+8]) else '?')
    imgs=sorted(set(re.findall(r'/fileadmin/user_upload/images/[^"\')\s]+\.jpg',t)))
    base=re.sub(r'%23%23|##','_',imgs[0].split('/')[-1][:-4]) if imgs else ''
    csm=[c for c in sorted(set(re.findall(r'/fileadmin/_processed_/[^"\')\s]+\.jpg',t))) if base and base.replace('__','_') in c.replace('__','_')]
    out.append(dict(slug=slug,title=title,maker=maker,lic=lic,date=after('Date'),cls=after('Classification'),med=after('Medium'),dims=after('Dimensions'),inv=after('Inventory number'),acq=after('Acquisition'),credit=after('Credit line'),imgs=imgs,csm=csm))
json.dump(out,open('all.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['lic'] for o in out),collections.Counter(o['cls'] for o in out).most_common(6))
for o in out[:5]: print(o)
