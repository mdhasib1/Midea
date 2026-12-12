// usage: node render.js words.json out.mp4 [end_seconds] [fps] [--frames t1,t2,...]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');
(async()=>{
 const A=process.argv.slice(2).filter(a=>!a.startsWith('--')&&!/^[0-9.,]+,/.test(a));const [words,out,endArg,fpsArg]=A;const fi=process.argv.indexOf('--frames');
 const W=JSON.parse(fs.readFileSync(words));const last=W[W.length-1].end;
 const END=parseFloat(endArg||(last+1.0+3.0).toFixed(2));const FPS=parseInt(fpsArg||'30');
 let html=fs.readFileSync(path.join(__dirname,'scene.html'),'utf8').replace('__WORDS__',JSON.stringify(W)).replace('__END__',END);
 const tmp=path.join(__dirname,'_page.html');fs.writeFileSync(tmp,html);
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);
 if(fi>0){for(const t of process.argv[fi+1].split(',')){await p.evaluate(t=>render(t),parseFloat(t));await p.screenshot({path:`${out}_${t}.png`});}await b.close();return}
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const N=Math.round(END*FPS);
 for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.error('frame',i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('END',END,'frames',N);
})();
