import json,re,hashlib,os
Q=json.load(open('picks.json')); out={}
def tpl(s):
    s=re.sub(r'\{\{(?:en|En)\|(?:1=)?([^{}]*)\}\}',r'\1',s); return s
for t,f in Q:
    h=hashlib.md5(f.encode()).hexdigest()[:12]; p=f'raw/{h}.txt'
    if not os.path.exists(p): print('noraw',t); continue
    s=open(p,encoding='utf8',errors='ignore').read()
    def fld(n):
        m=re.search(r'\|\s*'+n+r'\s*=(.*?)(?=\n\s*\|[a-z_ 0-9]+=|\n\}\})',s,re.S|re.I); return m.group(1).strip() if m else ''
    art=fld('artist'); cm=re.search(r'Creator:([^}|]+)',art); artist=cm.group(1).strip() if cm else re.sub(r'[{}\[\]]','',art)
    ti=fld('title'); em=re.search(r'\{\{en\|(?:1=)?([^{}]*)\}\}',ti,re.I); title=em.group(1).strip() if em else ''
    sv=re.search(r'\{\{sv\|(?:1=)?([^{}]*)\}\}',ti,re.I)
    date=fld('date'); med=fld('medium'); dim=fld('dimensions'); acc=fld('accession number'); src=fld('source')
    sz=re.search(r'\{\{Size\|unit=cm\|width=([\d.]*)\|height=([\d.]*)',dim)
    lic=re.search(r'\{\{(Licensed-PD-Art|PD-Art|PD-old|PD-Nationalmuseum|Cc-|cc-)[^\n]*',s); dy=re.search(r'deathyear=(\d+)',s)
    nm=re.search(r'Nationalmuseum Stockholm link\|(\d+)',src)
    out[t]=dict(file=f,h=h,artist=artist,title=title,sv=sv.group(1).strip() if sv else '',date=date,medium=med,w=sz.group(1) if sz else '',hh=sz.group(2) if sz else '',acc=acc,lic=lic.group(0) if lic else '',dy=int(dy.group(1)) if dy else 0,nmid=nm.group(1) if nm else '',otype=fld('object_type'))
json.dump(out,open('meta.json','w'),ensure_ascii=False,indent=0); print(len(out))
for t,m in out.items(): print(t,'|',m['artist'],'|',m['title'] or 'SV:'+m['sv'],'|',m['date'][:40],'|',m['medium'][:50],'|',m['dy'],'|',m['lic'][:40],'|',m['otype'])
