const pw=require('/opt/node-tools/node_modules/playwright');
const [,, prof, q] = process.argv;
const P={fast4g:{d:9e6/8,u:1.5e6/8,l:60},slow4g:{d:1.6e6/8,u:750e3/8,l:150},'3g':{d:400e3/8,u:400e3/8,l:400}}[prof];
(async()=>{
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({...pw.devices['Pixel 7'],deviceScaleFactor:1});
  const p = await ctx.newPage();
  const cdp=await ctx.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:P.l,downloadThroughput:P.d,uploadThroughput:P.u});
  let bytes=0; p.on('response',async r=>{try{const h=await r.headerValue('content-length'); bytes+= +h||0}catch(e){}});
  const t0=Date.now();
  await p.goto(process.env.BASE||'https://www.paulmartincurry.com/artchive/',{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>document.querySelectorAll('#galleryGrid img').length>3,null,{timeout:120000});
  const tTiles=Date.now()-t0;
  await p.waitForFunction(()=>[...document.querySelectorAll('#galleryGrid img')].slice(0,2).every(i=>i.complete&&i.naturalWidth),null,{timeout:120000}).catch(()=>{});
  const tImg=Date.now()-t0;
  await p.waitForSelector('.pv-welcome.show',{timeout:10000}).catch(()=>{});
  await p.waitForTimeout(800); await p.touchscreen.tap(10,10); await p.waitForTimeout(600);
  const sig=()=>p.evaluate(()=>[...document.querySelectorAll('#galleryGrid > *')].slice(0,6).map(e=>e.dataset.id||e.querySelector('img')?.src?.slice(-30)||e.innerText.slice(0,20)).join('|'));
  const before=await sig();
  await p.locator('#searchInput').tap(); 
  const t1=Date.now(); await p.locator('#searchInput').fill(q); await p.keyboard.press('Enter');
  setTimeout(()=>p.screenshot({path:`cold-${prof}-t3${process.env.BASE?'-loc':''}.png`}).catch(()=>{}),3000); setTimeout(()=>p.screenshot({path:`cold-${prof}-t10.png`}).catch(()=>{}),10000);
  let changed=null, last=before, stableSince=Date.now(), samples=[];
  while(Date.now()-t1<90000){ await p.waitForTimeout(250); const s=await sig(); const think=await p.evaluate(()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&/thinking|looking|searching/i.test(x.textContent||'')&&x.offsetParent);return e?e.textContent.trim().slice(0,40):''}); if(s!==before&&!changed){changed=Date.now()-t1} if(s!==last){last=s;stableSince=Date.now();samples.push([Date.now()-t1,think])} if(changed&&Date.now()-stableSince>4000&&!think) break; }
  await p.screenshot({path:`cold-${prof}-${q.replace(/\W/g,'_')}.png`});
  const titles=await p.evaluate(()=>[...document.querySelectorAll('#galleryGrid img')].slice(0,6).map(i=>i.alt).join(' / '));
  console.log(JSON.stringify({prof,q,tilesMs:tTiles,firstImgsMs:tImg,mbBeforeSearch:(bytes/1e6).toFixed(2),firstChangeMs:changed,settledMs:stableSince-t1,changes:samples,rest:await p.evaluate(()=>!!window.__pvRestReady),titles}));
  await b.close();
})();
