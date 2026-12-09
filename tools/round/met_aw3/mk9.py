import json,re,sys
R=json.load(open('rk.json'))
P=[368, 372, 374, 375, 377, 378, 380, 381, 382, 383, 384, 385, 386, 387, 388, 390, 391, 394, 397, 398, 401, 403, 404, 410, 414, 416, 417, 418, 419, 422, 423, 424, 427, 428, 431, 435, 436, 439, 440, 442, 443, 445, 446, 447, 451, 455, 457, 458, 464, 465, 466, 468, 469, 471, 474, 475, 476, 481, 485, 486, 489, 491, 494, 497, 498, 503, 507, 510, 511, 512, 513, 514, 517, 518, 519, 520, 521, 522, 526, 529, 530, 532, 533, 536]
ws=open('/home/claude/artchive/data/works.js').read()
out=[]
for k in P:
    r=R[k]; o=json.load(open(f'obj/{r["id"]}.json'))
    on = f'/search/{r["id"]}"' in ws or ('"'+o['accessionNumber']+'"' in ws or 'accession number '+o['accessionNumber'] in ws)
    tt = o['title'][:25] in ws
    print(k,r['id'],o['artistPrefix'],'|',o['artistDisplayName'],o['artistEndDate'],'|',o.get('artistSuffix'),'|',o['title'][:50],'|',o['objectDate'],'|',o['medium'][:30],r['w'],r['h'],'ONSITE' if on else '','TITLE' if tt else '')
    out.append(r['id'])
json.dump(P,open('p9rank.json','w'))
