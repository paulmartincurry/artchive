# turn nw/b*.txt (ID|note|frag;;frag) into nw/notes/b*.json with whole-sentence evidence from the fetched article
import json,re,glob,os,sys
from meta import C,W
MAN={x['id']:x for x in json.load(open('manifest.json'))}
sq=lambda s:re.sub(r'\s+',' ',s).strip()
bad=0
for f in sorted(glob.glob('nw/b*.txt')):
    out={}
    for l in open(f,encoding='utf8').read().split('\n'):
        if not l.strip(): continue
        i,note,fr=l.split('|'); vid='VAULT-'+i.strip(); t=sq(open(f'nw/src/{vid}.txt').read()); ev=[]
        for x in fr.split(';;'):
            x=sq(x); p=t.find(x)
            if p<0: print('MISSING',vid,x); bad+=1; continue
            m=re.match(r'.*?[.!?](?=\s|$)',t[p+len(x)-1:]) ; e=t[p:p+len(x)-1+(m.end() if m else 0)]
            ev.append(e[:400])
        wc=len(note.split()); 
        if wc>75: print('LONG',vid,wc)
        for s in re.split(r'(?<=[.!?])\s',note):
            if len(s.split())>27: print('SENT',vid,len(s.split()),s[:50])
        out[vid]={'note':note.strip(),'ev':ev,'src':W[MAN[vid]['q']]['en'][0]}
    json.dump(out,open(f.replace('nw/b','nw/notes/b').replace('.txt','.json'),'w'),ensure_ascii=False,indent=1)
print('bad',bad)
