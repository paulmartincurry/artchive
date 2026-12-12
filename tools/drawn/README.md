# Drawn: line drawings made ahead of time

The Vector room's "Drawn" look reads `images/drawn/<id>.png` (1-bit PNG, 1000 px long side) listed in `data/drawn.json` (`{id: [w, h]}`), and traces it in the browser.

The drawings come from the informative-drawings model (Chan, Durand and Isola, "Learning to generate line drawings that convey geometry and semantics", CVPR 2022; MIT licence), in the ONNX conversion at huggingface.co/rocca/informative-drawings-line-art-onnx (`model.onnx`, 17 MB, not committed).

- `run.py` loads the model with onnxruntime (`pip install onnxruntime`), CPU only.
- `batch.py N` draws the first N works of `queue.json` (`[{id, u: imageUrl, t: taste, b: _broken}]`, artworks sorted by taste), resumable through `done.json`; it waits 4 s between Wikimedia requests and 0.8 s for other hosts, with a plain User-Agent naming the site (Wikimedia refuses "python-urllib"). About 20 works a minute on 4 CPUs.
- Output threshold: model output > 0.6 is paper.
- Then write `data/drawn.json` from the list entries of `done.json`, and run build_pages for the version stamp.

Storage: about 25 KB a drawing. All 20,000 artworks would be about 500 MB, too much for the repo and GitHub Pages (about 1 GB a site), so only the top works by taste are drawn. A bigger rollout needs outside storage.
