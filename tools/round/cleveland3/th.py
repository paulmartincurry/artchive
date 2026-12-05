import json,subprocess,os,io,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
P=json.load(open('pool.json'))
def go(p):
    fn=f"th/{p['id']}.jpg"
    if os.path.exists(fn): return
    r=subprocess.run(['curl','-s','-m','60',p['web']],capture_output=True)
    try:
        im=Image.open(io.BytesIO(r.stdout)).convert('RGB'); im.thumbnail((360,360)); im.save(fn,quality=85)
    except Exception as e: pass
with ThreadPoolExecutor(8) as ex: list(ex.map(go,P))
print(len(os.listdir('th')))
