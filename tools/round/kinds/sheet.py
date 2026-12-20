"""Contact sheets: python3 sheet.py <round>  -> /home/user/kw/<round>/sheet_N.jpg from cand.json thumbs (numbered)."""
import json, sys, os
from PIL import Image, ImageDraw
r = sys.argv[1]; D = f'/home/user/kw/{r}'; C = json.load(open(f'{D}/cand.json'))
S = int(sys.argv[2]) if len(sys.argv) > 2 else 230; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6; per = int(sys.argv[4]) if len(sys.argv) > 4 else 36
ok = [c for c in C if os.path.exists(f"{D}/th/{c['k']}.jpg")]
for part in range(0, len(ok), per):
    ch = ok[part:part + per]; rows = (len(ch) + cols - 1) // cols
    sh = Image.new('RGB', (cols * S, rows * (S + 26)), 'white'); dr = ImageDraw.Draw(sh)
    for i, c in enumerate(ch):
        try: im = Image.open(f"{D}/th/{c['k']}.jpg").convert('RGB')
        except Exception: continue
        im.thumbnail((S - 6, S - 6)); x, y = (i % cols) * S, (i // cols) * (S + 26); sh.paste(im, (x + 3, y + 3))
        dr.text((x + 3, y + S), f"{c['k']} {c.get('t','')[:34]}", fill='black'); dr.text((x + 3, y + S + 11), c.get('t','')[34:70], fill='black')
    sh.save(f'{D}/sheet_{part // per}.jpg', quality=82)
print(len(ok), 'sheets', (len(ok) + per - 1) // per)
