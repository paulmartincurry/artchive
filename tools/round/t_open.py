import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1400,'height':900}); await c.add_init_script("try{localStorage.setItem('pvWelcomeSeen','1')}catch(e){}")
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8768/index.html'); await pg.wait_for_timeout(4000)
        for q,vid in [('ethiopian saint george dragon','VAULT-12759'),('tibetan mandala chakrasamvara','VAULT-12749'),('benin queen mother head','VAULT-12671'),('kendi lid','VAULT-12690')]:
            inp=pg.locator('#searchInput'); await inp.fill(q); await inp.press('Enter'); await pg.wait_for_timeout(5000)
            top=await pg.evaluate("()=>state.currentList.slice(0,3).map(w=>w.id+' '+w.title.slice(0,30))")
            await pg.goto(f'http://localhost:8768/index.html#w/{vid}'); await pg.wait_for_timeout(5000)
            info=await pg.evaluate("()=>{const i=document.querySelector('#stageImageWrap img');const f=[...document.querySelectorAll('a')].filter(a=>/full-size/i.test(a.textContent)&&a.offsetParent).map(a=>a.href);return {nw:i&&i.naturalWidth,src:i&&i.src.slice(0,70),full:f.slice(0,1),title:document.title.slice(0,60)}}")
            print(q,'|',top,'|',info)
            await pg.goto('http://localhost:8768/index.html'); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='/tmp/mia_wall.png')
        pg2=await c.new_page(); await pg2.goto('http://localhost:8768/w/'+__import__('json').loads(open('data/works.js').read()[open('data/works.js').read().index('['):open('data/works.js').read().rindex(']')+1])[-1]['slug']+'.html'); await pg2.wait_for_timeout(3000)
        print('page', await pg2.title(), await pg2.evaluate("()=>{const i=document.querySelector('img');return i&&i.naturalWidth}"))
        print('errors',errs); await b.close()
asyncio.run(main())
