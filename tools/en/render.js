// English Instagram motion-graphics renderer.
// Topics with "beats" use promo.html (fast-cut promo style, owner's choice 2026-12-12); others use scene.html.
// usage: node tools/en/render.js <topics_en.json> <id> <words.json> <out.mp4> [--frames t1,t2,...]
// words.json = the "words" array from creative_get_flow_run_status of the narrator TTS (text,start,end).
// Prints "END <seconds>". Voice starts at 1.0 s in the video; video ends 3.5 s after the last word.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');
(async()=>{
 const a=process.argv.slice(2);const fi=a.indexOf('--frames');const frames=fi>=0?a[fi+1].split(',').map(Number):null;
 const [topicsF,id,wordsF,out]=a;
 const topic=JSON.parse(fs.readFileSync(topicsF)).find(t=>String(t.id)===String(id));if(!topic)throw new Error('topic not found '+id);
 const words=JSON.parse(fs.readFileSync(wordsF));const END=+(topic.beats?Math.max(words[words.length-1].end+1.0+3.2,61):words[words.length-1].end+1.0+3.5).toFixed(2);const FPS=30; // promo: minimum 61 s (owner: at least 1 minute)
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 const PROMO=!!topic.beats;await p.goto('file://'+path.resolve(__dirname,PROMO?'promo.html':'scene.html'));await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(([t,w,e])=>SETUP(t,w,e),[topic,words,END]);
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 const CUTS=await p.evaluate(()=>window.CUTS||[]);
 if(frames){for(const t of frames){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}_${t}.png`})}await b.close();console.log('END',END);console.log('CUTS: '+CUTS.join(','));return}
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const N=Math.round(END*FPS);
 for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:90});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%450==0)console.error('frame',i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 console.log('END',END,'frames',N);console.log('CUTS: '+CUTS.join(','));
})();
