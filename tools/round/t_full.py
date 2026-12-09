import asyncio, base64
from playwright.async_api import async_playwright
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
async def search(pg,q):
    inp=pg.locator('#searchInput'); await inp.fill(q); await inp.press('Enter'); await pg.wait_for_timeout(3000)
N="()=>state.currentList.length"
PL="""()=>{const g=document.getElementById('galleryGrid');const p=g.querySelector('.pv-placard');if(!p)return null;const a=p.getBoundingClientRect();let o=0;[...g.querySelectorAll('.art-piece')].forEach(c=>{if(c===p)return;const b=c.getBoundingClientRect();if(b.height&&a.left<b.right-1&&a.right>b.left+1&&a.top<b.bottom-1&&a.bottom>b.top+1)o++});const cs=getComputedStyle(p);const h=p.querySelector('h3');return {text:p.innerText.replace(/\\n+/g,' | ').slice(0,90),overlap:o,w:Math.round(a.width),h:Math.round(a.height),bg:cs.backgroundColor,fg:getComputedStyle(h).color,inView:a.top<innerHeight&&a.bottom>0}}"""
async def ctx_new(b,vp,touch=False):
    c=await b.new_context(viewport=vp,has_touch=touch,is_mobile=touch)
    await c.add_init_script("try{localStorage.setItem('pvWelcomeSeen','1')}catch(e){}")
    await c.route("**/*", lambda r: r.fulfill(status=200,content_type="image/png",body=PNG) if r.request.resource_type=="image" and "localhost" not in r.request.url else r.continue_())
    return c
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); errs=[]
        c=await ctx_new(b,{'width':1400,'height':900}); pg=await c.new_page(); pg.on("pageerror", lambda e: errs.append('desk '+str(e)[:200]))
        await pg.goto("http://localhost:8768/index.html",wait_until="domcontentloaded"); await pg.wait_for_timeout(8000)
        all0=await pg.evaluate(N); print('wall', all0)
        P='#pvPop'
        await pg.locator('[data-pv-tool="era"]').first.click(force=True); await pg.wait_for_timeout(900)
        box=await pg.evaluate("()=>{const e=document.querySelector('.pv-tl');if(!e)return null;const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}")
        if box:
            x,y,w,h=box; await pg.mouse.move(x+w*0.55,y+h*0.4); await pg.mouse.down(); await pg.mouse.move(x+w*0.8,y+h*0.4,steps=8); await pg.mouse.up(); await pg.wait_for_timeout(2500)
        print('era span:', bool(box), await pg.evaluate(N)); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
        await pg.locator('[data-pv-tool="region"]').first.click(force=True); await pg.wait_for_timeout(2000)
        rs=pg.locator('.pv-map-name'); k=await rs.count()
        for i in range(min(2,k)): await rs.nth(i).click(); await pg.wait_for_timeout(1300)
        print('two regions:', k, await pg.evaluate(N)); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
        await pg.locator('[data-pv-tool="medium"]').first.click(force=True); await pg.wait_for_timeout(900)
        ms=pg.locator('button.pv-opt')
        if await ms.count(): await ms.first.click(force=True); await pg.wait_for_timeout(1500)
        print('medium:', await ms.count(), await pg.evaluate(N)); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
        cl=pg.locator('[data-pv-clear]:visible').first
        print('clear control:', await cl.count())
        if await cl.count(): await cl.click(); await pg.wait_for_timeout(2500)
        print('cleared:', await pg.evaluate(N))
        await pg.locator('[data-pv-tool="tone"]').first.click(force=True); await pg.wait_for_timeout(900); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        await pg.locator('[data-pv-show="writing"]').first.click(force=True); await pg.wait_for_timeout(3000); print('writing:', await pg.evaluate(N))
        tools=await pg.evaluate("()=>[...document.querySelectorAll('[data-pv-tool]')].filter(e=>e.offsetParent).map(e=>e.dataset.pvTool)"); print('writing row:', tools)
        for tool in tools[:3]:
            await pg.locator(f'[data-pv-tool="{tool}"]').first.click(force=True); await pg.wait_for_timeout(700); o=pg.locator('button.pv-opt')
            if await o.count(): await o.first.click(force=True); await pg.wait_for_timeout(1300)
            print(' ',tool, await pg.evaluate(N)); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        cl=pg.locator('[data-pv-clear]:visible').first
        if await cl.count(): await cl.click(); await pg.wait_for_timeout(2500)
        await pg.locator('[data-pv-show="writing"]').first.click(force=True); await pg.wait_for_timeout(2500)
        card=pg.locator('#galleryGrid .art-piece').first; await card.hover(); await pg.wait_for_timeout(1200)
        print('peek shown:', await pg.evaluate("()=>!!document.querySelector('.pv-peek')"))
        await card.click(force=True); await pg.wait_for_timeout(1200); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(500); print('reader:', (await pg.title())[:60]); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
        await pg.locator('[data-pv-show="both"]').first.click(force=True); await pg.wait_for_timeout(1500)
        await search(pg,'guernica'); await pg.wait_for_timeout(3500)
        # light mode + placard
        await search(pg,'pulp fiction'); d=await pg.evaluate(PL); print('dark placard', d)
        await pg.locator('.pv-theme:visible').first.click(force=True); await pg.wait_for_timeout(800); l=await pg.evaluate(PL); print('light placard', l, '| body bg', await pg.evaluate("()=>getComputedStyle(document.body).backgroundColor"))
        await pg.screenshot(path='/tmp/light.png')
        # save + download pile untouched this round
        await c.close()
        c=await ctx_new(b,{'width':390,'height':844},True); pg=await c.new_page(); pg.on("pageerror", lambda e: errs.append('phone '+str(e)[:200]))
        await pg.goto("http://localhost:8768/index.html?q=christopher+nolan",wait_until="domcontentloaded"); await pg.wait_for_timeout(10000)
        print('phone placard', await pg.evaluate(PL)); await pg.screenshot(path='/tmp/phone.png')
        await pg.goto("http://localhost:8768/index.html?q=blue+boy",wait_until="domcontentloaded"); await pg.wait_for_timeout(9000)
        print('phone blue boy:', await pg.evaluate("()=>state.currentList[0].title"), '| scroll width ok:', await pg.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1"))
        await pg.locator('#galleryGrid .art-piece:not(.pv-placard)').first.tap(); await pg.wait_for_timeout(1500); print('phone open:', (await pg.title())[:50], '| share visible:', await pg.locator('#lbShareBtn').is_visible())
        print('errors', errs[:6]); await b.close()
asyncio.run(main())
