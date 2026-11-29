import json,re
D=json.load(open('det.json'))
DROP=set('''50563 13460 56220 34470 26662 26669 33220 41665 47375 47398 48628 6443 9144 43550 71807 55874 56249 62312 55272 81365 70666 71217 73701 46739 70757 49393 16355 50286 55793 70368 41059 31262 38007 78114 87259 40405 72280 69670 20397 11384 45116 9702 44070'''.split())
keep={}
for k,a in D.items():
    if k in DROP: continue
    if any(c.get('attribution') for c in a['creators']): continue
    if any('©' in r for r in a['rights']) or 'Public Domain' not in a['rights'] or not a['can_download']: continue
    dc=a['date_created']
    if not dc or 'unknown' in dc.lower() or dc=='20th century': continue
    if (a['date_created_latest'] or 0)>1930: continue
    ms=(a['medium_support'] or '').lower()
    jp=any(re.search(r'Utagawa|Tsukioka|Ikeda Eisen|Hirosada|Hokusai|Utamaro|Toshikata|Gekk|Kunichika',c['party']['full_name']) for c in a['creators'])
    if jp and ('woodblock' in ms or 'colored ink on paper' in ms or 'ink on paper' in ms): continue
    keep[k]=a
json.dump(sorted(keep),open('sel.json','w')); print(len(keep))
import collections; print(collections.Counter(a['department']['name'] for a in keep.values()))
