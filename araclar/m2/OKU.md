# İstanbul m² hesaplayıcı – güncelleme

Sayfa: https://claude.ai/artifact/XHRpCkZBMTVRJTn1zRNbZG (sabitlenmiş; link değişmez)

## Adımlar
1. Mahalle ortalamaları (Endeksa, emlakjet emlak-piyasasi sayfaları, ~15 dk):
   `python3 araclar/m2/piyasa.py <scratchpad>/piyasa.json`
2. sahibinden (BETAM sahibindex) değerleri: en son raporu bul
   `curl -s "https://betam.bahcesehir.edu.tr/wp-json/wp/v2/media?search=Konut-Piyasasi&per_page=4&orderby=date"`
   Satılık ve Kiralık .docx raporlarından İstanbul m² ortancalarını oku (rapor adındaki ay = yayın ayı; veri bir önceki aya aittir, ör. "Kasım-2026" raporu = Ekim 2026 verisi).
   Yeni rapor varsa `sah.json`'u güncelle: s (satılık TL/m²), k (kiralık TL/m²), donem (verinin ayı),
   eS/eK = aynı dönemde Endeksa İstanbul ortalaması (piyasa.json içindeki "istanbul" değeri, ya da emlakjet İstanbul sayfasındaki o aya ait değer).
   Rapor değişmediyse sah.json'a dokunma.
2b. TCMB banka ekspertiz birim fiyatı (çeyreklik, İstanbul): `node araclar/m2/tcmb_tablo.js Njk3OWZjOTJjYmJhMzQwMGNjZmMzNGRh TP_BIRIMFIYAT_IST` (satış TL/m²) ve `node araclar/m2/tcmb_tablo.js Njk5NDEzNTFjNjAxMWY0MDU2MDdmZjJm TP_BK_ISTANBUL` (kira TL/m²). İlk satır en yeni çeyrek; yeniyse sah.json içindeki tcmb {s,k,donem} alanını güncelle (sayfada karşılaştırma olarak gösterilir). Hostlar: evds3.tcmb.gov.tr, www.tcmb.gov.tr.
2c. Gerçek ilan örneklemi ve model (22 Aralık'ta eklendi; ayın 25'indeki güncellemede yapılır, ayın 5'inde atlanabilir):
   `python3 araclar/m2/ilanlar.py <scratchpad>/ilan.json /yok.json <scratchpad>/piyasa.json` (emlakjet, ~10.000 ilan, ~10-20 dk, arka planda çalıştır; Kadıköy, Maltepe ve Ataşehir'de her mahallenin bütün ilanları alınır)
   `python3 araclar/m2/model.py <scratchpad>/piyasa.json araclar/m2/model.json <scratchpad>/ilan.json`
   Çıktıda "düzeltmeli" medyan hata "düzeltmesiz"den küçük ve satışta %16, kirada %13 altında olmalı; değilse eski model.json kalsın (git checkout), bildir. Ham ilan verisi depoya konmaz.
3. `python3 araclar/m2/guncelle.py <scratchpad>/piyasa.json` → sablon.html içindeki veriyi yeniler.
   Mahalle sayısı %10'dan fazla düşerse durur; o zaman yayınlama, nedenini bildir.
4. Sayfayı aç (Playwright) ve bir örnek hesap yap (ör. Kadıköy / Bostancı, 100 m²); sonuç makul mü kontrol et.
5. Artifact'i oku (action read, url yukarıda) ve araclar/m2/sablon.html ile aynı url'ye yayınla.
6. sablon.html, sah.json değişikliklerini commit + push et (`git -c push.negotiate=true push origin main`).
7. Emsal ilanlar sayfasını da tazele: araclar/emsal/OKU.md (3. adımda bu güncellemenin yeni piyasa.json'unu kullan).

## Kurallar
- Aynı evin farklı emlakçılardaki ilanları tek ev sayılır (model.py). Bina yaşı etkisi yaş aralıklarına göre ölçülür ve 28 yaştan sonra sabittir (ilanlarda 26 yaş üstünde ek düşüş yok); sayfadaki yasE() bunu kullanır.
- sahibinden.com doğrudan çekilmez; yalnız BETAM raporları kullanılır.
- Endeksa mahalle ortalaması BRÜT m²'dir; model.json (özellik katsayıları + mahalle düzeltmesi, en çok ±%25) onu gerçek ilanlara göre NET m² fiyatına çevirir. model/ klasöründeki eski betikler kullanılmıyor.
- Ankastre mutfak 22 Aralık'ta kaldırıldı, geri eklenmez. AVM de kaldırıldı, Boğaz deniz manzarasıyla birleşti. Dairenin durumu, büyüklük dışı özelliklerde %20 üst sınır ve alt uç fiyatlama sablon.html içindeki UST, YAPILI, TADILAT sabitleriyle çalışır; güncellemede bunlara dokunma.
