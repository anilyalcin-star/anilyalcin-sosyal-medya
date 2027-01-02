const {chromium}=require('playwright');const [,,U,P,T,G]=process.argv;let h=0;const ok=(a,b,c)=>{if(!b)h++;console.log(b?'TAMAM':'HATA',a,(c||'').replace(/\s+/g,' ').slice(0,170))};
(async()=>{const g=await (await fetch(U+'data/gundem.json?x='+Date.now())).json();const bas=g.paragraflar.map(p=>p.split('. ')[0]);ok('veri tarihi',g.tarihYazi===T,g.tarihYazi);const b=await chromium.launch();
await Promise.all([[1366,820],[390,844]].map(async([w,y])=>{const p=await b.newPage({viewport:{width:w,height:y},isMobile:w<500,hasTouch:w<500});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto(U,{waitUntil:'load',timeout:25000});await p.waitForTimeout(3500);const gz=await p.textContent('.gunluk');ok(w+' ana sayfa haberi',gz.includes(bas[0])&&gz.includes(T),gz);await p.screenshot({path:P+w+'_ana.png'});
const alt=await p.evaluate(()=>document.body.innerText.slice(-400));ok(w+' kur şeridi',/5[0-9],\d\d/.test(alt)&&/\d\.\d{3}/.test(alt),alt.slice(-120));
await p.evaluate(()=>location.hash='#gundem');await p.waitForTimeout(1300);const t=await p.innerText('#gundem');ok(w+' haberler',bas.every(x=>t.includes(x))&&t.includes(G),t.slice(0,80));await p.screenshot({path:P+w+'_gundem.png'});
ok(w+' taşma yok',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
await p.evaluate(()=>location.hash='#kredi');await p.waitForTimeout(1200);const k=await p.evaluate(()=>document.querySelector('#kredi').textContent);ok(w+' kredi',/2,84/.test(k)&&k.includes(T));await p.screenshot({path:P+w+'_kredi.png'});
ok(w+' sayfa hatası yok',!e.length,e.join('|'));await p.close()}));await b.close();console.log('SONUÇ:',h?h+' hata':'hepsi tamam')})()
