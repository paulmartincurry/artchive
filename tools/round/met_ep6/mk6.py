import json,re
R=json.load(open('rk.json'))
P=[780,781,782,789,790,791,792,795,798,800,801,802,803,811,812,814,815,816,817,821,824,826,827,830,832,833,835,836,837,840,841,846,847,852,853,855,856,857,861,862,863,864,865,866,869,870,871,876,877,880,881,882,884,887,889,890,892,893,895,896,897,899,901,902,903,905,906,907,908,909,910,911,913,914,915,919,924,925,927,928,930,933,934,939,944,945,947,952,953,954,956,957]
ws=open('/home/claude/artchive/data/works.js').read()
out=[]
for k in P:
    r=R[k]; o=json.load(open(f'obj/{r["id"]}.json'))
    on = f'/search/{r["id"]}"' in ws or o['accessionNumber'] in ws and ('"'+o['accessionNumber']+'"' in ws or 'accession number '+o['accessionNumber'] in ws)
    print(k,r['id'],o['artistPrefix'],'|',o['artistDisplayName'],'|',o.get('artistSuffix'),'|',o['title'][:50],'|',o['objectDate'],'|',o['medium'][:30],r['w'],r['h'],'ONSITE' if on else '')
    out.append(r['id'])
json.dump(out,open('picks6.json','w'))
