import asyncio,base64,json,sys
from playwright.async_api import async_playwright
exec(open('/home/claude/mvt/q.py').read())
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1400,'height':900})
        await c.add_init_script("try{localStorage.setItem('pvWelcomeSeen','1')}catch(e){}")
        await c.route("**/*", lambda r: r.fulfill(status=200,content_type="image/png",body=PNG) if r.request.resource_type=="image" and "localhost" not in r.request.url else r.continue_())
        pg=await c.new_page(); errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
        await pg.goto("http://localhost:8768/index.html",wait_until="domcontentloaded"); await pg.wait_for_timeout(9000)
        await pg.evaluate("()=>window.__pvRestP"); await pg.wait_for_timeout(2000)
        out={}
        for q,_ in Q:
            inp=pg.locator('#searchInput'); await inp.fill(q); await inp.press('Enter'); await pg.wait_for_timeout(4200)
            out[q]=await pg.evaluate("()=>state.currentList.slice(0,24).map(w=>[w.id,w.title,w.artist])")
        json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False); print('errors',errs[:5]); await b.close()
asyncio.run(main())
