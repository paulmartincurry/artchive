import json
s=open('/home/claude/artchive/data/works.js').read(); A=json.loads(s[s.index('['):s.rindex(']')+1])
def label_only(grow=None, host=None):
    xs=[w for w in A if w.get('itemType')=='art' and not (w.get('note') or '').strip()
        and (grow is None or w.get('grow') in (grow if isinstance(grow,(list,tuple)) else [grow]))
        and (host is None or host in (w.get('sourceUrl') or ''))]
    xs.sort(key=lambda w:-(w.get('taste') or 0)); return xs
