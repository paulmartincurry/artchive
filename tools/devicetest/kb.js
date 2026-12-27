// Temporary: bugs 1-3 on the iPhone simulator against this branch, served from the runner.
const fs=require('fs');(async()=>{fs.mkdirSync('out',{recursive:true});const d=await require('./drivers')('ios','out');
const say=(ok,n,x)=>console.log(ok?'PASS':'FAIL',n,x===undefined?'':JSON.stringify(x));
const until=async(f,ms,...a)=>{const t=Date.now();for(;;){let v=null;try{v=await d.js(f,...a)}catch(e){}if(v&&!/^ERR/.test(v))return v;if(Date.now()-t>ms)return null;await d.wait(400)}};
const box=s=>d.js(s=>{const e=[...document.querySelectorAll(s)].find(e=>e.getBoundingClientRect().width);if(!e)return null;const r=e.getBoundingClientRect(),o=visualViewport.offsetTop;return[r.x+r.width/2,r.y+r.height/2-o]},s);
const tap=async s=>{for(let i=0;i<20;i++){const b=await box(s);if(b){await d.wait(500);const c=await box(s);await d.tap(c||b);return}await d.wait(500)}throw Error('nothing to tap '+s)};
const open=async()=>{await d.goto('#w/VAULT-554');await until(()=>window.__pvRestReady&&document.querySelector('.lightbox.open')&&document.getElementById('lbImage').naturalWidth>0,90000);await d.wait(3000)};
try{await open();await tap('.pv-ph-bar [data-k=dl]');await d.wait(1500);say(await d.js(()=>!document.querySelector('.pv-dl').hidden&&!document.querySelector('header').contains(document.elementFromPoint(innerWidth/2,30))),'Download sheet leaves the header down');await d.shot('1-dl');
await open();await tap('.pv-ph-bar [data-k=studio]');await d.wait(4000);await tap('.pv-rm-t[data-tool=collage]');await until(()=>window.pvCut&&pvCut.state().pieces.length===1,60000);await d.wait(2500);
for(const round of [1,2]){
await d.js(()=>{const q=document.querySelector('.pv-cut-q'),x=document.querySelector('.pv-cut .pv-dx');x.scrollTop+=q.getBoundingClientRect().top-innerHeight+130});await d.wait(600);await d.shot(round+'-2-before');
await tap('.pv-cut-q');await d.wait(2500);await d.shot(round+'-3-keys');if(round===1)await d.type('skull');else await d.type('cat');await d.wait(4500);await d.shot(round+'-4-typed');
const m=()=>d.js(()=>{const r=document.querySelector('.pv-cut-q').getBoundingClientRect(),v=visualViewport,l=document.querySelector('.pv-rm-rail'),a=l.getBoundingClientRect(),s=document.querySelector('.pv-cut canvas').getBoundingClientRect(),P=document.querySelector('.pv-cut').getBoundingClientRect();return{scale:v.scale,q:[r.top,r.bottom].map(Math.round),val:document.querySelector('.pv-cut-q').value,off:Math.round(v.offsetTop),h:Math.round(v.height),inner:innerHeight,panel:[P.top,P.bottom].map(Math.round),rail:Math.round(a.top),railSeen:l.contains(document.elementFromPoint(innerWidth/2,a.top+20)),typing:document.documentElement.classList.contains('pv-typing'),sheet:[s.top,s.bottom].map(Math.round),n:pvCut.state().pieces.length,res:document.querySelectorAll('.pv-cut-res button').length}});
let x=await m();say(x.typing&&x.q[0]>=x.off-1&&x.q[1]<=x.off+x.h&&x.val.length>1&&!(x.railSeen&&x.rail<x.off+x.h),'search box in sight over the keyboard, round '+round,x);
if(round===1){await tap('.pv-cut-res button:nth-of-type(2)');await d.wait(2500);await d.shot('5-picked');await tap('.pv-cut-lk .pv-dx-acts [data-look=whole]');await until(()=>pvCut.state().pieces.length>1,30000)}else await d.hideKeys();
await d.wait(2500);x=await m();say(!x.typing&&x.sheet[1]>100&&x.sheet[0]>=0&&x.off===0&&x.scale===1&&x.railSeen,'sheet and tool bar back, round '+round,x);await d.shot(round+'-6-after');}
}catch(e){console.log('STOPPED',e.message);await d.shot('stuck').catch(()=>{})}process.exit(0)})().catch(e=>{console.log('STOPPED',e);process.exit(1)});
// 2
