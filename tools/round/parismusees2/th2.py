import json, os, subprocess, time, sys
order = sys.argv[1:]
rows = [json.loads(l) for l in open('tiles.jsonl')]
for tg in order:
    for x in rows:
        if x['target'] != tg or not x['thumb']: continue
        fn = f'th/{x["node"]}.jpg'
        if os.path.exists(fn) and os.path.getsize(fn) > 500: continue
        subprocess.run(['curl', '-s', '--http1.1', '-m', '60', x['thumb'], '-o', fn]); time.sleep(1)
    print('done', tg, flush=True)
