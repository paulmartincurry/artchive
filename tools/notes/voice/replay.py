"""Re-apply every data/voice-notes-*.json to works.js where the note on main still equals `old`.
Use after resetting data/works to origin/main and joining (see CLAUDE.md, stale works.js)."""
import json, glob, os
p = 'data/works.js'; src = open(p, encoding='utf-8').read(); a0, a1 = src.index('['), src.rindex(']') + 1
works = json.loads(src[a0:a1]); by = {w['id']: w for w in works}; n = s = 0
for f in sorted(glob.glob('data/voice-notes-*.json'), key=lambda x: int(x.rsplit('-', 1)[1][:-5])):
    for i, r in json.load(open(f, encoding='utf-8')).items():
        w = by.get(i)
        if w and w.get('note') == r['old']: w['note'] = r['note']; n += 1
        elif w and w.get('note') != r['note']: s += 1; print('skipped (note changed on main):', i)
open(p, 'w', encoding='utf-8').write(src[:a0] + json.dumps(works, ensure_ascii=False, separators=(',', ':')) + src[a1:])
print('replayed', n, 'skipped', s)
