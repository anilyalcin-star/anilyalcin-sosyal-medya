/**
 * Anıl Yalçın · Century 21 Nokta – Fiyat çalışması bilgi formu
 * Google E-Tablo > Uzantılar > Apps Script içine yapıştırılır, "Web uygulaması" olarak dağıtılır.
 * Web formundaki her değişiklik birkaç saniye içinde "Cevaplar" sayfasına yazılır.
 * Her müşteri tek satırdır (Kayıt no ile güncellenir). Form tamamlanınca size e-posta gelir.
 */
const TABLO_ID = '';   // cevapların yazılacağı Google E-Tablo'nun kimliği (adres çubuğundaki /d/ ile /edit arası)
const SAYFA = 'Cevaplar';
const PANEL_ANAHTAR = 'BURAYA_GIZLI_ANAHTAR';   // panel linkindeki gizli anahtar (depoya gerçek değer yazılmaz)

function tablo() {
  return TABLO_ID ? SpreadsheetApp.openById(TABLO_ID) : SpreadsheetApp.getActiveSpreadsheet();
}
const SABIT = ['Kayıt no', 'İlk kayıt', 'Son güncelleme', 'Durum'];

function doPost(e) {
  const kilit = LockService.getScriptLock();
  kilit.waitLock(15000);
  try {
    const veri = JSON.parse(e.postData.contents);
    const id = String(veri.id || '').replace(/[^a-zA-Z0-9-]/g, '').slice(0, 40);
    if (!id) return cevap({ ok: false, hata: 'kayıt no yok' });
    const alanlar = veri.alanlar || {};
    const durum = veri.durum === 'Tamamlandı' ? 'Tamamlandı' : 'Dolduruluyor';

    const ss = tablo();
    const sh = ss.getSheetByName(SAYFA) || ss.insertSheet(SAYFA);
    if (sh.getLastRow() === 0) {
      sh.appendRow(SABIT);
      sh.setFrozenRows(1);
      sh.getRange(1, 1, 1, SABIT.length).setFontWeight('bold');
    }
    let baslik = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(String);
    const yeni = Object.keys(alanlar).filter(k => baslik.indexOf(k) < 0);
    if (yeni.length) {
      sh.getRange(1, baslik.length + 1, 1, yeni.length).setValues([yeni]).setFontWeight('bold');
      baslik = baslik.concat(yeni);
    }

    const son = sh.getLastRow();
    const idler = son > 1 ? sh.getRange(2, 1, son - 1, 1).getValues().map(r => String(r[0])) : [];
    let satir = idler.indexOf(id);
    const simdi = new Date();
    let deger, oncekiDurum = '';
    if (satir < 0) {
      satir = son + 1;
      deger = new Array(baslik.length).fill('');
      deger[0] = id; deger[1] = simdi;
    } else {
      satir += 2;
      deger = sh.getRange(satir, 1, 1, baslik.length).getValues()[0];
      oncekiDurum = String(deger[3]);
    }
    deger[2] = simdi;
    deger[3] = (oncekiDurum === 'Tamamlandı') ? 'Tamamlandı' : durum;
    Object.keys(alanlar).forEach(k => {
      let v = alanlar[k];
      if (Array.isArray(v)) v = v.join(', ');
      v = String(v == null ? '' : v).slice(0, 1000);
      if (/^[=+\-@]/.test(v)) v = "'" + v;   // formül enjeksiyonuna karşı
      deger[baslik.indexOf(k)] = v;
    });
    sh.getRange(satir, 1, 1, baslik.length).setValues([deger]);

    if (durum === 'Tamamlandı' && oncekiDurum !== 'Tamamlandı') {
      const ad = alanlar['Ad soyad'] || 'Bir müşteri';
      const tel = alanlar['Telefon'] || '';
      MailApp.sendEmail(Session.getEffectiveUser().getEmail(),
        'Fiyat formu tamamlandı: ' + ad,
        ad + ' (' + tel + ') fiyat çalışması bilgi formunu tamamladı.\n\nTablo: ' + ss.getUrl());
    }
    return cevap({ ok: true });
  } finally {
    kilit.releaseLock();
  }
}

