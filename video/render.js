const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
(async()=>{
 const [,,V,mode,ts]=process.argv;const dir=__dirname+'/'+V;const D=parseFloat(fs.readFileSync(dir+'/dur.txt','utf8'));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+dir+'/stage.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 fs.writeFileSync(dir+'/events.json',JSON.stringify(await p.evaluate(()=>window.EVENTS)));
 if(mode==='preview'){fs.mkdirSync(dir+'/prev',{recursive:true});for(const t of ts.split(',').map(Number)){await p.evaluate(t=>render(t),t);await p.screenshot({path:`${dir}/prev/f_${t.toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:80});}}
 else if(mode==='full'){const fps=30,N=Math.round(D*fps);
   const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p',dir+'/video_noaudio.mp4'],{stdio:['pipe','inherit','inherit']});
   for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
   ff.stdin.end();await new Promise(r=>ff.on('close',r));}
 await b.close();})();
