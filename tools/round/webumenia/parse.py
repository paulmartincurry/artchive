import json,re,html,os
exec(open('ann.py').read())
k=json.load(open('keep1.json'))
out={}
for i in A:
    id=k[i]; f=id.replace(':','_')
    t=open(f'en/{f}.html',encoding='utf8').read()
    tt=html.unescape(re.search(r'<title>(.*?)</title>',t,re.S).group(1)).strip()
    t2=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    s=html.unescape(re.sub(r'<[^>]+>','\n',t2)); lines=[l.strip() for l in s.split('\n') if l.strip()]
    def fld(name):
        for j,l in enumerate(lines):
            if l==name+':' : return lines[j+1]
        return None
    v=json.load(open(f'v2/{f}.json'))['data']
    out[id]={'i':i,'pagetitle':tt,'material':fld('material'),'technique':fld('technique'),'meas':fld('measurements'),'work':fld('work type'),'inst':fld('institution'),'inv':fld('inventory number'),'lic':fld('licence'),'date':fld('date'),
      'auth':[(a['name'],a.get('birth_date'),a.get('death_date'),a.get('role')) for a in v.get('authorities',[])]}
json.dump(out,open('meta.json','w'),ensure_ascii=False,indent=0)
print(len(out))
