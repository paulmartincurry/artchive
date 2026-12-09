import json
from PIL import Image,ImageDraw
R=json.load(open('rk.json'))
P=[183, 185, 187, 189, 193, 195, 196, 198, 199, 200, 204, 206, 207, 208, 209, 214, 215, 216, 218, 221, 225, 227, 233, 234, 236, 238, 239, 241, 245, 246, 248, 250, 252, 255, 256, 258, 259, 263, 275, 276, 277, 278, 279, 283, 288, 290, 291, 297, 298, 300, 303, 305, 307, 309, 312, 319, 327, 328, 330, 332, 338, 343, 344, 346, 347, 348, 349, 350, 352, 353, 356, 229, 235, 292]
json.dump(P,open('p8rank.json','w')); json.dump([R[k]['id'] for k in P],open('picks8.json','w'))
for s in range(0,len(P),25):
    W=Image.new('RGB',(5*384,5*400),'black'); d=ImageDraw.Draw(W)
    for j,k in enumerate(P[s:s+25]):
        im=Image.open(f'th/{R[k]["id"]}.jpg').convert('RGB'); im.thumbnail((380,380)); x,y=(j%5)*384,(j//5)*400; W.paste(im,(x,y)); d.text((x+3,y+384),f'{k} {R[k]["id"]} {R[k]["t"][:40]}',fill='yellow')
    W.save(f'p8_{s}.jpg',quality=80)
print(len(P))
