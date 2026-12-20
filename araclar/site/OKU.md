# Web sitesi günlük güncelleme (Anıl 20 Aralık: "sitemde yazdığın bilgileri her zaman güncel tut")

Site: https://anilyalcin-star.github.io/anilyalcin-sosyal-medya/ (ileride anilyalcin.com).
Yayın gh-pages dalının kökünden; kaynak main dalında docs/. HER DEĞİŞİKLİĞİ İKİSİNE DE YAP.

gh-pages'i çalışmak için: `git fetch origin gh-pages && git worktree add /tmp/ghp origin/gh-pages` (ya da `git clone -b gh-pages`), değiştir, commit, `git -c push.negotiate=true push origin HEAD:gh-pages`.
Commit: user.name "Anıl Yalçın", email noreply@users.noreply.github.com.

## Her gün
1. **Günün gayrimenkul gündemi** → `data/gundem.json` (gh-pages) ve `docs/data/gundem.json` (main).
   - Alanlar: tarih (YYYY-AA-GG), tarihYazi ("21 Aralık 2026"), paragraflar (3-5 kısa paragraf, düz yazı), kaynaklar [{ad,url}].
   - Türkiye/İstanbul konut haberleri: kira artış sınırı, konut kredisi faizleri, satış istatistikleri, fiyat endeksleri, düzenlemeler.
   - Her rakam EN AZ İKİ kaynakla doğrulanır; uydurma, tahmin, garanti, yatırım tavsiyesi yok.
   - Ton olumlu ve cesaret verici (olumsuz veride fırsat tarafı), korku dili yok. Emoji/hashtag yok. Semt/ilçe sayma.
   - sahibinden.com'a doğrudan erişme.
2. **Canlı kur/altın** kendiliğinden güncelleniyor (finans.truncgil.com/v4/today.json, tarayıcıdan 5 sn'de bir). Sadece kaynağın çalıştığını kontrol et (Selling değerleri 0 değil). Bozulduysa index.html'deki RURL için yeni ücretsiz, CORS açık bir kaynak bul.

3. **Banka konut kredisi oranları** → `data/bankalar.json` (iki yerde). Kaynak: https://www.kamu1.net/kredi-faiz-oranlari/konut-kredisi tablosu (Banka, Aylık faiz) + Emlak Haber Ajansı / Emlak Manşet günlük "konut kredisi" haberi ve hesapkurdu ile çapraz kontrol. Alanlar: ad, oran (aylık %), kar (katılım bankası ise true), not (tutar/vade sınırı, ek ürün şartı). tarih ve tarihYazi güncellenir. Oran bulunamayan banka listeden çıkarılmaz, eski oranıyla kalır ve özette belirtilir.

## Değiştiyse güncelle (index.html, iki yerde)
- **Kredi hesaplayıcı notu** (`#kredi` içindeki small): güncel en düşük aylık konut kredisi faizi ve 3 milyon TL / 120 ay taksit aralığı; `k-faiz` range'in varsayılan değeri ve `k-faiz-o` yazısı en düşük orana eşit olsun.
- **Rakamlarla İstanbul** (`.mkt`): TCMB KFE İstanbul yıllık artış (her ay ~3. hafta), sahibindex İstanbul m² ortancası (BETAM, ayın ~20-23'ü), TCMB ekspertiz İstanbul m² (çeyreklik). Kaynak satırındaki dönemi de güncelle.
- **İlan** (`#portfoy`): https://www.century21.com.tr/danismanlar/anil-yalcin-4686 sayfasındaki portföyleri kontrol et. Fiyat/özellik değiştiyse güncelle; ilan kalktıysa ya da yeni ilan eklendiyse siteyi DEĞİŞTİRME, Anıl'a özetle bildir (onay gerekir).
- **Başarılar** (basarilar/index.html): yeni başarı bilgisi Anıl'dan gelmeden ekleme.

## Kontrol ve rapor
- Playwright ile sayfayı aç: hata yok, yatay taşma yok, gundem bölümü dolu, kur kartlarında sayı var.
- Yayından 1-2 dk sonra canlı adresi curl ile kontrol et (200).
- Sonunda kısa Türkçe özet: bugünün gündem başlıkları, değişen rakamlar, kontrol sonucu. Bir şey başarısızsa yayınlama, nedenini yaz.
