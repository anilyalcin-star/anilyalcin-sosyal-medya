/* Döviz ve altın şeridi: her sayfada ekranın en altında. Kaynak dakikada bir yenilenir, sayfa 15 sn'de bir bakar; sekmeye geri dönülünce hemen yenilenir.
   Kaynak yanıt vermezse son bilinen değer kalır, dolar ve euro yedek kaynaktan alınır. Bugüne ait olmayan verinin yanında tarihi yazar. */
(function(){
 const ANA='https://finans.truncgil.com/v4/today.json',YEDEK='https://open.er-api.com/v6/latest/USD';
 const daire=(renk,yazi,boy)=>'<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="'+renk+'"/><text x="10" y="'+(10+boy*.36)+'" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="'+boy+'" fill="#fff">'+yazi+'</text></svg>';
 const kulce='<svg class="kulce" viewBox="0 0 30 20" aria-hidden="true"><path d="M8 3h11l3 4.500H5.500z" fill="#ffe08a"/><path d="M5.500 7.500H22L25 17H2.500z" fill="#f5b92e"/><path d="M19 3l6 2.500L28.500 14 25 17l-3-9.500z" fill="#d6921a"/><path d="M8.500 10.500h10M8 13.500h11.500" stroke="#c98612" stroke-width="1.300" stroke-linecap="round"/></svg>'.replace(/(\d)\.(\d)00/g,'$1.$2');
 const para=ic=>'<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#e3a21c"/><circle cx="10" cy="10" r="7.600" fill="#ffd566"/><text x="10" y="13.600" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#8a5a00">'.replace(/(\d)\.(\d)00/g,'$1.$2')+ic+'</text></svg>';
 const L=[['USD','Dolar',daire('#2f9e63','$',14),2,''],['EUR','Euro',daire('#2f74c9','€',14),2,''],['GRA','Gram altın',kulce,0,'gram'],['CEYREKALTIN','Çeyrek altın',para('¼'),0,'çeyrek'],['TAMALTIN','Tam altın',para('1'),0,'tam']];
 const k=document.createElement('div');k.className='kur';k.id='kur';k.setAttribute('role','group');k.setAttribute('aria-label','Güncel döviz ve altın fiyatları');
 k.innerHTML=L.map(([a,ad,s,,e])=>'<span hidden data-k="'+a+'" title="'+ad+'">'+s+(e?'<em>'+e+'</em>':'')+'<b>…</b></span>').join('')+'<time></time>';
 document.body.appendChild(k);
 const saat=k.querySelector('time');let son={},t=null,hata=0;
 function yaz(){
  L.forEach(([a,ad,,h])=>{const v=son[a],s=k.querySelector('[data-k="'+a+'"]');if(!v)return;const m=Number(v).toLocaleString('tr-TR',{minimumFractionDigits:h,maximumFractionDigits:h});
   s.querySelector('b').innerHTML=m+'<i> ₺</i>';s.hidden=false;s.title=ad+': '+m+' TL';s.setAttribute('aria-label',s.title);s.setAttribute('role','img');});
  if(son.zaman){const T={timeZone:'Europe/Istanbul'},z=new Date(son.zaman),bugun=new Date().toLocaleDateString('tr-TR',T)===z.toLocaleDateString('tr-TR',T);saat.textContent=bugun?z.toLocaleTimeString('tr-TR',{...T,hour:'2-digit',minute:'2-digit'}):z.toLocaleDateString('tr-TR',{...T,day:'numeric',month:'long'});saat.title='Son güncelleme';}
 }
 try{son=JSON.parse(localStorage.getItem('kur2')||'{}')||{};yaz();}catch(e){}
 function sakla(){yaz();try{localStorage.setItem('kur2',JSON.stringify(son));}catch(e){}}
 function cek(){
  clearTimeout(t);if(document.hidden)return;
  fetch(ANA+'?t='+Date.now(),{cache:'no-store'}).then(r=>r.json()).then(d=>{
   let n=0;L.forEach(([a])=>{const v=d[a]&&+d[a].Selling;if(v>0){son[a]=v;n++;}});if(!n)throw 0;
   const z=Date.parse(String(d.Update_Date||'').replace(' ','T')+'+03:00');son.zaman=z||Date.now();hata=0;sakla();t=setTimeout(cek,15000);
  }).catch(()=>{hata++;t=setTimeout(cek,Math.min(60000,2000*hata));if(hata===3)yedek();});
 }
 function yedek(){fetch(YEDEK).then(r=>r.json()).then(d=>{const x=d.rates;if(!hata||!x||!x.TRY||!x.EUR)return;const z=d.time_last_update_unix*1000;if(son.zaman&&son.zaman>z)return;son.USD=x.TRY;son.EUR=x.TRY/x.EUR;son.zaman=z;sakla();}).catch(()=>{});}
 document.addEventListener('visibilitychange',()=>{if(!document.hidden)cek();});
 cek();
})();
