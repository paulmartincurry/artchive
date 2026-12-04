import json, os, subprocess, time, sys
os.makedirs('th', exist_ok=True)
want = set(sys.argv[1:])
while True:
    todo = []
    for l in open('tiles.jsonl'):
        x = json.loads(l)
        if want and x['target'] not in want: continue
        fn = f'th/{x["node"]}.jpg'
        if x['thumb'] and not (os.path.exists(fn) and os.path.getsize(fn) > 500): todo.append((x['thumb'], fn))
    if not todo:
        if os.path.exists('targets_done') and len(open('targets_done').read().split()) >= 9: break
        time.sleep(60); continue
    for u, fn in todo:
        subprocess.run(['curl', '-s', '--http1.1', '-m', '60', u, '-o', fn]); time.sleep(10)
