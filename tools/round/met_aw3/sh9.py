import json
from PIL import Image,ImageDraw
R=json.load(open('rk.json'))
P=[368, 372, 374, 375, 377, 378, 382, 383, 384, 385, 386, 387, 390, 391, 398, 404, 410, 414, 416, 417, 418, 422, 423, 424, 427, 431, 435, 436, 439, 442, 443, 445, 447, 451, 455, 457, 458, 464, 465, 466, 469, 471, 474, 475, 476, 481, 489, 491, 494, 497, 503, 510, 513, 514, 517, 518, 520, 521, 526, 529, 530, 532, 533, 536]
json.dump(P,open('p9rank.json','w')); json.dump([R[k]['id'] for k in P],open('picks9.json','w'))
for s in range(0,len(P),25):
    W=Image.new('RGB',(5*384,5*400),'black'); d=ImageDraw.Draw(W)
    for j,k in enumerate(P[s:s+25]):
        im=Image.open(f'th/{R[k]["id"]}.jpg').convert('RGB'); im.thumbnail((380,380)); x,y=(j%5)*384,(j//5)*400; W.paste(im,(x,y)); d.text((x+3,y+384),f'{k} {R[k]["id"]} {R[k]["t"][:40]}',fill='yellow')
    W.save(f'p9_{s}.jpg',quality=80)
print(len(P))
