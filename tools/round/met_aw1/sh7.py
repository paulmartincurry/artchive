import json
from PIL import Image,ImageDraw
R=json.load(open('rk.json'))
P=[0,3,4,6,7,8,10,11,12,13,14,15,16,17,19,20,21,22,23,26,28,29,30,32,34,35,36,38,43,45,46,47,55,57,64,67,68,71,73,75,80,81,87,94,100,105,106,109,111,112,114,117,120,125,135,137,138,140,144,148,153,154,157,158,159,160,161,166,167,173,175,176,178,179]
json.dump(P,open('p7rank.json','w')); json.dump([R[k]['id'] for k in P],open('picks7.json','w'))
for s in range(0,len(P),25):
    W=Image.new('RGB',(5*384,5*400),'black'); d=ImageDraw.Draw(W)
    for j,k in enumerate(P[s:s+25]):
        im=Image.open(f'th/{R[k]["id"]}.jpg').convert('RGB'); im.thumbnail((380,380)); x,y=(j%5)*384,(j//5)*400; W.paste(im,(x,y)); d.text((x+3,y+384),f'{k} {R[k]["id"]} {R[k]["t"][:40]}',fill='yellow')
    W.save(f'p7_{s}.jpg',quality=80)
print(len(P))
