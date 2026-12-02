const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const s=process.argv[2];
for(const [w,h] of [[390,844],[820,1180],[1280,800]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.route(/^https?:/,r=>r.abort());await p.goto('file:///home/claude/maquette/'+s+'/index.html');await p.waitForTimeout(500);
const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(ov>0)console.log('OVERFLOW',w,ov);await p.screenshot({path:`/tmp/l_${w}.jpg`,fullPage:true,quality:45,type:'jpeg'});
if(w==390){await p.setViewportSize({width:390,height:780});await p.screenshot({path:'/home/claude/maquette/'+s+'/apercu.jpg',type:'jpeg',quality:72,fullPage:false})}await p.close()}
await b.close()})();
