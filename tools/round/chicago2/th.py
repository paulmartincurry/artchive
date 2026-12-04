import json,subprocess,os,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
P={p['id']:p for p in json.load(open('pool.json'))};K=json.load(open('keep.json'))
def go(i):
  fn=f"th/{i}.jpg"
  if os.path.exists(fn): return
  u=f"https://www.artic.edu/iiif/2/{P[i]['image_id']}/full/400,/0/default.jpg"
  r=subprocess.run(['curl','-s','-L','-m','60','-A','artchive-curation (paulmartincurry.com)',u],capture_output=True)
  try:
    im=Image.open(io.BytesIO(r.stdout)).convert('RGB');im.thumbnail((360,360));im.save(fn,quality=85)
  except Exception: pass
with ThreadPoolExecutor(6) as ex: list(ex.map(go,K))
print(len(os.listdir('th')))
