/* Paneller ve sekmeler. Adresteki # hangi paneli gösterirse o açılır (www.anilyalcin.com/#portfoy gibi), geri tuşu çalışır. */
(function(){
 const paneller=[...document.querySelectorAll('.panel')],html=document.documentElement;html.classList.add('js');
 // eski ve anlaşılır adresler -> [panel, sekme]
 const YOL={ana:['ana'],satmak:['talep','sat'],talep:['talep'],almak:['talep','al'],kiraya:['talep','kira'],hizmetler:['talep'],ilanlarim:['portfoy','ilan'],portfoy:['portfoy'],'ilan-haberi':['portfoy','haber'],kredi:['kredi'],gundem:['gundem'],kur:['gundem','kur'],rakamlar:['gundem','rakam'],hakkimda:['hakkimda'],sozler:['hakkimda','soz'],yonlendir:['yonlendir'],sss:['sss'],iletisim:['iletisim'],ofis:['iletisim','ofis'],uygulama:['uygulama']};
 const haber=el=>window.dispatchEvent(new CustomEvent('panel',{detail:el}));
 function sekmeAc(kok,ad,sessiz){
  const d=kok.querySelectorAll('.sek [data-s]'),p=kok.querySelectorAll('.sp');if(![...p].some(x=>x.dataset.s===ad))return;
  d.forEach(b=>{const on=b.dataset.s===ad;b.setAttribute('aria-selected',String(on));b.tabIndex=on?0:-1;});
  p.forEach(x=>{const on=x.dataset.s===ad;x.classList.toggle('on',on);if(on&&!sessiz)haber(x);});
 }
 document.querySelectorAll('.sek').forEach(s=>{const kok=s.closest('.panel')||s.closest('main')||document;
  s.setAttribute('role','tablist');const B=[...s.querySelectorAll('[data-s]')];
  B.forEach((b,i)=>{b.type='button';b.setAttribute('role','tab');b.setAttribute('aria-selected',String(!i));b.tabIndex=i?-1:0;b.addEventListener('click',()=>sekmeAc(kok,b.dataset.s));});
  s.addEventListener('keydown',e=>{const i=B.indexOf(document.activeElement);if(i<0||!/^Arrow(Left|Right)$/.test(e.key))return;e.preventDefault();const n=B[(i+(e.key==='ArrowRight'?1:-1)+B.length)%B.length];n.focus();n.click();});
 });
 // geniş ekranda açık, telefonda dokununca açılan kutular
 const genis=matchMedia('(min-width:681px)'),ayarla=()=>document.querySelectorAll('details.genis').forEach(d=>{d.open=genis.matches;});
 genis.addEventListener('change',ayarla);ayarla();
 document.querySelectorAll('.devam').forEach(b=>b.addEventListener('click',()=>{const k=b.closest('.kisalt')||b.previousElementSibling;k.classList.add('acik');if(window.lenis)lenis.resize();}));
 if(!paneller.length){html.dataset.p='alt';return;}

 const menu=document.getElementById('menu'),mdug=document.querySelector('.mdug');
 function menuAc(on){if(!menu)return;menu.classList.toggle('on',on);mdug.setAttribute('aria-expanded',String(on));if(window.lenis)on?lenis.stop():lenis.start();(on?menu.querySelector('.mk'):mdug).focus({preventScroll:true});}
 if(menu){mdug.addEventListener('click',()=>menuAc(true));menu.querySelector('.mk').addEventListener('click',()=>menuAc(false));
  menu.addEventListener('click',e=>{if(e.target.closest('a'))menuAc(false);});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('on'))menuAc(false);});}

 const BASLIK=document.title;let simdi=null;
 function goster(ilk){
  const [ad,sek]=YOL[decodeURIComponent(location.hash.slice(1))]||YOL.ana,p=document.getElementById(ad);
  if(sek&&ad==='talep')window.dispatchEvent(new CustomEvent('talep',{detail:sek}));else if(sek)sekmeAc(p,sek,true);
  if(p!==simdi){simdi=p;paneller.forEach(x=>x.classList.toggle('on',x===p));}
  html.dataset.p=ad;
  document.querySelectorAll('nav a,.menu a').forEach(a=>{const y=YOL[(a.getAttribute('href')||'').slice(1)];if(y&&y[0]===ad)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
  document.title=p.dataset.baslik?p.dataset.baslik+' | Anıl Yalçın':BASLIK;
  if(window.lenis){lenis.resize();lenis.scrollTo(0,{immediate:true,force:true});}
  window.scrollTo({top:0,behavior:'instant'});
  if(!ilk)p.focus({preventScroll:true});
  haber(p);
 }
 if('scrollRestoration' in history)history.scrollRestoration='manual';
 // aynı panelin düğmesine yeniden basınca da en üste dönsün
 document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const h=a.getAttribute('href');e.preventDefault();if(location.hash===h||(h==='#ana'&&!location.hash))goster();else location.hash=h;});
 window.addEventListener('hashchange',()=>goster());
 paneller.forEach(p=>p.tabIndex=-1);goster(true);window.addEventListener('load',()=>window.scrollTo(0,0));
})();
