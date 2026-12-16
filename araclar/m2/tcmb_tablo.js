const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1000}});
await p.goto('https://evds3.tcmb.gov.tr/charts/portlet/'+process.argv[2]+'/tr',{waitUntil:'networkidle',timeout:60000}).catch(e=>console.log('nav',e.message));
await p.waitForTimeout(4000);
const rows=await p.$$eval('table tr',trs=>trs.map(tr=>[...tr.querySelectorAll('th,td')].map(c=>c.innerText.trim())));
const h=rows.find(r=>r.includes('Tarih'))||rows[0];const ci=h.indexOf(process.argv[3]);console.log("cols",h.length,"idx",ci,h.slice(0,4).join(","));
rows.slice(0,8).forEach(r=>console.log(r[0],'|',r[1],'|',r[ci]));await b.close()})();
