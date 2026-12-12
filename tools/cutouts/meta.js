const fs=require('fs');const W=require('./load.js');
const det=JSON.parse(fs.readFileSync('/home/user/artchive/data/detail.json'));
const see=JSON.parse(fs.readFileSync('/home/user/artchive/data/see.json'));
const ids=new Set(JSON.parse(fs.readFileSync('pool.json')).slice(0,+(process.argv[2]||4000)).map(p=>p.id));const o={};
for(const w of W)if(ids.has(w.id))o[w.id]={t:w.title||'',a:w.artist||'',s:(see[w.id]||'').split('Feel:')[0],mg:w.medGroup||'',pal:(w.palette||[])[0]||'',tags:String((det[w.id]||{}).searchTags||''),pal5:((det[w.id]||{}).palette||w.palette||[]),em:w.emotionShort||''};
fs.writeFileSync('meta.json',JSON.stringify(o));console.log(Object.keys(o).length);
