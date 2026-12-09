#!/usr/bin/env python3
"""Rebuild data/works.js from data/works/*.jsonl and order.json.
Run once after cloning (data/works.js is not in git). Refuses to overwrite a
works.js that differs from the parts unless --force, so unsplit edits are safe."""
import json,os,sys,hashlib,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=R+'/data/works'; O=json.load(open(D+'/order.json'))
L={}
for p in glob.glob(D+'/*.jsonl'):
    for ln in open(p,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if ln: L[json.loads(ln)['id']]=ln
assert len(L)==O['count']==len(O['order']),'parts and order.json disagree'
out=O['pre']+','.join(L[i] for i in O['order'])+O['suf']
h=hashlib.sha256(out.encode()).hexdigest(); assert h==O['sha256'],'joined file does not match the recorded hash'
p=R+'/data/works.js'
if os.path.exists(p):
    cur=hashlib.sha256(open(p,'rb').read()).hexdigest()
    if cur==h: print('works.js already up to date'); sys.exit()
    if '--force' not in sys.argv: sys.exit('data/works.js differs from the parts (unsplit edits?). Run tools/works_split.py, or join with --force to discard them.')
open(p,'w',encoding='utf-8').write(out); print('joined',len(L),'works')
