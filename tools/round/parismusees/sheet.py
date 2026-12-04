#!/usr/bin/env python3
# sheet.py TARGET START COUNT OUT.jpg [cols] — numbered contact sheet of listed tiles (numbers are positions in the target's list)
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
t, a, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cols = int(sys.argv[5]) if len(sys.argv) > 5 else 10
if t.endswith('.json'): rows = json.load(open(t))
else:
    rows = [json.loads(l) for l in open('tiles.jsonl')]
    rows = [r for r in rows if r['target'] == t]
sel = rows[a:a + n]
W, H, LAB = 200, 200, 30
R = (len(sel) + cols - 1) // cols
img = Image.new('RGB', (cols * W, R * (H + LAB)), (24, 24, 24))
d = ImageDraw.Draw(img)
try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
except Exception: f = ImageFont.load_default()
for i, r in enumerate(sel):
    x, y = (i % cols) * W, (i // cols) * (H + LAB)
    fn = f'th/{r["node"]}.jpg'
    if os.path.exists(fn):
        try:
            im = Image.open(fn).convert('RGB'); im.thumbnail((W - 6, H - 6))
            img.paste(im, (x + (W - im.width) // 2, y + (H - im.height) // 2))
        except Exception: pass
    d.text((x + 3, y + H), f'{a + i} {r["title"][:30]}', fill=(230, 230, 230), font=f)
    d.text((x + 3, y + H + 13), f'{r["date"][:14]} {r["maker"][:18]}', fill=(150, 150, 150), font=f)
img.save(out, quality=82)
print(out, len(sel))
