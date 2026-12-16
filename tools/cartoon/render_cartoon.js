// Cartoon reel renderer (owner 2026-12-15). usage: node tools/cartoon/render_cartoon.js <episode.json> <out.mp4> [--frames t1,t2,..] [--cover cover.png (shown 0-0.6 s)]
// episode.json lines need {dur, env} (env = 12.5 Hz loudness digits 0-9 from the sandbox analysis). Prints "END <s>" and line starts.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');
(async()=>{
 const a=process.argv.slice(2);const fi=a.indexOf('--frames');const frames=fi>=0?a[fi+1].split(',').map(Number):null;
 const ci=a.indexOf('--cover');const [epF,out]=a;const ep=JSON.parse(fs.readFileSync(epF));if(ci>=0)ep.cover='file://'+path.resolve(a[ci+1]);
 for(const l of ep.lines)if(l.dur==null){l.dur=Math.max(1.5,l.text.length*0.075);console.error('WARN no dur for line',l.id)}
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+path.resolve(__dirname,'cartoon.html'));await p.evaluate(()=>document.fonts.ready);
 const END=await p.evaluate(e=>SETUP(e),ep);if(ep.cover)await p.evaluate(()=>new Promise(r=>{const i=document.getElementById('cov');if(i.complete&&i.naturalWidth)r();else{i.onload=r;i.onerror=r}}));
 const starts=await p.evaluate(()=>LINES.map(l=>[l.id,+l.start.toFixed(3)]));const shots=await p.evaluate(()=>SHOTS.map(s=>[s.bg,+s.start.toFixed(2),+s.end.toFixed(2)]));console.error('SHOTS',JSON.stringify(shots));
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 if(frames){for(const t of frames){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}_${t}.png`})}await b.close();if(errs.length)console.error('PAGE ERRORS',errs);console.log('END',END);console.log('STARTS',JSON.stringify(starts));return}
 const FPS=25;const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const N=Math.round(END*FPS);
 for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%750==0)console.error('frame',i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 console.log('END',END,'frames',N);console.log('STARTS',JSON.stringify(starts));
})();
