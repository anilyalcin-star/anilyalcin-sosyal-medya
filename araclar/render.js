const {chromium}=require('playwright');const path=require('path');
(async()=>{const dir=process.argv[2];const b=await chromium.launch();
for(const [n,w,h] of [['post',1080,1350],['story',1080,1920]]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});await p.goto('file://'+path.resolve(dir,n+'.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.resolve(dir,n+'.png')});const ok=await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+f.weight).join(','));console.log(n,ok);}
await b.close()})();
