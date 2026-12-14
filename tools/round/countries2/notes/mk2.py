import json,re,glob,os
sq=lambda s:re.sub(r'\s+',' ',s).strip()
SM=json.load(open('srcmap.json')); bad=0; n=0
for f in sorted(glob.glob('w/b*.txt')):
    out={}
    for l in open(f,encoding='utf8').read().split('\n'):
        if not l.strip(): continue
        i,note,fr=l.split('|'); vid='VAULT-'+i.strip(); raw=open(f'w/src/{vid}.txt',encoding='utf8').read(); t=sq(raw); ev=[]; first=None
        for x in fr.split(';;'):
            x=sq(x); p=t.find(x)
            if p<0: print('MISSING',vid,x); bad+=1; continue
            if first is None: first=p
            m=re.match(r'.*?[.!?。։](?=\s|$)',t[p+len(x)-1:]); ev.append(t[p:p+len(x)-1+(m.end() if m else 0)][:400])
        # which article the first evidence sits in
        src=SM[vid][0][0]; acc=0
        parts=[sq(x) for x in raw.split('\n\n')]
        for (u,ln) in SM[vid]:
            pass
        pos=0
        for (u,ln),_ in zip(SM[vid],SM[vid]):
            seg=sq(raw[pos:pos+ln]); pos+=ln+2
            if ev and ev[0][:60] in seg: src=u; break
        if len(note.split())>75: print('LONG',vid,len(note.split()))
        for s in re.split(r'(?<=[.!?])\s',note):
            if len(s.split())>27: print('SENT',vid,len(s.split()),s[:50])
        out[vid]={'note':note.strip(),'ev':ev,'src':src}; n+=1
    json.dump(out,open(f.replace('w/b','w/notes/b').replace('.txt','.json'),'w'),ensure_ascii=False,indent=1)
print('notes',n,'bad',bad)
