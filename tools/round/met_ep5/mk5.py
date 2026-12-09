import json,re
R=json.load(open('rk.json'))
P=[601,602,603,604,606,607,608,609,610,611,614,615,616,618,622,623,624,626,627,633,637,640,641,642,644,645,646,648,652,653,654,656,661,662,666,667,669,671,674,675,676,677,678,681,683,684,685,688,691,692,693,694,696,697,698,699,701,702,703,705,706,708,709,711,712,714,716,722,724,726,728,732,735,736,740,746,747,748,749,753,755,757,758,760,761,762,763,764,768,770,774,775,776,777,778]
ws=open('/home/claude/artchive/data/works.js').read()
out=[]
for k in P:
    r=R[k]; o=json.load(open(f'obj/{r["id"]}.json'))
    on = f'/search/{r["id"]}"' in ws or o['accessionNumber'] in ws and ('"'+o['accessionNumber']+'"' in ws or 'accession number '+o['accessionNumber'] in ws)
    print(k,r['id'],o['artistPrefix'],'|',o['artistDisplayName'],'|',o.get('artistSuffix'),'|',o['title'][:50],'|',o['objectDate'],'|',o['medium'][:30],r['w'],r['h'],'ONSITE' if on else '')
    out.append(r['id'])
json.dump(out,open('picks5.json','w'))
