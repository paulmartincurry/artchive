import json,re,os,sys
import mwparserfromhell as mw
sys.path.insert(0,'/home/claude/w7')
def clean(wt):
    wt=re.sub(r'<ref[^>]*/>','',wt); wt=re.sub(r'<ref.*?</ref>','',wt,flags=re.S)
    c=mw.parse(wt)
    for t in c.filter_templates(recursive=False):
        try:c.remove(t)
        except:pass
    s=c.strip_code(normalize=True,collapse=True)
    return re.sub(r'\n{2,}','\n',s)
STOP=re.compile(r'^(References|Notes|Sources|Further reading|External links|Bibliography|See also|Gallery|Selected works|List of works|Works)\s*$',re.I|re.M)
def sents(txt):
    m=STOP.search(txt); txt=txt[:m.start()] if m else txt
    out=[]
    for para in txt.split('\n'):
        para=para.strip()
        if len(para)<40: continue
        out+= [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"“(])',para) if len(x.strip())>25]
    return out
GEN={'portrait','landscape','still life','untitled','self-portrait','study','head','nude','the','a','madonna','sketch','composition'}
def keytitle(t):
    t=re.sub(r'\s*\([^)]*\)','',t or '').strip(' .')
    return t
