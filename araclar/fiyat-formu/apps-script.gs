/**
 * Anıl Yalçın · Century 21 Nokta – Fiyat çalışması bilgi formu
 * Google E-Tablo > Uzantılar > Apps Script içine yapıştırılır, "Web uygulaması" olarak dağıtılır.
 * Web formundaki her değişiklik birkaç saniye içinde "Cevaplar" sayfasına yazılır.
 * Her müşteri tek satırdır (Kayıt no ile güncellenir). Form tamamlanınca size e-posta gelir.
 */
const TABLO_ID = '134eu_oI3ig8HUbB-Ec6jUke-78vG-iSd5cqrMagWar4';   // cevapların yazılacağı Google E-Tablo'nun kimliği (adres çubuğundaki /d/ ile /edit arası)
const SAYFA = 'Cevaplar';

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

function doGet() {
  const ss = tablo();
  return cevap({ ok: true, servis: 'fiyat-formu', tablo: ss ? ss.getName() : 'yok' });
}

function cevap(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
