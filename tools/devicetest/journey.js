const pw=require('/opt/node-tools/node_modules/playwright');
const [,, eng, dev] = process.argv;
const URL=process.env.BASE||'https://www.paulmartincurry.com/artchive/';
const tag=(eng+'-'+dev).replace(/\W+/g,'_');
const log=(...a)=>console.log('['+tag+']',...a);
(async()=>{
  const b = await pw[eng].launch();
  const opts={...(dev==='desk'?{viewport:{width:1440,height:900}}:pw.devices[dev]), deviceScaleFactor:1, acceptDownloads:true}; if(process.env.LOCAL){} 
  const ctx = await b.newContext(opts);
  const p = await ctx.newPage();
  const errs=[];
  p.on('pageerror',e=>errs.push('PAGEERR '+e.message));
  p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))errs.push('CONSOLE '+m.text().slice(0,200))});
  const touch=!!opts.hasTouch;
  const tap=async (loc)=>{ if(touch) await loc.tap({timeout:8000}); else await loc.click({timeout:8000}); };
  let n=0; const shot=async(name)=>p.screenshot({path:`${tag}-${String(++n).padStart(2,'0')}-${name}.png`});
  const step=async(name,fn)=>{try{await fn();log('OK',name)}catch(e){log('FAIL',name,e.message.split('\n')[0]);await shot('FAIL-'+name).catch(()=>{})}};
  const overflow=()=>p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1?('h-overflow '+document.documentElement.scrollWidth):'');
  await p.goto(URL,{waitUntil:'domcontentloaded',timeout:60000});
  await step('welcome shows',async()=>{await p.waitForSelector('.pv-welcome.show',{timeout:8000});await p.waitForTimeout(1500);await shot('welcome');
    const r=await p.evaluate(()=>{const i=document.querySelector('.pv-welcome-in').getBoundingClientRect();return {top:i.top,bottom:i.bottom,h:innerHeight}});log('card',JSON.stringify(r));
    await p.mouse.click(5,5); if(touch) await p.touchscreen.tap(8,8);
    await p.waitForSelector('.pv-welcome',{state:'hidden',timeout:4000});});
  await step('wall scroll',async()=>{const a=await p.locator('#galleryGrid img').count();
    for(let i=0;i<8;i++){await p.evaluate(()=>scrollBy(0,1500));await p.waitForTimeout(600);}
    const c=await p.locator('#galleryGrid img').count(); log('tiles',a,'->',c, await overflow()); if(c<=a) throw Error('no more tiles'); await shot('scrolled'); await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(500)});
  await step('search guernica',async()=>{const s=p.locator('#searchInput'); await tap(s); await s.fill('Guernica'); await p.keyboard.press('Enter'); await p.waitForTimeout(3500); await shot('search-guernica'); log('first title',await p.evaluate(()=>{const t=document.querySelector('#galleryGrid [data-id], #galleryGrid .art-card');return t&&t.innerText.slice(0,60)}), await overflow());});
  await step('search storm at sea',async()=>{const s=p.locator('#searchInput'); await s.fill('storm at sea'); await p.keyboard.press('Enter'); await p.waitForTimeout(3500); await shot('search-storm'); const c=await p.locator('#galleryGrid img').count(); log('results imgs',c); if(!c) throw Error('no results');});
  await step('open work',async()=>{ const t=p.locator('#galleryGrid img').first(); await tap(t); await p.waitForSelector('#lightbox.active, #lightbox.open, #lightbox[aria-hidden="false"]',{timeout:8000}).catch(()=>{}); await p.waitForTimeout(2500); await shot('open'); log('lb', await p.evaluate(()=>{const l=document.getElementById('lightbox');return l.className+' title='+document.getElementById('lbTitle').innerText.slice(0,50)+' hash='+location.hash}), await overflow());
    await p.evaluate(()=>{const a=document.querySelector('.lightbox-aside');if(a)a.scrollTop=a.scrollHeight}); await p.waitForTimeout(600); await shot('open-scrolled');});
  for (const id of ['lbPairBtn','lbStudioBtn','lbDetailBtn','lbPrintBtn']) {
    await step('room '+id, async()=>{ const btn=p.locator('#'+id); if(!(await btn.isVisible())) { await btn.scrollIntoViewIfNeeded(); } await tap(btn); await p.waitForTimeout(3500); await shot(id);
      const vis=await p.evaluate(()=>[...document.querySelectorAll('body > *')].filter(e=>{const s=getComputedStyle(e);return s.position==='fixed'&&s.display!=='none'&&s.visibility!=='hidden'&&+s.zIndex>=100&&e.getBoundingClientRect().height>200}).map(e=>e.className||e.id).join(','));
      log('overlay:',vis, await overflow());
      const x=p.locator('.pv-dip-x:visible').first(); const bb=await x.boundingBox().catch(()=>null); log('close btn box',JSON.stringify(bb));
      log('room buttons:', await p.evaluate(()=>[...document.querySelectorAll('.pv-dip button, .pv-dip a, [class*=pv-st] button')].filter(b=>b.offsetParent&&b.innerText.trim()).map(b=>b.innerText.trim().slice(0,18)).join(' | ')));
      if(id==='lbPairBtn'){ await tap(p.getByText('Save & share',{exact:false}).first()).catch(e=>log('no save&share')); await p.waitForTimeout(1500); await shot('pair-share'); log('share buttons:', await p.evaluate(()=>[...document.querySelectorAll('.pv-dip button, .pv-dip a')].filter(b=>b.offsetParent&&b.innerText.trim()).map(b=>b.innerText.trim().slice(0,18)).join(' | '))); }
      const dl=p.locator('.pv-dip button:visible, .pv-dip a:visible').filter({hasText:/^\s*(download|save image|download print pdf)/i}).and(p.locator(':enabled')).first();
      if(await dl.count()){ const lbl=(await dl.innerText()).trim(); const [d]=await Promise.all([p.waitForEvent('download',{timeout:45000}).catch(()=>null), tap(dl)]); log('download',JSON.stringify(lbl),'->',d?d.suggestedFilename():'NONE'); await p.waitForTimeout(800); await shot(id+'-afterdl'); } else log('no download button');
      await tap(x).catch(async e=>{log('x tap failed',e.message.split('\n')[0]); await p.keyboard.press('Escape')}); await p.waitForTimeout(900); await shot(id+'-closed');
      log('after close lb=',await p.evaluate(()=>document.getElementById('lightbox').className));
    });
  }
  await step('save work',async()=>{ const s=p.locator('#lbSaveBtn'); await s.scrollIntoViewIfNeeded(); await tap(s); await p.waitForTimeout(1000); await shot('saved-tap'); log('saved count',await p.locator('#savedCount').innerText());});
  await step('close work',async()=>{ await tap(p.locator('#stageBackBtn')); await p.waitForTimeout(800); log('hash after close',await p.evaluate(()=>location.hash+' lb='+document.getElementById('lightbox').className));});
  await step('saved view',async()=>{ await tap(p.locator('#savedFilterBtn')); await p.waitForTimeout(2500); await shot('saved'); log('saved imgs',await p.locator('#galleryGrid img').count(), await overflow());
    await p.evaluate(()=>log_y=scrollY).catch(()=>{}); log('scrollY in saved',await p.evaluate(()=>scrollY)); const pile=p.locator('#downloadPileBtn'); if(await pile.isVisible()){ await tap(pile); await p.waitForTimeout(400); const [d]=await Promise.all([p.waitForEvent('download',{timeout:90000}).catch(()=>null), tap(p.getByText('Deck size'))]); log('pile ->', d?d.suggestedFilename():'NONE'); if(d){await d.saveAs('/tmp/dev/'+tag+'-pile.zip')} } else log('pile button not visible'); });
  await step('writing',async()=>{ await p.goto(URL+'?q=ozymandias',{waitUntil:'domcontentloaded'}); await p.waitForFunction(()=>window.__pvRestReady,null,{timeout:30000}); await p.waitForTimeout(3000); await shot('q-ozy'); const t=p.locator('#galleryGrid > *').first(); await tap(t); await p.waitForTimeout(2500); await shot('writing-open'); log('writing icons',await p.evaluate(()=>[...document.querySelectorAll('#pvToolRow button, #pvToolRow a')].filter(b=>b.getBoundingClientRect().width>0).map(b=>b.id||b.getAttribute('aria-label')).join(',')), await overflow());
    await tap(p.locator('#lbPrintBtn')); await p.waitForTimeout(3000); await shot('poster'); await p.keyboard.press('Escape'); await p.waitForTimeout(500);});
  await step('deep #w link',async()=>{ await p.goto(URL+'#w/VAULT-554',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000); await shot('deep-w'); log(await p.evaluate(()=>document.getElementById('lbTitle').innerText), await overflow());});
  await step('work page',async()=>{ const r=await p.goto(URL+'w/'+await p.evaluate(async()=>{return (window.SEED_WORKS||[]).find(w=>w.id==='VAULT-554')?.slug||''}) + '.html'); await p.waitForTimeout(2000); await shot('workpage'); log('status',r.status(), await overflow());});
  await step('questions page',async()=>{ const r=await p.goto(URL+'rights.html'); await p.waitForTimeout(1500); await shot('rights'); log('status',r.status(), await overflow()); await p.evaluate(()=>scrollTo(0,99999)); await p.waitForTimeout(500); await shot('rights-end');});
  log('ERRORS:\n'+errs.join('\n'));
  await b.close();
})();
