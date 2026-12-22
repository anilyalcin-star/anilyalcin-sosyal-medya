// Emsal sayfasının hesabını gerçek evlerle sınar: her ev kendi ilanı saklanarak tahmin edilir, ilan fiyatıyla karşılaştırılır.
// Kullanım: node sina.js veri_klasoru [örnek sayısı]   → sonucu veri_klasoru/genel.json içine (test) yazar; sayfadaki metin bunu okur.
const fs=require('fs'),path=require('path'),V=process.argv[2],N=+process.argv[3]||2500;
const html=fs.readFileSync(path.join(__dirname,'sayfa.html'),'utf8'),kod=html.split('/*HESAP*/')[1].split('/*HESAP SON*/')[0];
const KX=84100,KY=111200;const F=new Function('X','Y',kod+';return{coz,emsalBul,EMSAL}')(g=>(g-29)*KX,e=>(41-e)*KY);
const G=JSON.parse(fs.readFileSync(V+'/genel.json')),D={};for(const k in G.ilce)D[k]=JSON.parse(fs.readFileSync(`${V}/${k}.json`)).map(z=>F.coz(G,z,k));
let tohum=7;const rnd=()=>(tohum=(tohum*16807)%2147483647)/2147483647,med=a=>{a=[...a].sort((x,y)=>x-y);return a[a.length>>1]};
const yaz=(ad,E)=>{const a=E.map(e=>Math.abs(e.h));console.log(`${ad.padEnd(34)} n=${String(E.length).padStart(5)} ortanca sapma %${(100*med(a)).toFixed(1)}  ±%15 içinde %${Math.round(100*a.filter(x=>x<.15).length/a.length)}  yön ${(100*med(E.map(e=>e.h))).toFixed(1)}  alt uç altında kalan %${Math.round(100*E.filter(e=>e.alt).length/E.length)}  az emsal uyarısı %${Math.round(100*E.filter(e=>e.az).length/E.length)}  en uzak emsal ${med(E.map(e=>e.uz)).toFixed(2)} km`);return Math.round(1000*med(a))/10};
const test={n:0};const t0=Date.now();
for(const tur of[0,1]){const H=Object.values(D).flat().filter(e=>e.tur===tur&&e.tapu%10!==2&&e.tapu%10!==3),S=[];for(let i=0;i<N;i++)S.push(H[Math.floor(rnd()*H.length)]);
 for(const yer of[true,false]){const E=[];for(const e of S){const ev={...e,yer,b:e.b},K=[e.ilce,...G.ilce[e.ilce].mah[e.mah][4]];const L=K.flatMap(k=>D[k]);const r=F.emsalBul(G.mod[tur?'kiralik':'satilik'],ev,L,new Set([e.id]));if(!r.c)continue;
   E.push({h:Math.exp(r.c[1]-e.lp)-1,alt:e.lp<r.c[0],az:r.K.filter(x=>x.q<12).length<5,uz:Math.max(...r.K.map(x=>x.d)),e})}
  const m=yaz((tur?'kiralık ':'satılık ')+(yer?'yeri belli':'mahalle geneli'),E);if(yer){test[tur?'k':'s']=m;test.n+=E.length;
   const A={};for(const x of E)(A[x.e.ilce]=A[x.e.ilce]||[]).push(Math.abs(x.h));if(!tur)console.log('   ilçe:',Object.entries(A).filter(z=>z[1].length>25).sort((a,b)=>med(a[1])-med(b[1])).map(([k,v])=>`${k} ${(100*med(v)).toFixed(0)}`).join(', '))}else test[tur?'km':'sm']=m}}
G.test=test;fs.writeFileSync(V+'/genel.json',JSON.stringify(G));console.log(JSON.stringify(test),(Date.now()-t0)/1000+' sn');
