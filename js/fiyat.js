/* Satış formundaki tahmini fiyat aralığı. Hesap m² hesaplayıcının modeliyle aynıdır, aynı eve aynı rakamı verir; veri data/fiyat.json (araclar/m2/sitefiyat.py, ayda iki kez yenilenir).
   Sorulmayanlar varsayılır: ara kat, kombi, site dışı, 18 yaşa kadar asansörlü.
   Mahallede yeterli ilan yoksa ya da ev 30-220 m² dışındaysa rakam gösterilmez. Durum kuralı m² hesaplayıcıyla aynı: yeni 0, bakımlı -%3, tadilat gerekli -%3 ve net m² başına 12.000 TL (en çok -%30). */
(function(){
 let D=null,is=null;const $=i=>document.getElementById(i);
 const yukle=()=>is||(is=fetch('data/fiyat.json').then(r=>{if(!r.ok)throw 0;return r.json();}).then(d=>D=d).catch(()=>{is=null;throw 0;}));
 window.addEventListener('talep-turu',()=>{if($('lf').dataset.t==='sat')yukle().catch(()=>{});});
 function yasE(y,a){const K=y.k,V=y.v;if(a>=K[K.length-1])return V[V.length-1];let i=1;while(K[i]<a)i++;return V[i-1]+(V[i]-V[i-1])*(a-K[i-1])/(K[i]-K[i-1]);}
 // ln(evin net m² fiyatı / mahalle ortalaması); sablon.html içindeki fiyatE() ile aynı
 function fiyatE(M,x,yer,tavan){let oz=yasE(M.yas,x.yas)-M.yas.ort,boy=0,t=0;
  for(const k in M.c){const e=M.c[k][0]*((x[k]||0)-M.c[k][1]);if(k==='ln_m2'||k==='oda'||k==='banyo')boy+=e;else oz+=e;}
  const n=M.g.length-3,z=M.g.map((k,i)=>i<n?x[k]||0:yer[i-n]);for(let a of M.a){while(typeof a==='object')a=z[a[0]]<=a[1]?a[2]:a[3];t+=a;}
  return boy+Math.min(tavan,Math.min(oz,Math.log(1.2))+t/1e4-M.dm*(x.ln_m2-4.5));}
 window.evFiyati=(ilce,mah,net,oda,banyo,yas,durum)=>yukle().then(()=>{const m=net>=30&&net<=220&&(D.m[ilce]||{})[mah];if(!m)return null;
  const [ort,lat,lng,tavan]=m,m2=ort*D.k*Math.exp(fiyatE(D,{net,ln_m2:Math.log(net),oda,banyo,yas,asansor:+(yas<=18)},[lat,lng,Math.log(ort)],tavan));
  const d=/^Yeni/.test(durum)?1:/^Tadilat/.test(durum)?Math.max(.7,.97-12000/m2):.97,o=m2*net*d,q=Math.exp(.6745*D.sd);return {alt:o/q,orta:o,ust:o*q,gun:D.gun};});
 const mil=n=>(n/1e6).toLocaleString('tr-TR',{maximumFractionDigits:n>=1e7?1:2});
 const yas=v=>({'6-10 yıl':8,'11-15 yıl':13,'16-20 yıl':18,'21-25 yıl':23,'26-30 yıl':28,'31 ve üzeri':28})[v]??+v;
 // sonucu yazar; forma eklenecek kısa metni döndürür
 window.fiyatGoster=async()=>{const v=i=>$(i).value;let r=null;try{r=await evFiyati(v('f-ilce'),v('f-mah'),+v('f-m2'),parseInt(v('f-oda')),parseInt(v('f-ban')),yas(v('f-yas')),v('f-dur'));}catch(e){}
  $('fy-yer').textContent=v('f-mah')+', '+v('f-ilce')+' · '+v('f-oda')+' · '+v('f-m2')+' m² net';$('fy-var').hidden=!r;$('fy-yok').hidden=!!r;if(!r)return '';
  const a=mil(r.alt)+' – '+mil(r.ust)+' milyon ₺',o=mil(r.orta)+' milyon ₺';$('fy-ar').textContent=a;$('fy-orta').textContent=o;$('fy-gun').textContent=r.gun;return a+' (orta '+o+')';};
})();
