import asyncio,base64,json
from playwright.async_api import async_playwright
PNG=base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==")
K=[('saturn eating his son','Saturn Devouring'),('great wave','Great Wave'),('the kiss klimt','The Kiss'),('raft of medusa','Raft of the Medusa'),('nightmare fuseli','The Nightmare'),('wanderer above the sea of fog','Wanderer above'),('isle of the dead','Isle of the Dead'),('arnolfini','Arnolfini'),('garden of earthly delights','Earthly Delights'),('las meninas','Las Meninas'),('fighting temeraire','Temeraire'),('the last of england','Last of England'),('lemminkainen mother',"Lemminkäinen's Mother"),('wounded angel','Wounded Angel'),('ozymandias','Ozymandias'),('because i could not stop for death','Because I could not stop'),('tyger tyger','Tyger'),('the raven poe','The Raven'),('blue boy','The Blue Boy'),('abundance of egypt','Abundance of Egypt'),
('guan yu surgery','Guan Yu'),('kusunoki last stand','hail of arrows'),('mirror riddle poem','Mirror with felines'),('giant frog samurai','giant frog'),('almshouse','Almshouse'),('hill jar han dynasty','hill jar'),('ex-voto italian','ex-voto')]
O=['grief','storm at sea','lovers','skull','tiger','volcano','winter night','prayer','melancholy','cats','harvest','shipwreck']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); c=await b.new_context(viewport={'width':1400,'height':900})
        await c.add_init_script("try{localStorage.setItem('pvWelcomeSeen','1')}catch(e){}")
        await c.route("**/*", lambda r: r.fulfill(status=200,content_type="image/png",body=PNG) if r.request.resource_type=="image" and "localhost" not in r.request.url else r.continue_())
        pg=await c.new_page(); errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)[:150]))
        await pg.goto("http://localhost:8768/index.html",wait_until="domcontentloaded"); await pg.wait_for_timeout(9000)
        hit=0; miss=[]
        for q,t in K:
            inp=pg.locator('#searchInput'); await inp.fill(q); await inp.press('Enter'); await pg.wait_for_timeout(3800)
            top=await pg.evaluate("()=>state.currentList.slice(0,5).map(w=>w.title)")
            ok=any(t.lower() in (x or '').lower() for x in top); hit+=ok
            if not ok: miss.append((q,top[:3]))
        print('known top5', hit,'/',len(K)); [print(' miss',m) for m in miss]
        for q in O:
            inp=pg.locator('#searchInput'); await inp.fill(q); await inp.press('Enter'); await pg.wait_for_timeout(3500)
            n=await pg.evaluate("()=>state.currentList.length"); top=await pg.evaluate("()=>state.currentList.slice(0,4).map(w=>w.title)")
            print(' ',q,n,top)
        print('errors',errs[:5]); await b.close()
asyncio.run(main())
