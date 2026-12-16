// usage: node tools/cartoon/render_brand.js <outdir> [thumb.json] [--only-thumbs]  (a thumb entry may set "ep":"cartoon/sXpY.json" to use that episode's own characters)  -> logo.png, youtube_banner.png, facebook_cover.png, thumbnails
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const thumbs=process.argv[3]?JSON.parse(fs.readFileSync(process.argv[3])):[];
 const b=await chromium.launch();
 const jobs=process.argv[4]==='--only-thumbs'?[]:[['logo',1024,1024,'logo()'],['youtube_banner',2560,1440,'ytBanner()'],['facebook_cover',1640,624,'fbCover()']];
 thumbs.forEach(t=>jobs.push(t.cover?[t.file,1080,1920,'cover('+JSON.stringify(t)+')']:[t.file,1280,720,'thumb('+JSON.stringify(t)+')']));
 for(const [name,w,h,fn] of jobs){const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto('file://'+path.resolve(__dirname,'cartoon.html'));await p.addScriptTag({path:path.resolve(__dirname,'brand.js')});
  const job=thumbs.find(t=>t.file===name);if(job&&job.ep){const ep=JSON.parse(fs.readFileSync(job.ep));await p.evaluate(c=>Object.assign(CH,c||{}),ep.chars)}
  await p.evaluate(([f,w,h])=>{document.body.innerHTML=eval(f);for(const e of [document.documentElement,document.body]){e.style.width=w+'px';e.style.height=h+'px'}},[fn,w,h]);
  await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
  await p.screenshot({path:path.join(out,name+'.png'),clip:{x:0,y:0,width:w,height:h}});if(errs.length)console.error(name,errs);console.log('ok',name);await p.close()}
 await b.close()})();
