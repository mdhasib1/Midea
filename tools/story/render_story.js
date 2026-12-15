// Bangla story renderer (owner 2026-12-15): Instagram @mdhasibdeveloper probashi stories.
// usage: node tools/story/render_story.js <stories_bn.json> <story id> <part n> <words.json> <out.mp4> [--frames t1,t2,...]
// words.json = [{text,start,end}] from creative_transcribe_audio of the narrator TTS. Voice starts at 1.0 s.
// Video ends 4.5 s after the last word (end card). Prints "END <seconds>".
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {spawn}=require('child_process');
(async()=>{
 const a=process.argv.slice(2);const fi=a.indexOf('--frames');const frames=fi>=0?a[fi+1].split(',').map(Number):null;
 const [storiesF,id,pn,wordsF,out]=a;
 const story=JSON.parse(fs.readFileSync(storiesF)).find(s=>String(s.id)===String(id));if(!story)throw new Error('story not found '+id);
 const part=story.parts.find(p=>String(p.n)===String(pn));if(!part)throw new Error('part not found '+pn);
 const words=JSON.parse(fs.readFileSync(wordsF));const sp=words.filter(w=>!/^\[.*\]$/.test(String(w.text).trim()));
 const END=+(sp[sp.length-1].end+1.0+4.5).toFixed(2);const FPS=30;
 if(END>179.5)console.error('WARNING: video longer than 179.5 s ('+END+')');
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='warning')console.error('WARN',m.text())});
 await p.goto('file://'+path.resolve(__dirname,'story.html'));await p.evaluate(()=>document.fonts.ready);
 await p.evaluate(([s,pt,w,e])=>SETUP(s,pt,w,e),[story,part,words,END]);
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 if(frames){for(const t of frames){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${out}_${t}.png`})}await b.close();console.log('END',END);return}
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const N=Math.round(END*FPS);
 for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:88});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%900==0)console.error('frame',i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();
 if(errs.length){console.error('PAGE ERRORS',errs);process.exit(1)}
 console.log('END',END,'frames',N);
})();
