const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch();const f='file://'+path.resolve(process.argv[2]),o=process.argv[3],tam=process.argv[4];
const al=async(d,ad,q)=>{const p=await(await b.newContext({viewport:{width:11339,height:3780},deviceScaleFactor:d})).newPage();await p.goto(f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:ad,type:'jpeg',quality:q});return p};
const p=await al(.2,o+'-onizleme.jpg',92);
console.log(await p.evaluate(()=>{const mm=v=>Math.round(v/3.7795);return [...document.querySelectorAll('.a:not(svg):not(.foto)')].map(e=>{const r=e.getBoundingClientRect();return e.className.replace('a ','')+' x'+mm(r.left)+'-'+mm(r.right)+' y'+mm(r.top)+'-'+mm(r.bottom)}).join('\n')}));
if(tam){await p.pdf({path:o+'.pdf',width:'3000mm',height:'1000mm',printBackground:true,pageRanges:'1'});await al(.75,o+'.jpg',92)}await b.close()})()
