// Yayından önce sablon.html'in hesabını sınar: node sina.js [önceki sablon.html]
// 1) sayfanın sonucu model.py ile aynı mı  2) mantık kuralları her mahallede tutuyor mu  3) verilirse önceki sürüme göre fiyatlar ne kadar oynadı
const fs=require('fs'),path=require('path'),oku=f=>{const h=fs.readFileSync(f,'utf8');if(!h.includes('/*HESAP*/'))return null;return{D:JSON.parse(h.split('\nconst D=')[1].split(';\n')[0]),F:new Function(h.split('/*HESAP*/')[1].split('/*HESAP SON*/')[0]+';return fiyatE')()}};
const S=oku(path.join(__dirname,'sablon.html')),J=JSON.parse(fs.readFileSync(path.join(__dirname,'model.json'))),AD=JSON.parse(fs.readFileSync(path.join(__dirname,'ilce.json'))),TUR=['satilik','kiralik'];let hata=0;
const med=a=>[...a].sort((x,y)=>x-y)[a.length>>1],ev=x=>({...x,ln_m2:Math.log(x.net)});
const fiyat=(P,r,t,x)=>P.F(P.D.mod[TUR[t]],ev(x),[r[8],r[9],Math.log(r[1+t])],r[10+t]);
// 1
const fark=J.sinama.map(([t,il,ad,x,v])=>{const r=S.D.m[AD[il.slice(9)]||il].find(z=>z[0]===ad);return Math.abs(fiyat(S,r,t,x)+Math.log(r[1+t])-v)});
console.log(`1) model.py ile fark: ortanca %${(100*med(fark)).toFixed(2)}, en çok %${(100*Math.max(...fark)).toFixed(2)} (${fark.length} deneme)`);if(med(fark)>.003||fark.filter(f=>f>.03).length>3){hata++;console.log('   HATA: sayfa ile model farklı')}
// 2
let tohum=11;const rnd=n=>Math.floor((tohum=(tohum*16807)%2147483647)/2147483647*n),L=Object.values(S.D.m).flat(),boz={};let n=0;
const rast=()=>{const k=rnd(6),i=rnd(6),net=40+rnd(160);return{net,oda:Math.max(1,Math.min(5,Math.round(net/35)-1+rnd(2))),banyo:1+rnd(3),k_zemin:+(k===1),k_giris:+(k===2),k_ust:+(k===3),site:rnd(2),asansor:rnd(2),i_merkezi:+(i===1),i_yerden:+(i===2),i_soba:+(i===3),havuz:rnd(2),deniz:rnd(2),rayli:rnd(2),e5:rnd(2),esyali:rnd(2),yas:rnd(35)}};
const kural=(ad,x,y,yon,t,r,ek=0)=>{n++;const d=(fiyat(S,r,t,y)-fiyat(S,r,t,x)+ek)*yon;if(d<-1e-9){(boz[ad]=boz[ad]||[]).push(d)}};
for(const r of L)for(const t of[0,1]){if(!r[1+t])continue;for(let i=0;i<4;i++){const x=rast(),g=x.net+1+rnd(40);kural('büyüyünce toplam fiyat düşüyor',x,{...x,net:g},1,t,r,Math.log(g/x.net));kural('yaşlanınca fiyat artıyor',x,{...x,yas:x.yas+1+rnd(12)},-1,t,r);
 for(const k of['oda','banyo'])kural(k+' artınca fiyat düşüyor',x,{...x,[k]:x[k]+1},1,t,r);for(const k of['site','asansor','havuz','deniz','rayli',...(t?['esyali']:[])])kural(k+' eklenince fiyat düşüyor',{...x,[k]:0},{...x,[k]:1},1,t,r);kural('E-5 eklenince fiyat artıyor',{...x,e5:0},{...x,e5:1},-1,t,r);
 const k0={...x,k_zemin:0,k_giris:0,k_ust:0},i0={...x,i_merkezi:0,i_yerden:0,i_soba:0};for(const k of['k_zemin','k_giris'])kural(k+' fiyatı artırıyor',k0,{...k0,[k]:1},-1,t,r);kural('soba fiyatı artırıyor',i0,{...i0,i_soba:1},-1,t,r);for(const k of['i_merkezi','i_yerden'])kural(k+' fiyatı düşürüyor',i0,{...i0,[k]:1},1,t,r)}}
console.log(`2) mantık kuralları: ${n.toLocaleString('tr-TR')} deneme,`,Object.keys(boz).length?'':'hepsi tuttu');for(const k in boz){hata++;console.log(`   HATA: ${k}: ${boz[k].length} kez, en çok %${(-100*Math.min(...boz[k])).toFixed(1)}`)}
// 3
const O=process.argv[2]&&oku(process.argv[2]);if(O)for(const t of[0,1]){const c=[];for(const k in S.D.m)for(const r of S.D.m[k]){const o=(O.D.m[k]||[]).find(z=>z[0]===r[0]);if(!r[1+t]||!o||!o[1+t])continue;const x=rast();c.push(fiyat(S,r,t,x)+Math.log(r[1+t])-.6745*S.D.mod[TUR[t]].sd-fiyat(O,o,t,x)-Math.log(o[1+t])+.6745*O.D.mod[TUR[t]].sd)}
 const b=c.filter(d=>Math.abs(d)>.2).length;console.log(`3) önceki sürüme göre ${t?'kiralık':'satılık'}: ortanca %${(100*(Math.exp(med(c))-1)).toFixed(1)}, %20'den çok oynayan %${(100*b/c.length).toFixed(0)}`);if(Math.abs(med(c))>.08||b/c.length>.15){hata++;console.log('   HATA: fiyatlar beklenenden çok oynadı')}}
console.log(hata?`SONUÇ: ${hata} sorun var, yayınlama`:'SONUÇ: uygun');process.exit(hata?1:0);
