import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(); reqs=[]
        pg.on('request',lambda r: reqs.append(r.url) if ('api' in r.url or 'json' in r.url) else None)
        await pg.goto(sys.argv[1],wait_until='networkidle',timeout=90000); await pg.wait_for_timeout(3000)
        t=await pg.evaluate("()=>document.body.innerText"); print(t[:int(sys.argv[2]) if len(sys.argv)>2 else 6000]); print('REQS',[r for r in reqs][:25])
        await b.close()
asyncio.run(main())
