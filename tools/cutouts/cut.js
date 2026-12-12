const ort=require('/home/claude/cut/node_modules/onnxruntime-node');const sharp=require('/home/claude/cut/node_modules/sharp');const fs=require('fs');sharp.cache(false);sharp.concurrency(1);
const M='/home/claude/cut/node_modules/@huggingface/transformers/.cache/onnx-community/BiRefNet_lite/onnx/model.onnx';
const D='/home/claude/cut2/';const pool=JSON.parse(fs.readFileSync(D+'pool.json'));const lim=+process.argv[2]||pool.length;
const done=new Set(fs.readdirSync(D+'masks').map(f=>f.replace('.png','')));
const bad=new Set((fs.existsSync(D+'fail.log')?fs.readFileSync(D+'fail.log','utf8'):'').split('\n').map(l=>l.split('\t')[0]));
const todo=pool.slice(0,lim).filter(p=>!done.has(p.id)&&!bad.has(p.id)).slice(0,120);
async function get(u){if(u.startsWith('images/'))u='https://www.paulmartincurry.com/artchive/'+u;
 for(let i=0;i<4;i++){try{const r=await fetch(u,{headers:{'User-Agent':'artchive-cut/1.0 (image cutouts for the Artchive)'},signal:AbortSignal.timeout(40000)});
  if(r.status===429||r.status>=500){await new Promise(z=>setTimeout(z,5000*(i+1)));continue}
  if(!r.ok)throw new Error('HTTP '+r.status);return Buffer.from(await r.arrayBuffer())}catch(e){if(i==3)throw e;await new Promise(z=>setTimeout(z,3000))}}throw new Error('retries')}
(async()=>{const s=await ort.InferenceSession.create(M,{intraOpNumThreads:4,interOpNumThreads:1,graphOptimizationLevel:'all',enableCpuMemArena:false,enableMemPattern:false});
const mean=[0.485,0.456,0.406],sd=[0.229,0.224,0.225];const x=new Float32Array(3*1048576);
let q=[];const pre=k=>{while(q.length<4&&k.i<todo.length){const p=todo[k.i++];q.push({p,b:get(p.u).catch(e=>e)})}};const k={i:0};pre(k);
let n=0;while(q.length){const {p,b:bp}=q.shift();pre(k);const b=await bp;
 if(b instanceof Error){fs.appendFileSync(D+'fail.log',p.id+'\t'+b.message+'\n');continue}
 try{const img=sharp(b);const meta=await img.metadata();const {data}=await sharp(b).flatten({background:'#ffffff'}).resize(1024,1024,{fit:'fill'}).removeAlpha().raw().toBuffer({resolveWithObject:true});
 for(let i=0;i<1048576;i++)for(let c=0;c<3;c++)x[c*1048576+i]=(data[i*3+c]/255-mean[c])/sd[c];
 const o=await s.run({input_image:new ort.Tensor('float32',x,[1,3,1024,1024])});const v=o.output_image.data;
 const m=Buffer.alloc(1048576);let lo=Infinity,hi=-Infinity;for(let i=0;i<v.length;i++){if(v[i]<lo)lo=v[i];if(v[i]>hi)hi=v[i]}
 const sig=(lo<-0.01||hi>1.01);for(let i=0;i<1048576;i++){let a=v[i];if(sig)a=1/(1+Math.exp(-a));m[i]=Math.max(0,Math.min(255,Math.round(a*255)))}
 const W=meta.width,H=meta.height,sc=512/Math.max(W,H);
 await sharp(m,{raw:{width:1024,height:1024,channels:1}}).resize(Math.round(W*sc),Math.round(H*sc),{fit:'fill'}).toColourspace('b-w').png().toFile(D+'masks/'+p.id+'.png');
 await sharp(b).flatten({background:'#ffffff'}).resize(160,160,{fit:'inside'}).jpeg({quality:80}).toFile(D+'sm/'+p.id+'.jpg');fs.appendFileSync(D+'done.log',p.id+'\t'+W+'\t'+H+'\n');n++;if(n%25==0)console.log(new Date().toISOString(),n,'/',todo.length)}catch(e){fs.appendFileSync(D+'fail.log',p.id+'\t'+e.message+'\n')}}
console.log('finished',n)})();
