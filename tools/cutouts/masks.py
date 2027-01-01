"""Cuts every boxed thing out of its picture ahead of time, so Cut it out on the Canvas is instant (21 Dec 2026).

For each work in data/boxes.json, SAM 2.1 tiny (Apache 2.0, the q4 ONNX files from onnx-community/sam2.1-hiera-tiny-ONNX) is asked
for the thing inside each box. It sees the box with a fifth of its size round it, from our own 1,600 px copy. The answer is kept as
the model's own 256 x 256 score map (128 is the edge, one step is 1/16), as a small WebP, because the Canvas moves and softens the
edge itself. js/cutout.js does the same thing live for anything that is not here.

  python3 tools/cutouts/masks.py MODEL_DIR OUT_DIR --part 0/2      # resumable: a work whose file exists is skipped

Writes OUT_DIR/<id>.json: {"cat": {"c": [x0, y0, x1, y1] the part of the picture the map covers, "q": the model's own score, "m": base64 WebP}}.
"""
import argparse, base64, io, json, os, sys, time, urllib.request
import numpy as np, onnxruntime as ort
from PIL import Image

FILES = 'https://files.openartchive.com/'
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MEAN, STD = np.array([.485, .456, .406], np.float32), np.array([.229, .224, .225], np.float32)
PAD = .2


def order():
    """Works people are likeliest to meet first."""
    taste = {}
    for f in sorted(os.listdir(os.path.join(ROOT, 'data', 'works'))):
        if f.endswith('.jsonl'):
            for line in open(os.path.join(ROOT, 'data', 'works', f), encoding='utf-8'):
                w = json.loads(line)
                taste[w['id']] = max(w.get('taste') or 0, w.get('fame') or 0)
    return lambda i: -taste.get(i, 0)


def there(i):
    """True when the bucket already has this work's outlines."""
    try: return urllib.request.urlopen(urllib.request.Request(FILES + f'cut/{i}.json', method='HEAD', headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).status == 200
    except Exception: return False


def main():
    a = argparse.ArgumentParser()
    a.add_argument('models'); a.add_argument('out'); a.add_argument('--part', default='0/1'); a.add_argument('--threads', type=int, default=2); a.add_argument('--limit', type=int, default=0); a.add_argument('--new', action='store_true', help='skip works the bucket already has'); a.add_argument('--ids', default='', help='only these works, comma separated')
    a = a.parse_args(); k, n = map(int, a.part.split('/'))
    so = ort.SessionOptions(); so.intra_op_num_threads = a.threads
    enc = ort.InferenceSession(os.path.join(a.models, 'vision_encoder_q4.onnx'), so)
    dec = ort.InferenceSession(os.path.join(a.models, 'prompt_encoder_mask_decoder_q4.onnx'), so)
    boxes = json.load(open(os.path.join(ROOT, 'data', 'boxes.json')))['w']
    ids = [i for i in a.ids.split(',') if i in boxes] if a.ids else sorted(boxes, key=order())[k::n]
    done, t0 = 0, time.time()
    for i in ids:
        f = os.path.join(a.out, i + '.json')
        if os.path.exists(f) or a.new and there(i): continue
        try:
            r = urllib.request.Request(f'https://files.openartchive.com/screen/{i}.webp', headers={'User-Agent': 'Mozilla/5.0'})
            im = Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert('RGB')
        except Exception as e:
            print('skip', i, str(e)[:60], flush=True); continue
        W, H = im.size; res = {}
        for name, b in boxes[i].items():
            B = [b[0] * W, b[1] * H, b[2] * W, b[3] * H]; p = PAD * max(B[2] - B[0], B[3] - B[1])
            c = [max(0, int(B[0] - p)), max(0, int(B[1] - p)), min(W, int(B[2] + p)), min(H, int(B[3] + p))]
            cw, ch = c[2] - c[0], c[3] - c[1]
            if cw < 24 or ch < 24: continue
            x = ((np.asarray(im.crop(c).resize((1024, 1024), 2), np.float32) / 255 - MEAN) / STD).transpose(2, 0, 1)[None]
            e = enc.run(None, {'pixel_values': x})
            box = [(B[0] - c[0]) * 1024 / cw, (B[1] - c[1]) * 1024 / ch, (B[2] - c[0]) * 1024 / cw, (B[3] - c[1]) * 1024 / ch]
            iou, m, _ = dec.run(None, {'input_points': np.zeros((1, 1, 0, 2), np.float32), 'input_labels': np.zeros((1, 1, 0), np.int64), 'input_boxes': np.array([[box]], np.float32),
                                       'image_embeddings.0': e[0], 'image_embeddings.1': e[1], 'image_embeddings.2': e[2]})
            q = int(np.argmax(iou[0, 0])); g = np.clip(m[0, 0, q] * 16 + 128, 0, 255).astype(np.uint8)
            buf = io.BytesIO(); Image.fromarray(g).save(buf, 'WEBP', quality=45, method=4)
            res[name] = {'c': [round(c[0] / W, 4), round(c[1] / H, 4), round(c[2] / W, 4), round(c[3] / H, 4)], 'q': round(float(iou[0, 0, q]), 2), 'm': base64.b64encode(buf.getvalue()).decode()}
        json.dump(res, open(f + '.tmp', 'w'), separators=(',', ':')); os.replace(f + '.tmp', f); done += 1
        if done % 50 == 0: print(done, len(ids), round((time.time() - t0) / done, 2), 's a work', flush=True)
        if a.limit and done >= a.limit: break


if __name__ == '__main__':
    main()
