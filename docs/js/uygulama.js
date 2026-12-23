/* Telefona uygulama olarak yükleme: Android'de tek düğme, iPhone'da "Ana Ekrana Ekle" adımları. */
(function(){
 if('serviceWorker' in navigator&&/^https?:$/.test(location.protocol))window.addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
 const p=document.getElementById('uygulama');if(!p)return;
 const U=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(U)||(/Macintosh/.test(U)&&navigator.maxTouchPoints>1),yuklu=matchMedia('(display-mode:standalone)').matches||navigator.standalone===true,icte=/Instagram|FBAN|FBAV|TikTok|musical_ly|Line\//i.test(U);
 const b=document.getElementById('uyg-yukle'),adim=document.getElementById('uyg-adim'),son=document.getElementById('uyg-son');let istek=null;
 document.documentElement.classList.toggle('uygulamada',yuklu);
 if(yuklu)son.hidden=false;
 if(icte)document.getElementById('uyg-ic').hidden=false;
 // telefona göre doğru sekme açılsın
 window.addEventListener('panel',e=>{if(e.detail!==p||p.dataset.acildi)return;p.dataset.acildi='1';const s=p.querySelector('.sek [data-s='+(ios?'ios':'android')+']');if(s)s.click();});
 window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();istek=e;b.hidden=false;adim.hidden=true;});
 b.addEventListener('click',async()=>{if(!istek)return;istek.prompt();const c=await istek.userChoice;istek=null;b.hidden=true;if(c.outcome!=='accepted')adim.hidden=false;});
 window.addEventListener('appinstalled',()=>{b.hidden=true;adim.hidden=true;son.hidden=false;});
})();
