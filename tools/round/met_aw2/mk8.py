import json,re,sys
R=json.load(open('rk.json'))
P=[183, 185, 187, 189, 193, 195, 196, 198, 199, 200, 204, 206, 207, 208, 209, 214, 215, 216, 218, 221, 225, 227, 233, 234, 236, 238, 239, 241, 245, 246, 248, 250, 252, 255, 256, 258, 259, 263, 267, 275, 276, 277, 278, 279, 283, 288, 290, 291, 297, 298, 300, 303, 305, 307, 309, 312, 319, 327, 328, 330, 332, 338, 343, 344, 346, 347, 348, 349, 350, 352, 353, 356, 229, 251, 336, 321, 313, 235, 292, 253]
ws=open('/home/claude/artchive/data/works.js').read()
out=[]
for k in P:
    r=R[k]; o=json.load(open(f'obj/{r["id"]}.json'))
    on = f'/search/{r["id"]}"' in ws or ('"'+o['accessionNumber']+'"' in ws or 'accession number '+o['accessionNumber'] in ws)
    tt = o['title'][:25] in ws
    print(k,r['id'],o['artistPrefix'],'|',o['artistDisplayName'],o['artistEndDate'],'|',o.get('artistSuffix'),'|',o['title'][:50],'|',o['objectDate'],'|',o['medium'][:30],r['w'],r['h'],'ONSITE' if on else '','TITLE' if tt else '')
    out.append(r['id'])
json.dump(P,open('p8rank.json','w'))
