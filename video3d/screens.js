// Rendert alle Handy-Bildschirme aus <V>/spec.json nach <V>/screens/<name>.png
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const V=process.argv[2];const dir=__dirname+'/'+V;const spec=JSON.parse(fs.readFileSync(dir+'/spec.json','utf8'));
 fs.mkdirSync(dir+'/screens',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:393,height:852},deviceScaleFactor:2.5});
 for(const [n,s] of Object.entries(spec.screens)){await p.goto('file://'+__dirname+'/screens.html?'+encodeURIComponent(JSON.stringify(s)));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:`${dir}/screens/${n}.png`});}
 await b.close();console.log('screens ok');})();
