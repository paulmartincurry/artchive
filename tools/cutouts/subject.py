"""Finds what a whole picture is of and cuts it out ahead of time, for Cut it out on the Canvas (22 Dec 2026).

A box says where a cat is, not that the picture is of the woman holding it. U2-Net (Apache 2.0, u2net.onnx from the rembg releases)
marks what stands out; SAM 2.1 tiny is asked for the thing in that spot; where the two agree, their scores are added together and kept.
Where they don't, nothing is kept and the Canvas goes by the boxes.

  python3 tools/cutouts/subject.py U2NET.onnx MODEL_DIR OUT_DIR --part 0/3      # resumable: a work whose file exists is skipped
  python3 tools/cutouts/subject.py --merge DIR [DIR ...] OUT_DIR                 # one file a work, ready for the bucket's cut/

Writes OUT_DIR/<id>.json: {} or {"*": {"c": region, "b": the subject's box, "q": how far the two agree, "m": base64 WebP}}, as masks.py does.
"""
import argparse, base64, io, json, os, sys, time, urllib.request
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from masks import MEAN, STD, PAD, ROOT, order, there
AGREE = .78


def art():
    for f in sorted(os.listdir(os.path.join(ROOT, 'data', 'works'))):
        if f.endswith('.jsonl'):
            for line in open(os.path.join(ROOT, 'data', 'works', f), encoding='utf-8'):
                w = json.loads(line)
                if w['id'].startswith('VAULT-'): yield w['id']


def subject(im, U, enc, dec):
    W, H = im.size
    x = np.asarray(im.resize((320, 320), 2), np.float32); x = ((x / max(x.max(), 1) - MEAN) / STD).transpose(2, 0, 1)[None]
    s = U.run(None, {U.get_inputs()[0].name: x})[0][0, 0]; s = (s - s.min()) / (np.ptp(s) + 1e-6)
    ys, xs = np.where(s > .5)
    if not 3000 < len(xs) < 320 * 320 * .8: return None   # a scrap, or nearly the whole picture
    b = [np.quantile(xs, .005) / 320, np.quantile(ys, .005) / 320, (np.quantile(xs, .995) + 1) / 320, (np.quantile(ys, .995) + 1) / 320]
    B = [b[0] * W, b[1] * H, b[2] * W, b[3] * H]; p = PAD * max(B[2] - B[0], B[3] - B[1])
    c = [max(0, int(B[0] - p)), max(0, int(B[1] - p)), min(W, int(B[2] + p)), min(H, int(B[3] + p))]; cw, ch = c[2] - c[0], c[3] - c[1]
    if cw < 48 or ch < 48: return None
    x = ((np.asarray(im.crop(c).resize((1024, 1024), 2), np.float32) / 255 - MEAN) / STD).transpose(2, 0, 1)[None]
    e = enc.run(None, {'pixel_values': x})
    box = [(B[0] - c[0]) * 1024 / cw, (B[1] - c[1]) * 1024 / ch, (B[2] - c[0]) * 1024 / cw, (B[3] - c[1]) * 1024 / ch]
    iou, m, _ = dec.run(None, {'input_points': np.zeros((1, 1, 0, 2), np.float32), 'input_labels': np.zeros((1, 1, 0), np.int64), 'input_boxes': np.array([[box]], np.float32),
                               'image_embeddings.0': e[0], 'image_embeddings.1': e[1], 'image_embeddings.2': e[2]})
    g = np.asarray(Image.fromarray(s.astype(np.float32)).resize((256, 256), 2, box=(c[0] * 320 / W, c[1] * 320 / H, c[2] * 320 / W, c[3] * 320 / H)))
    fit = lambda k: ((m[0, 0, k] > 0) & (g > .5)).sum() / max(1, ((m[0, 0, k] > 0) | (g > .5)).sum())
    k = max(range(m.shape[2]), key=fit); q = float(fit(k))
    if q < AGREE: return {'q': round(q, 2)}
    v = np.clip(g, .003, .997); o = np.clip(m[0, 0, k], -6, 6) + .7 * np.log(v / (1 - v))
    buf = io.BytesIO(); Image.fromarray(np.clip(o * 16 + 128, 0, 255).astype(np.uint8)).save(buf, 'WEBP', quality=45, method=4)
    return {'c': [round(c[0] / W, 4), round(c[1] / H, 4), round(c[2] / W, 4), round(c[3] / H, 4)], 'b': [round(float(t), 4) for t in b], 'q': round(q, 2), 'm': base64.b64encode(buf.getvalue()).decode()}


def merge(*dirs):
    # the workflow's parts too: a work's subject and its boxed things can sit in two different parts, so never upload a part alone
    *dirs, out = dirs; n = 0; os.makedirs(out, exist_ok=True)
    for f in sorted(set().union(*map(os.listdir, dirs))):
        if not f.endswith('.json'): continue
        r = {}
        for d in dirs:
            p = os.path.join(d, f)
            if os.path.exists(p): r.update({k: v for k, v in json.load(open(p)).items() if 'm' in v})
        t = json.dumps(r, separators=(',', ':')); p = os.path.join(out, f)
        if r and not (os.path.exists(p) and open(p).read() == t): open(p, 'w').write(t); n += 1
    print(n, 'new or changed')


def main():
    if sys.argv[1:2] == ['--merge']: return merge(*sys.argv[2:])
    import onnxruntime as ort
    a = argparse.ArgumentParser(); a.add_argument('u2net'); a.add_argument('models'); a.add_argument('out')
    a.add_argument('--part', default='0/1'); a.add_argument('--threads', type=int, default=1); a.add_argument('--limit', type=int, default=0); a.add_argument('--ids', default=''); a.add_argument('--new', action='store_true')
    a = a.parse_args(); n, of = map(int, a.part.split('/')); so = ort.SessionOptions(); so.intra_op_num_threads = a.threads
    U = ort.InferenceSession(a.u2net, so); enc = ort.InferenceSession(os.path.join(a.models, 'vision_encoder_q4.onnx'), so); dec = ort.InferenceSession(os.path.join(a.models, 'prompt_encoder_mask_decoder_q4.onnx'), so)
    ids = a.ids.split(',') if a.ids else sorted(art(), key=order())[n::of]; done, kept, t0 = 0, 0, time.time()
    for i in ids:
        f = os.path.join(a.out, i + '.json')
        if os.path.exists(f) or a.new and there(i): continue
        try:
            r = urllib.request.Request(f'https://files.openartchive.com/screen/{i}.webp', headers={'User-Agent': 'Mozilla/5.0'})
            im = Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=30).read())).convert('RGB')
        except Exception as e:
            print('skip', i, str(e)[:60], flush=True); continue
        s = subject(im, U, enc, dec); done += 1; kept += bool(s and 'm' in s)
        json.dump({'*': s} if s else {}, open(f + '.tmp', 'w'), separators=(',', ':')); os.replace(f + '.tmp', f)
        if done % 50 == 0: print(done, len(ids), 'kept', kept, round((time.time() - t0) / done, 2), 's a work', flush=True)
        if a.limit and done >= a.limit: break


if __name__ == '__main__': main()
