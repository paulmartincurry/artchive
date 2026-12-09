import json,re
STOP=r'(?= Technique| Geographic Reference| Production Reason| Label at| Captions| Watermark| Work Catalogues| Part Number| Period| School| Object Type|$)'
def medium(t):
    mm=re.search(r'Material (.*?)'+STOP,t); tt=re.search(r'Technique (.*?)'+STOP,t)
    mats=mm.group(1) if mm else ''; tech=tt.group(1) if tt else ''
    tk=lambda k: re.search(k+r'(?! \?)',tech)
    if re.search('lithograph',tech): return ('Transfer lithograph' if 'transfer' in tech else 'Lithograph')+sup(mats)
    if 'dry point' in tech: return 'Drypoint'+sup(mats)
    if 'engraving' in tech: return 'Engraving'+sup(mats)
    p=[]
    ink='ink' in mats
    if tk('pen drawing'): p.append('pen and ink' if ink else 'pen')
    if tk('brush drawing') and ink and not tk('pen drawing'): p.append('brush and ink')
    elif tk('brush drawing') and ink and tk('pen drawing') and not tk('watercolour painting') and not tk('gouache'): p[-1]='pen, brush and ink'
    if tk('washing'): p.append('wash')
    if tk('watercolour painting'): p.append('watercolour')
    if tk('gouache'): p.append('gouache')
    if tk('oil brush drawing'): p.append('oil')
    if tk('pastel drawing'): p.append('pastel')
    if tk('red chalk drawing'): p.append('red chalk')
    if re.search(r'(?<!red )chalk drawing(?! \?)',tech) and 'pastel' not in ' '.join(p): p.append('chalk')
    if tk('pencil drawing'): p.append('graphite')
    s=', '.join(p[:-1])+(' and ' if len(p)>1 else '')+p[-1] if p else ''
    if tk('white heightening'): s+=', heightened with white'
    return (s[:1].upper()+s[1:])+(',' if 'heightened' in s and sup(mats) else '')+sup(mats)
def sup(m):
    if 'parchment' in m: return ' on parchment'
    if 'cardboard' in m: return ' on cardboard'
    if 'japanese' in m: return ' on Japanese paper'
    if 'coloured' in m: return ' on coloured paper'
    if 'laid paper' in m: return ' on laid paper'
    if 'wove paper' in m: return ' on wove paper'
    if 'paper' in m: return ' on paper'
    return ''
if __name__=='__main__':
    import sys
    P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
    ids=json.load(open('/home/claude/r175/picks10.json')); new=[w for w in d if w.get('grow')=='staedel10']
    for i,w in zip(ids,new):
        if w.get('medium') and not w.get('mediumBlank'): continue
        m=medium(open(f'/home/claude/r175/src/{i}.txt').read()); print(w['id'],'|',m)
        if '--apply' in sys.argv and m:
            w['medium']=m; w.pop('mediumBlank',None); w['auditNote']+=" Medium line written by Claude from the record's English material and technique terms; items the record marks with a question mark left out."
    if '--apply' in sys.argv: open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
