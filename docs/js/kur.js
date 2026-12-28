/* Döviz ve altın şeridi: her sayfada ekranın en altında. Kaynak her dakika yeni fiyat yayınlar; sayfa yayın anını izler ve yeni fiyatı 1-3 sn içinde gösterir (sürekli sormaz, kaynak bağlantıyı kesiyor). Sekmeye geri dönülünce hemen yenilenir. Mantıksız fiyat (dogru işlevi) gösterilmez.
   Yanıt vermezse aynı kaynağın v3 adresine, sonra ayrı sunucusundaki finance.truncgil.com'a (altın da var), o da olmazsa dolar ve euro için open.er-api.com'a bakılır; son bilinen değer ekranda kalır. Bugüne ait olmayan verinin yanında tarihi yazar. */
(function(){
 const ANA='https://finans.truncgil.com/v4/today.json',ANA3='https://finans.truncgil.com/v3/today.json',ANA4='https://finance.truncgil.com/api/today.json',V3={GRA:'gram-altin',CEYREKALTIN:'ceyrek-altin',TAMALTIN:'tam-altin'},YEDEK='https://open.er-api.com/v6/latest/USD';
 const daire=(renk,yazi,boy)=>'<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="'+renk+'"/><text x="10" y="'+(10+boy*.36)+'" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="'+boy+'" fill="#fff">'+yazi+'</text></svg>';
 const kulce='<svg class="kulce" viewBox="0 0 30 20" aria-hidden="true"><path d="M8 3h11l3 4.500H5.500z" fill="#ffe08a"/><path d="M5.500 7.500H22L25 17H2.500z" fill="#f5b92e"/><path d="M19 3l6 2.500L28.500 14 25 17l-3-9.500z" fill="#d6921a"/><path d="M8.500 10.500h10M8 13.500h11.500" stroke="#c98612" stroke-width="1.300" stroke-linecap="round"/></svg>'.replace(/(\d)\.(\d)00/g,'$1.$2');
 const para=ic=>'<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="#e3a21c"/><circle cx="10" cy="10" r="7.600" fill="#ffd566"/><text x="10" y="13.600" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="10" fill="#8a5a00">'.replace(/(\d)\.(\d)00/g,'$1.$2')+ic+'</text></svg>';
 const L=[['USD','Dolar',daire('#2f9e63','$',14),2,''],['EUR','Euro',daire('#2f74c9','€',14),2,''],['GRA','Gram altın',kulce,0,'gram'],['CEYREKALTIN','Çeyrek altın',para('¼'),0,'çeyrek'],['TAMALTIN','Tam altın',para('1'),0,'tam']];
 const k=document.createElement('div');k.className='kur';k.id='kur';k.setAttribute('role','group');k.setAttribute('aria-label','Güncel döviz ve altın fiyatları');
 k.innerHTML=L.map(([a,ad,s,,e])=>'<span hidden data-k="'+a+'" title="'+ad+'">'+s+(e?'<em>'+e+'</em>':'')+'<b>…</b></span>').join('')+'<time></time>';
 document.body.appendChild(k);
 const saat=k.querySelector('time');let son={},t=null,hata=0,bos=0;
 function yaz(){
  L.forEach(([a,ad,,h])=>{const v=son[a],s=k.querySelector('[data-k="'+a+'"]');if(!v)return;const m=Number(v).toLocaleString('tr-TR',{minimumFractionDigits:h,maximumFractionDigits:h});
   s.querySelector('b').innerHTML=m+'<i> ₺</i>';s.hidden=false;s.title=ad+': '+m+' TL';s.setAttribute('aria-label',s.title);s.setAttribute('role','img');});
  if(son.zaman){const T={timeZone:'Europe/Istanbul'},z=new Date(son.zaman),bugun=new Date().toLocaleDateString('tr-TR',T)===z.toLocaleDateString('tr-TR',T);saat.textContent=bugun?z.toLocaleTimeString('tr-TR',{...T,hour:'2-digit',minute:'2-digit',second:'2-digit'}):z.toLocaleDateString('tr-TR',{...T,day:'numeric',month:'long'});saat.title='Son güncelleme';}
 }
 try{son=JSON.parse(localStorage.getItem('kur2')||'{}')||{};yaz();}catch(e){}
 function sakla(){yaz();try{localStorage.setItem('kur2',JSON.stringify(son));}catch(e){}}
 function cek(){
  clearTimeout(t);if(document.hidden)return;
  const onceki=son.zaman;
  oku(ANA).catch(()=>oku(ANA3)).catch(()=>oku(ANA4)).then(()=>{hata=0;let ms;
   if(son.zaman!==onceki){bos=0;const y=son.zaman+62000-Date.now();ms=y>1500&&y<=62000?y:15000;}else ms=++bos<=5?2500:15000;
   t=setTimeout(cek,ms);}).catch(()=>{hata++;t=setTimeout(cek,Math.min(60000,2000*hata));if(hata===1||hata%10===0)yedek();});
 }
 // Fiyatlar birbiriyle ve son bilinen fiyatla tutarlı mı? (çeyrek ≈ 1,6 gram, tam ≈ 4 çeyrek, gram ≈ 117 dolar; bir günde büyük sıçrama kaynağın hatasıdır)
 function dogru(y){const ar=(x,a,b)=>x>=a&&x<=b;
  if(!ar(y.EUR/y.USD,.8,1.6)||!ar(y.GRA/y.USD,60,220)||!ar(y.CEYREKALTIN/y.GRA,1.45,1.95)||!ar(y.TAMALTIN/y.CEYREKALTIN,3.7,4.3))return false;
  if(son.zaman&&Date.now()-son.zaman<864e5&&son.USD&&son.GRA)return ar(y.USD/son.USD,.93,1.07)&&ar(y.GRA/son.GRA,.9,1.1);
  return true;}
 // Kaynak bazen yanıtın sonunu kesiyor (JSON bozuk geliyor); gereken fiyatlar metinden tek tek okunur, eksik olan varsa sonraki kaynağa geçilir
 function oku(url){return fetch(url+'?t='+Date.now(),{cache:'no-store'}).then(r=>r.text()).then(m=>{const y={};
  L.forEach(([a])=>{const e=m.match(new RegExp('"(?:'+a+'|'+(V3[a]||a)+')":\\{[^}]*?"Selling":(?:"([\\d.,]+)"|([\\d.]+)(?=[,}]))'));if(!e)return;const v=+(e[1]?e[1].replace(/\./g,'').replace(',','.'):e[2]);if(v>0)y[a]=v;});
  if(Object.keys(y).length<L.length||!dogru(y))throw 0;const u=m.match(/"Update_Date":"([\d-]+) ([\d:]+)"/);Object.assign(son,y);son.zaman=u&&Date.parse(u[1]+'T'+u[2]+'+03:00')||Date.now();sakla();});}
 function yedek(){fetch(YEDEK).then(r=>r.json()).then(d=>{const x=d.rates;if(!hata||!x||!x.TRY||!x.EUR)return;const z=d.time_last_update_unix*1000;if(son.zaman&&(son.zaman>z||Date.now()-son.zaman<6e5))return;son.USD=x.TRY;son.EUR=x.TRY/x.EUR;son.zaman=z;sakla();}).catch(()=>{});}
 document.addEventListener('visibilitychange',()=>{if(!document.hidden)cek();});
 cek();
})();
