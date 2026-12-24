// node render3d.js <V> preview "1,3,5"  |  node render3d.js <V> full
const {chromium}=require('playwright');const http=require('http');const path=require('path');
const MIME={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.hdr':'application/octet-stream','.woff':'font/woff','.woff2':'font/woff2','.svg':'image/svg+xml','.json':'application/json'};
function serve(){return new Promise(r=>{const sv=http.createServer((q,res)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(__dirname)||!fs.existsSync(f)){res.writeHead(404);return res.end()}res.writeHead(200,{'Content-Type':MIME[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(res)});sv.listen(0,'127.0.0.1',()=>r(sv))})}const {spawn}=require('child_process');const fs=require('fs');
(async()=>{const [,,V,mode,ts]=process.argv;const dir=__dirname+'/'+V;const D=parseFloat(fs.readFileSync(dir+'/dur.txt','utf8'));
 const b=await chromium.launch({args:['--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log('CONSOLE',m.text().slice(0,300))});
 const sv=await serve();await p.goto(`http://127.0.0.1:${sv.address().port}/${V}_stage.html`);await p.waitForFunction(()=>window.READY,null,{timeout:120000});await p.evaluate(()=>window.READY);
 fs.writeFileSync(dir+'/events.json',JSON.stringify(await p.evaluate(()=>window.EVENTS)));
 if(mode==='preview'){fs.mkdirSync(dir+'/prev',{recursive:true});for(const t of ts.split(',').map(Number)){const t0=Date.now();await p.evaluate(t=>render(t),t);await p.screenshot({path:`${dir}/prev/f_${t.toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:85});console.log('frame',t,Date.now()-t0,'ms')}}
 else{const fps=30,N=Math.round(D*fps);const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p',dir+'/video_noaudio.mp4'],{stdio:['pipe','inherit','inherit']});
  const t0=Date.now();for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%100==0)console.log('frame',i,'/',N,Math.round((Date.now()-t0)/1000)+'s')}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}
 await b.close();sv.close();})();
