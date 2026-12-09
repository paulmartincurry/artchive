import json
from PIL import Image,ImageDraw
R=json.load(open('rk.json'))
P=[780,781,782,789,790,791,792,795,800,801,811,815,816,824,826,827,832,833,835,837,840,841,847,852,853,856,857,862,863,864,866,869,876,877,880,881,882,884,887,889,893,897,899,901,902,903,905,906,907,908,909,913,914,915,924,925,927,928,934,945,947,952,953,954,956,957]
json.dump(P,open('p6rank.json','w')); json.dump([R[k]['id'] for k in P],open('picks6.json','w'))
for s in range(0,len(P),25):
    W=Image.new('RGB',(5*384,5*400),'black'); d=ImageDraw.Draw(W)
    for j,k in enumerate(P[s:s+25]):
        im=Image.open(f'th/{R[k]["id"]}.jpg').convert('RGB'); im.thumbnail((380,380)); x,y=(j%5)*384,(j//5)*400; W.paste(im,(x,y)); d.text((x+3,y+384),f'{k} {R[k]["id"]} {R[k]["t"][:40]}',fill='yellow')
    W.save(f'p6_{s}.jpg',quality=80)
print(len(P))