function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.panel && p.panel === PANEL_ANAHTAR) {
    return HtmlService.createHtmlOutput(PANEL_HTML.replace('__ANAHTAR__', PANEL_ANAHTAR))
      .setTitle('Fiyat formu cevapları · Anıl Yalçın')
      .addMetaTag('viewport', 'width=device-width, initial-scale=1');
  }
  const ss = tablo();
  return cevap({ ok: true, servis: 'fiyat-formu', tablo: ss ? ss.getName() : 'yok' });
}

// Panel sayfası bu fonksiyonla verileri çeker (anahtar kontrolü yapılır)
function panelVerileri(anahtar) {
  if (anahtar !== PANEL_ANAHTAR) throw new Error('yetkisiz');
  const sh = tablo().getSheetByName(SAYFA);
  if (!sh || sh.getLastRow() < 2) return [];
  const v = sh.getRange(1, 1, sh.getLastRow(), sh.getLastColumn()).getValues();
  const bas = v[0].map(String);
  const tz = 'Europe/Istanbul';
  return v.slice(1).map(r => {
    const o = {};
    bas.forEach((b, i) => {
      let x = r[i];
      if (x instanceof Date) x = Utilities.formatDate(x, tz, 'dd.MM.yyyy HH:mm');
      x = String(x == null ? '' : x).replace(/^'/, '');
      if (x !== '') o[b] = x;
    });
    o._t = r[2] instanceof Date ? r[2].getTime() : 0;
    return o;
  }).filter(o => o['Kayıt no']).sort((a, b) => b._t - a._t);
}

// Panelden tek kayıt silme (anahtar kontrolü yapılır)
function panelSil(anahtar, kayitNo) {
  if (anahtar !== PANEL_ANAHTAR) throw new Error('yetkisiz');
  const kilit = LockService.getScriptLock();
  kilit.waitLock(15000);
  try {
    const sh = tablo().getSheetByName(SAYFA);
    if (!sh || sh.getLastRow() < 2) return false;
    const idler = sh.getRange(2, 1, sh.getLastRow() - 1, 1).getValues().map(r => String(r[0]));
    const i = idler.indexOf(String(kayitNo));
    if (i < 0) return false;
    sh.deleteRow(i + 2);
    return true;
  } finally {
    kilit.releaseLock();
  }
}

const PANEL_HTML = `<!doctype html><html lang="tr"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,sans-serif;background:#efe9dc;color:#252526}
.w{max-width:720px;margin:0 auto;padding:16px 16px 60px}
.bas{background:#252526;color:#fff;border-radius:20px;padding:18px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.bas b{font-size:19px}.bas span{color:#d9d2c0;font-size:13px}
.filtre{display:flex;gap:8px;margin:14px 0}
.filtre button{border:0;border-radius:999px;padding:10px 16px;font:700 14px Manrope,sans-serif;background:#fff;color:#252526;cursor:pointer}
.filtre button.on{background:#beaf87}
.kart{background:#fff;border-radius:18px;padding:16px 18px;margin-bottom:12px}
.ust{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
.ad{font-size:19px;font-weight:800}
.zaman{font-size:12.5px;color:#777;margin-top:2px}
.rozet{font-size:12.5px;font-weight:800;padding:5px 10px;border-radius:999px;white-space:nowrap}
.tamam{background:#d8f0dd;color:#1d6b33}.yaziyor{background:#fbecc8;color:#7a5a00}
.dug{display:flex;gap:8px;margin:12px 0 6px;flex-wrap:wrap}
.dug a{text-decoration:none;font:800 14px Manrope,sans-serif;padding:10px 14px;border-radius:12px;color:#252526;background:#beaf87}
.dug a.wa{background:#1fa855;color:#fff}
.fiyat{background:#f6f2e8;border-radius:12px;padding:10px 12px;margin-top:8px;font-weight:800;font-size:16px}
.alan{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 14px;margin-top:10px}
.alan div{font-size:14px;line-height:1.35}.alan small{display:block;color:#8a7a4f;font-weight:700;font-size:12px}
.bos{text-align:center;color:#777;padding:40px 10px}
.durum{font-size:12.5px;color:#777;text-align:right}
.sil{display:block;width:100%;margin-top:14px;border:1.5px solid #e3d9c6;background:#fff;color:#a33;font:700 14px Manrope,sans-serif;padding:10px;border-radius:12px;cursor:pointer}
.sil.onay{background:#a33;color:#fff;border-color:#a33}
</style></head><body><div class="w">
<div class="bas"><div><b>Fiyat formu cevapları</b><br><span>Century 21 Nokta · Anıl Yalçın</span></div><div class="durum" id="d">Yükleniyor…</div></div>
<div class="filtre"><button id="fT" class="on">Tamamlananlar</button><button id="fH">Tümü</button></div>
<div id="liste"></div></div>
<script>
const ANAHTAR='__ANAHTAR__';let veri=[],sadeceTamam=true;
const GIZLE=['Kayıt no','İlk kayıt','Son güncelleme','Durum','Ad soyad','Telefon','Beklenen fiyat','_t'];
function e(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function para(x){const d=String(x||'').replace(/\\D/g,'');return d?d.replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.')+'₺':String(x)}
const PARA=k=>/fiyat|aidat|kira/i.test(k)&&!/biti/i.test(k);
function tel(t){let d=String(t||'').replace(/\\D/g,'');if(d.startsWith('0'))d='9'+d;else if(d.length===10)d='90'+d;return d}
function ciz(){const L=document.getElementById('liste');const g=veri.filter(o=>!sadeceTamam||o['Durum']==='Tamamlandı');
 if(!g.length){L.innerHTML='<div class="bos">'+(sadeceTamam?'Henüz tamamlanan form yok.':'Henüz cevap yok.')+'</div>';return}
 L.innerHTML=g.map(o=>{const t=o['Durum']==='Tamamlandı';const tl=tel(o['Telefon']);
  const al=Object.keys(o).filter(k=>!GIZLE.includes(k)).map(k=>'<div><small>'+e(k)+'</small>'+e(PARA(k)?para(o[k]):o[k])+'</div>').join('');
  return '<div class="kart"><div class="ust"><div><div class="ad">'+e(o['Ad soyad']||'İsimsiz')+'</div><div class="zaman">'+e(o['Son güncelleme']||'')+'</div></div><span class="rozet '+(t?'tamam':'yaziyor')+'">'+(t?'Tamamlandı':'Dolduruluyor')+'</span></div>'
  +(o['Telefon']?'<div class="dug"><a href="tel:+'+tl+'" target="_top">Ara · '+e(o['Telefon'])+'</a><a class="wa" href="https://wa.me/'+tl+'" target="_blank" rel="noopener">WhatsApp</a></div>':'')
  +(o['Beklenen fiyat']?'<div class="fiyat">Beklenen fiyat: '+e(para(o['Beklenen fiyat']))+'</div>':'')
  +'<div class="alan">'+al+'</div><button class="sil" data-id="'+e(o['Kayıt no'])+'">Sil</button></div>'}).join('')}
function yukle(){google.script.run.withSuccessHandler(v=>{veri=v;ciz();document.getElementById('d').textContent='Güncellendi '+new Date().toLocaleTimeString('tr-TR',{hour:'2-digit',minute:'2-digit'})}).withFailureHandler(()=>{document.getElementById('d').textContent='Bağlantı hatası'}).panelVerileri(ANAHTAR)}
document.getElementById('fT').onclick=()=>{sadeceTamam=true;fT.classList.add('on');fH.classList.remove('on');ciz()};
document.getElementById('fH').onclick=()=>{sadeceTamam=false;fH.classList.add('on');fT.classList.remove('on');ciz()};
document.getElementById('liste').addEventListener('click',ev=>{const b=ev.target.closest('.sil');if(!b)return;
 if(!b.classList.contains('onay')){b.classList.add('onay');b.textContent='Emin misiniz? Silmek için tekrar dokunun';setTimeout(()=>{if(b.isConnected){b.classList.remove('onay');b.textContent='Sil'}},5000);return}
 b.disabled=true;b.textContent='Siliniyor…';google.script.run.withSuccessHandler(()=>{veri=veri.filter(o=>o['Kayıt no']!==b.dataset.id);ciz()}).withFailureHandler(()=>{b.disabled=false;b.textContent='Silinemedi, tekrar deneyin'}).panelSil(ANAHTAR,b.dataset.id)});
yukle();setInterval(yukle,20000);
</script></body></html>`;

function cevap(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
