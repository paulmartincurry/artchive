"""Put a folder of the repo in the R2 bucket under the same path (20 Dec 2026: images/ left GitHub for the bucket).

Usage: python3 tools/r2/tree.py images/parismusees images/crops ...
Each file images/a/b.jpg becomes the key images/a/b.jpg, read at https://files.openartchive.com/images/a/b.jpg.
Skips files the bucket already holds at the same size. Stops if the bucket would pass CAP_GB (Paul's budget).
Keys live in ~/.config/artchive, never the repo.
"""
import os, sys, mimetypes
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upload import client, inventory, BUCKET

CAP_GB = 60.0   # Paul raised the budget from 45 GB on 21 Dec 2026

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    files = []
    for d in sys.argv[1:]:
        if os.path.isfile(d): files.append(d); continue
        for root, _, names in os.walk(d):
            files += [os.path.join(root, n) for n in names if not n.startswith('.')]
    files = [f.replace(os.sep, '/').lstrip('./') for f in files]
    s3 = client(); have, total = inventory(s3)
    todo = [f for f in files if have.get(f) != os.path.getsize(f)]
    add = sum(os.path.getsize(f) for f in todo)
    print(f'bucket now {total/1e9:.2f} GB; {len(todo)} to upload ({add/1e6:.0f} MB), {len(files)-len(todo)} already there')
    if (total + add) / 1e9 > CAP_GB: sys.exit(f'STOP: would pass the {CAP_GB} GB budget. Nothing uploaded.')
    def up(f):
        s3.upload_file(f, BUCKET, f, ExtraArgs={'ContentType': mimetypes.guess_type(f)[0] or 'application/octet-stream',
                                                'CacheControl': 'public, max-age=31536000, immutable'})
    with ThreadPoolExecutor(16) as ex: list(ex.map(up, todo))
    print('done')

if __name__ == '__main__': main()
