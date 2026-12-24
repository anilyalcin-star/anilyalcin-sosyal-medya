/* Uygulama çalışanı: her şeyi önce internetten alır, böylece sitede yapılan güncelleme uygulamada da hemen görünür. İnternet yoksa son görülen hâlini açar.
   Kapatmak gerekirse bu dosyanın içi şununla değiştirilir: self.addEventListener('activate',()=>self.registration.unregister()); */
const DEPO='anilyalcin-8',ILK=['./','css/site.css','css/hareket.css','css/kur.css','js/kur.js','js/panel.js','js/yer.js','js/hareket.js','js/uygulama.js','data/gundem.json','data/bankalar.json','img/nokta-koyu.svg','img/anil-buyuk.webp','img/anil-kucuk.webp','img/fon/istanbul-dik.webp','img/bayrak-k.webp','img/uyg/192.png'];
const anahtar=r=>{const u=new URL(r.url||r,self.location);u.search='';u.hash='';return u.href;};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(DEPO).then(c=>Promise.all(ILK.map(y=>fetch(y,{cache:'no-cache'}).then(r=>r.ok&&c.put(anahtar(y),r)).catch(()=>{})))));});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==DEPO).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin||r.headers.has('range'))return;
 e.respondWith(fetch(r).then(c=>{if(c.ok&&c.type==='basic'){const k=c.clone();e.waitUntil(caches.open(DEPO).then(d=>d.put(anahtar(r),k)));}return c;})
  .catch(()=>caches.match(anahtar(r)).then(c=>c||(r.mode==='navigate'?caches.match(anahtar('./')):undefined)).then(c=>c||Response.error())));});
