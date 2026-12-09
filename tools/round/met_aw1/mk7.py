import json,re,sys
R=json.load(open('rk.json'))
P=[0,1,2,3,4,6,7,8,10,11,12,13,14,15,16,17,19,20,21,22,23,26,28,29,30,32,34,35,36,38,39,43,45,46,47,55,56,57,64,67,68,71,73,75,80,81,87,89,94,100,105,106,108,109,111,112,114,117,118,119,120,125,130,135,136,137,138,139,140,142,144,145,148,151,153,154,157,158,159,160,161,162,163,166,167,173,175,176,177,178,179]
ws=open('/home/claude/artchive/data/works.js').read()
out=[]
for k in P:
    r=R[k]; o=json.load(open(f'obj/{r["id"]}.json'))
    on = f'/search/{r["id"]}"' in ws or ('"'+o['accessionNumber']+'"' in ws or 'accession number '+o['accessionNumber'] in ws)
    tt = o['title'][:25] in ws
    print(k,r['id'],o['artistPrefix'],'|',o['artistDisplayName'],o['artistEndDate'],'|',o.get('artistSuffix'),'|',o['title'][:50],'|',o['objectDate'],'|',o['medium'][:30],r['w'],r['h'],'ONSITE' if on else '','TITLE' if tt else '')
    out.append(r['id'])
json.dump(P,open('p7rank.json','w'))
