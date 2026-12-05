import json,os,sys
sys.path.insert(0,'.')
from ann3 import A3
p=json.load(open('picks.json')); r2=json.load(open('picks_r2.json'))
done=set(sys.argv[1:])
for k in p:
  if k in A3 or k in r2 or k in done or not os.path.exists('obj/%s.json'%k): continue
  r=json.load(open('obj/%s.json'%k))
  print('=====',k,r['title'],'| cc0',r['cc0'],len(r['imgs']))
  for f in ['field-oeuvre-auteurs','field-date-production','field-materiaux-technique','field-oeuvre-dimensions','field-oeuvre-types-objet','field-oeuvre-inscriptions','field-commentaire-historique','field-description','field-oeuvre-description-icono']:
    v=r.get(f)
    if v: print(' ',f[6:],':',str(v)[:900])
