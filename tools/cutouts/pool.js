const fs=require('fs');const W=require('./load.js');
const see=JSON.parse(fs.readFileSync('/home/user/artchive/data/see.json'));
const OK=new Set('upload.wikimedia.org images.metmuseum.org www.artic.edu api.nga.gov iiif.micr.io ids.si.edu tile.loc.gov media.getty.edu iiif.nypl.org iiif.wellcomecollection.org 1.api.artsmia.org images.collections.yale.edu d2r83x5xt28klo.cloudfront.net iiif.discovernewfields.org risdmuseum.cdn.picturepark.com cyfrowe-cdn.mnw.art.pl expodelivery.bsz-bw.de www.paulmartincurry.com cdn.staedelmuseum.de cdn-zbiory.mnk.pl local'.split(' '));
const BON={'Sculpture':30,'Craft & Object':28,'Painting':8,'Print':10,'Drawing & Watercolour':6,'Photograph':4,'Poster & Graphic':6,'Textile':-10,'Book & Manuscript':0,'Map & Chart':-100,'Building & Site':-100,'Film still':-100};
const out=[];const mg={};
for(const w of W){if(!w.id.startsWith('VAULT')||w._broken)continue;let h;try{h=new URL(w.imageUrl).host}catch(e){h='local'}
 if(!OK.has(h))continue;if(!w.ar||w.ar<0.35||w.ar>2.6)continue;
 const s=see[w.id]||'';const txt=(w.title+' '+s).toLowerCase();
 let b=BON[w.medGroup]??0;if(b<=-100)continue;
 if(/\b(plate|specimen|bird|flower|butterfl|insect|shell|fish|skull|cat|dog|horse|mask|head|vase|bust|figure|portrait|hand)\b/.test(txt))b+=8;
 if(/\b(landscape|view of|interior|crowd|battle|street|panorama|map|text|calligraph|inscription|page)\b/.test(txt))b-=12;
 out.push({id:w.id,u:w.imageUrl,score:(w.taste||20)+b});mg[w.medGroup]=(mg[w.medGroup]||0)+1}
out.sort((a,b)=>b.score-a.score);fs.writeFileSync('pool.json',JSON.stringify(out));console.log(out.length,JSON.stringify(mg));
