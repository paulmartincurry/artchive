import json,re,sys
from PIL import Image, ImageDraw
D=json.load(open('det.json')); S=json.load(open(sys.argv[1])); S.sort(key=lambda k:(D[k]['department']['name'],int(k)))
for s in range(0,len(S),28):
    sh=Image.new('RGB',(7*258,4*300),(70,0,70)); d=ImageDraw.Draw(sh)
    for j,k in enumerate(S[s:s+28]):
        im=Image.open(f'l/{k}.jpg').convert('RGB'); im.thumbnail((254,262)); x=(j%7)*258+2; y=(j//7)*300+2; sh.paste(im,(x+(254-im.width)//2,y))
        a=D[k]; c=a['creators'][0]['party']['full_name'] if a['creators'] else ''
        d.text((x+2,y+264),f'{k} {re.sub(r"[^ -~]","",c)[:20]}',fill=(255,255,255)); d.text((x+2,y+278),re.sub(r"[^ -~]","",a['title'])[:38],fill=(220,220,160))
    sh.save(f'{sys.argv[2]}_{s:03d}.jpg',quality=80)
print(len(S))
