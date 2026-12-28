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
2c. Gerçek ilanlar ve model (22 Aralık'ta yenilendi; ayın 5'inde de 25'inde de yapılır, ~5 dk). `pip install numpy lightgbm requests shapely`
   - Emsal sayfasından (https://claude.ai/artifact/Q3jS55bcAbjw5iLpeYy8VL) `path: "ham.json"` oku (action read), sonra
     `python3 araclar/emsal/topla.py <scratchpad>/ham.json --eski <okunan ham.json>` (arka planda; yalnız yeni ve fiyatı değişen ilanları açar). "DUR" yazarsa ya da ilan sayısı öncekinin %75'inden azsa eski model.json kalsın, bildir.
   - `python3 araclar/m2/model.py <scratchpad>/piyasa.json araclar/m2/model.json <scratchpad>/ham.json` (~30 sn). "yeni, görülmemiş evler" satırındaki ortanca hata satılıkta %14, kiralıkta %12 altında olmalı; değilse eski model.json kalsın (git checkout), bildir. Ham ilan verisi depoya konmaz.
3. `python3 araclar/m2/guncelle.py <scratchpad>/piyasa.json` → sablon.html içindeki veriyi yeniler.
   Mahalle sayısı %10'dan fazla düşerse durur; o zaman yayınlama, nedenini bildir.
3b. `git show HEAD:araclar/m2/sablon.html > <scratchpad>/onceki.html && node araclar/m2/sina.js <scratchpad>/onceki.html`
   "SONUÇ: uygun" yazmalı (sayfa model.py ile aynı hesabı yapıyor mu, büyük ev/yaşlı bina/site gibi yön kuralları tutuyor mu, fiyatlar önceki sürüme göre aşırı oynadı mı). Yazmıyorsa yayınlama, bildir.
3c. Sitedeki fiyat aralığı da aynı veriyle yenilenir: `python3 araclar/m2/sitefiyat.py` → docs/data/fiyat.json; dosyayı gh-pages köküne de kopyala (data/fiyat.json) ve ikisini de push et. Anıl'ın sitesi (#satmak) ile hesaplayıcı aynı eve aynı rakamı vermeli. sablon.html içindeki fiyatE() değişirse docs/js/fiyat.js de değişir.
4. Sayfayı aç (Playwright) ve bir örnek hesap yap (ör. Kadıköy / Bostancı, 100 m²); sonuç makul mü kontrol et.
5. Artifact'i oku (action read, url yukarıda) ve araclar/m2/sablon.html ile aynı url'ye yayınla.
6. sablon.html, model.json, sah.json değişikliklerini commit + push et (`git -c push.negotiate=true push origin main`).
7. Emsal ilanlar sayfasını da tazele: araclar/emsal/OKU.md, 3. adımdan başla (ham.json 2c'de toplandı; ortalama olarak bu güncellemenin yeni piyasa.json'unu kullan).

## Kurallar
- Aynı evin farklı emlakçılardaki ilanları tek ev sayılır (model.py). Bina yaşı etkisi yaş aralıklarına göre ölçülür ve 28 yaştan sonra sabittir (ilanlarda 26 yaş üstünde ek düşüş yok); sayfadaki yasE() bunu kullanır.
- sahibinden.com doğrudan çekilmez; yalnız BETAM raporları kullanılır.
- Endeksa mahalle ortalaması BRÜT m²'dir; model.json (özellik katsayıları + mahalle düzeltmesi, en çok ±%25) onu gerçek ilanlara göre NET m² fiyatına çevirir. model/ klasörü ve ilanlar.py eski yöntemden kaldı, kullanılmıyor.
- model.json iki parçadır: İstanbul geneli etkiler + ağaçlar (aynı özelliğin semte, büyüklüğe ve yaşa göre değişen etkisi). İki koruma vardır, kaldırma: beklenenin %60'ından ucuz ilanlar kullanılmaz (YEM; 3-7 yıllık kiraya denk geliyorlar, çoğu Beylikdüzü ve Esenyurt'ta) ve özelliklerin toplamı mahalledeki en pahalı %5 ilanın sınırını geçmez (TAVAN).
- Ankastre mutfak 22 Aralık'ta kaldırıldı, geri eklenmez. AVM de kaldırıldı, Boğaz deniz manzarasıyla birleşti. Dairenin durumu, İstanbul geneli etkilerdeki %20 üst sınır ve büyük yazılan fiyatın aralığın ORTASI olması (Anıl 22 Aralık; alt uç yazılmaz) sablon.html içindeki fiyatE(), YAPILI, TADILAT ile çalışır; güncellemede bunlara dokunma.
