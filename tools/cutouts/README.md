# Cutouts for the Cutting table

`data/cuts.json` holds precomputed cut-outs: for each work, a box `b` and outline polygons `p` (0–1000 of the image frame), theme indexes `t` and a main colour `c`.

How they are made (sandbox paths are hard-coded to /home/claude/cut and /home/claude/cut2; copy these files there):
1. `npm i onnxruntime-node sharp @huggingface/transformers` in /home/claude/cut and fetch onnx-community/BiRefNet_lite once.
2. `pool.js` ranks candidate works into `pool.json` (single-subject works by taste); `meta.js` reads titles and tags from data/site.js and detail.json.
3. `run.sh` runs `cut.js` in batches of 120 (memory), writing 512 px masks to `masks/`. About 3 a minute on the sandbox CPU.
4. `trace.py` traces masks to polygons (`cuts_raw.json`) and drops bad ones (empty, whole frame, scattered, soft edges); `sheet.py` draws contact sheets to look at.
5. `build_cuts.py data/cuts.json` writes the site file with themes. Then run tools/build_pages.py so the version stamp covers it.
