import json,subprocess,os,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
C=json.load(open('cand.json'))
def go(r):
    fn=f"th/{r['id']}.jpg"
    if os.path.exists(fn): return
    b=subprocess.run(['curl','-s','-m','60',f"https://1.api.artsmia.org/{r['id']}.jpg"],capture_output=True).stdout
    try: im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((360,360)); im.save(fn,quality=85)
    except Exception: pass
with ThreadPoolExecutor(6) as ex: list(ex.map(go,C))
print(len(os.listdir('th')))
