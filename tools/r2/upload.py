"""Upload files to the Artchive's R2 bucket, with a hard stop under the free tier.

Usage: python3 tools/r2/upload.py <prefix> <file> [<file> ...]
  e.g. python3 tools/r2/upload.py drawn/ images/drawn/*.png

Guardrails (Paul, 12 Dec 2026: don't let this run up a bill):
- Refuses to upload if the bucket would pass CAP_GB (60 GB since 21 Dec 2026, about $11 a year at full; 45 GB from 20 Dec 2026, when Paul approved the vault;
  it was 8 GB, under the 10 GB free tier, before that).
- Skips files already in the bucket at the same size (no repeat writes).
- Refuses more than MAX_FILES writes in one run (free tier: 1M writes a month).
Keys live in ~/.config/artchive (r2_account, r2_key_id, r2_secret), never the repo.
"""
import os, sys, boto3
from concurrent.futures import ThreadPoolExecutor

CAP_GB = 60.0
MAX_FILES = 50_000
BUCKET = 'artchive'

def key(n): return open(os.path.expanduser('~/.config/artchive/' + n)).read().strip()

def client():
    return boto3.client('s3', endpoint_url=f"https://{key('r2_account')}.r2.cloudflarestorage.com",
                        aws_access_key_id=key('r2_key_id'), aws_secret_access_key=key('r2_secret'), region_name='auto')

def inventory(s3):
    have, total = {}, 0
    for p in s3.get_paginator('list_objects_v2').paginate(Bucket=BUCKET):
        for o in p.get('Contents', []):
            have[o['Key']] = o['Size']; total += o['Size']
    return have, total

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    prefix, files = sys.argv[1], sys.argv[2:]
    s3 = client(); have, total = inventory(s3)
    todo = [f for f in files if have.get(prefix + os.path.basename(f)) != os.path.getsize(f)]
    add = sum(os.path.getsize(f) for f in todo)
    print(f'bucket now {total/1e9:.3f} GB, {len(todo)} files to upload ({add/1e6:.1f} MB), {len(files)-len(todo)} already there')
    if (total + add) / 1e9 > CAP_GB: sys.exit(f'STOP: would pass the {CAP_GB} GB cap. Nothing uploaded.')
    if len(todo) > MAX_FILES: sys.exit(f'STOP: more than {MAX_FILES} files in one run. Nothing uploaded.')
    ct = {'.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json'}
    def up(f):
        s3.upload_file(f, BUCKET, prefix + os.path.basename(f),
                       ExtraArgs={'ContentType': ct.get(os.path.splitext(f)[1], 'application/octet-stream'),
                                  'CacheControl': 'public, max-age=604800'})
    with ThreadPoolExecutor(16) as ex: list(ex.map(up, todo))
    print('done')

if __name__ == '__main__': main()
