/* Ziyaretçi ölçümü (Microsoft Clarity). KOD boşken hiçbir şey çalışmaz ve ekranda hiçbir şey görünmez; Anıl hesabını açınca proje kodu yazılır.
   KVKK Çerez Rehberi ve Kurul kararlarına göre açık rıza gerekir: ziyaretçi "Kabul ediyorum" demeden Clarity hiç yüklenmez, seçim #cerez adresinden değiştirilir. Formlar kayda girmez. */
(function(){
 const KOD='';if(!KOD)return;
 const oku=()=>{try{return localStorage.getItem('olcum');}catch(e){return null;}},yaz=v=>{try{localStorage.setItem('olcum',v);}catch(e){}};
 function basla(){document.querySelectorAll('form,#fy').forEach(x=>x.dataset.clarityMask='True');
  window.clarity=window.clarity||function(){(clarity.q=clarity.q||[]).push(arguments);};clarity('consentv2',{ad_Storage:'denied',analytics_Storage:'granted'});
  const s=document.createElement('script');s.async=true;s.src='https://www.clarity.ms/tag/'+KOD;document.head.append(s);}
 function sor(){if(document.querySelector('.olc'))return;const k=document.createElement('div');k.className='olc';k.setAttribute('role','dialog');k.setAttribute('aria-label','Çerez tercihi');
  k.innerHTML='<p>Sitemi geliştirmek için hangi sayfalara bakıldığını Microsoft Clarity çerezleriyle ölçmek istiyorum. Formlara yazdıklarınız kaydedilmez.</p><div><button type="button" class="btn b-out">İstemiyorum</button><button type="button" class="btn b-out">Kabul ediyorum</button></div>';
  const [h,e]=k.querySelectorAll('button');h.onclick=()=>{const v=oku()==='evet';yaz('hayir');k.remove();if(v)location.replace(location.pathname);};e.onclick=()=>{const v=oku()==='evet';yaz('evet');k.remove();if(!v)basla();};document.body.append(k);}
 const o=oku();if(o==='evet')basla();else if(o!=='hayir')sor();
 addEventListener('hashchange',()=>{if(location.hash==='#cerez')sor();});if(location.hash==='#cerez')sor();
})();
