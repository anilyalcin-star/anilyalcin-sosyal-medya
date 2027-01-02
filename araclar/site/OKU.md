# Web sitesi günlük güncelleme (Anıl 20 Aralık: "sitemde yazdığın bilgileri her zaman güncel tut")

Site: https://www.anilyalcin.com (gh-pages kökündeki CNAME dosyasını SİLME).
GÖRÜNÜM (24 Aralık'ta baştan yenilendi; Anıl: "iç bayan bir site değil, insanların içini açacak, huzurla gezinmelerini sağlayacak renkler", "daha minimalize, daha canlı"): açık mavi zemin, deniz mavisi, güneş sarısı (css/site.css başındaki değişkenler), yazı tipi Plus Jakarta Sans, ana sayfada havadan İstanbul (img/fon/istanbul.webp; telefonda istanbul-dik.webp) ve durmadan dalgalanan bayrak (img/bayrak.webp, bayrak-k.webp; .bayrak kuralı css/kur.css, üretim kodu araclar/site/bayrak/), diğer bölümlerde İstanbul fotoğrafları (img/fon/, Pexels 18761761, 28601284, 39599986, 37962695). Siyah ve altın tonlu zemin YOK; Century 21 logosu durur (img/nokta-koyu.svg).
- Soldaki şerit (.yan) HER ZAMAN AÇIKTIR; telefonda simge + kısa ad olarak yine solda durur. "Menü" kelimesi ve açılır menü KULLANILMAZ.
- Döviz ve altın şeridi (js/kur.js, css/kur.css) HER SAYFADA ekranın en altında SABİT durur: küçük, simgeli ($, €, külçe, çeyrek, tam). Üste taşınmaz. Yeni sayfa eklenirse bu iki dosya da eklenir; altta sabit duran öğeler --kur kadar yukarıda olmalı.
- Anıl'ın fotoğrafı büyük durur: ana sayfa ve Hakkımda img/anil-buyuk.webp, diğer başlıklarda img/anil-kucuk.webp.
- Yazılar kısa: başlık + tek kısa cümle. Yeni metin eklerken bu ölçüyü koru.
Düzen (Anıl 22 Aralık: "aşağıya doğru çok fazla kaymasın, panel olarak kısa alanlara böl"): ana sayfa PANELLİDİR, aynı anda tek panel görünür. Paneller `<section class="panel" id="...">`: ana, talep (al formu tek adım, 4 soru; sat formu: ev bilgileri, tahmini fiyat (js/fiyat.js + data/fiyat.json), iletişim; kira formu 2 adım; al formunun üstünde Satılık/Kiralık seçimi (#talep data-tur s/k; .sk-s ve .sk-k buna göre görünür); zorunlu alanlar data-zor="Ad" (data-hep: satış ve kira formunda, data-sat: satış formunda da zorunlu); ilçe/mahalle listesi js/yer.js (al: çoklu ilçe + Tümü, sat/kira: tek seçim; mahalle adı değişirse V nesnesi güncellenir)), portfoy, kredi, gundem, hakkimda, yonlendir, sss, iletisim. Panel içi sekmeler `.sek` + `.sp[data-s]`. Kod: js/panel.js, css/site.css (eski css/panel.css kaldırıldı); her panelin üstünde fotoğraflı .bant başlığı var. Yeni içerik eklerken alt alta uzun bölüm AÇMA; ilgili panelin sekmesine koy. Ölçü: bir panel bilgisayarda en çok ~1,5, telefonda ~2 ekran boyu. js/css değişirse iki sayfadaki `?v=` sürümünü değiştir.
Adresler: #satmak #almak #kiraya #ilanlarim #ilan-haberi #kredi #gundem #rakamlar #hakkimda #hikayem #sozler #yonlendir #sss #iletisim #ofis (eski #talep, #portfoy da çalışır).
Telefona yükleme (PWA) 26 Aralık'ta kaldırıldı (Anıl istedi), geri eklenmez. sw.js yalnız eski telefonlarda kalan çalışanı ve önbelleği temizler; silinmez.
Yazı dili (Anıl 22 Aralık: "sürekli tekrar kelimelerden kaçın, bütün site için… daha dostane cümleler kur… devrik cümlelerden kaçın"): aynı panelde aynı kelimeyi (ev, fiyat, ücretsiz, istiyorum, hizmet bedeli) üst üste kullanma, bir bilgiyi iki yerde aynı sözlerle verme, yüklemi sonda düz cümle kur, sıcak konuş ("Evinizin değerini öğrenin" gibi; "Eviniz ne kadar eder?" yazılmaz). Gündem paragrafları da bu kurala uyar.
Yayın gh-pages dalının kökünden; kaynak main dalında docs/. HER DEĞİŞİKLİĞİ İKİSİNE DE YAP.

gh-pages'i çalışmak için: `git fetch origin gh-pages && git worktree add /tmp/ghp origin/gh-pages` (ya da `git clone -b gh-pages`), değiştir, commit, `git -c push.negotiate=true push origin HEAD:gh-pages`.
Commit: user.name "Anıl Yalçın", email noreply@users.noreply.github.com.

## Saatlik kontrol (Anıl 21 Aralık: "her saat sitedeki bilgileri Türkiye gündemiyle karşılaştır, doğru bilgileri saatte bir güncelle")
"Anıl Yalçın Ofisi – Web sitesi saatlik kontrol" görevi her saat çalışır. Yalnızca DEĞİŞEN ve DOĞRULANMIŞ bilgiyi günceller; değişiklik yoksa hiçbir şey commit etme.
- Sitedeki her rakamı kontrol et: gündem paragrafları (data/gundem.json), banka oranları (data/bankalar.json), kredi notu, Rakamlarla İstanbul, SSS'deki tapu harcı / hizmet bedeli / kira artış bilgileri, ilan bilgileri.
- Son birkaç saatin Türkiye gayrimenkul gündemine bak (TÜİK, TCMB, BDDK, Resmî Gazete, Çevre Şehircilik Bakanlığı, tapu, kredi, kira düzenlemeleri, büyük emlak haber siteleri). Önemli yeni gelişme varsa ve en az iki kaynakla doğrulanıyorsa gundem.json'a ekle ya da eski paragrafı güncelle (en fazla 5 paragraf; en yeni ve en önemli olanlar kalsın; tarih/tarihYazi bugünün tarihi).
- Sitedeki bir bilgi artık yanlışsa (yeni veri çıkmış, oran değişmiş, düzenleme değişmiş) düzelt.
- Gece saatlerinde (00:00-06:59) yeni haber az olur; yalnızca kontrol et, gerek yoksa değiştirme.
- Sonunda tek satır özet: "değişiklik yok" ya da neyin neden değiştiği.

## Her gün
1. **Günün gayrimenkul gündemi** → `data/gundem.json` (gh-pages) ve `docs/data/gundem.json` (main).
   - Alanlar: tarih (YYYY-AA-GG), tarihYazi ("21 Aralık 2026"), paragraflar (3-5 madde; sayfa her maddenin İLK CÜMLESİNİ başlık yapar, kalanı dokununca açılır: ilk cümle tek başına anlaşılır ve en çok 60-70 harf, ardından 1-2 kısa cümle), kaynaklar [{ad,url}].
   - Türkiye/İstanbul konut haberleri: kira artış sınırı, konut kredisi faizleri, satış istatistikleri, fiyat endeksleri, düzenlemeler.
   - Her rakam EN AZ İKİ kaynakla doğrulanır; uydurma, tahmin, garanti, yatırım tavsiyesi yok.
   - Ton olumlu ve cesaret verici (olumsuz veride fırsat tarafı), korku dili yok. Emoji/hashtag yok. Semt/ilçe sayma.
   - sahibinden.com'a doğrudan erişme.
2. **Canlı kur/altın** kendiliğinden güncelleniyor (finans.truncgil.com/v4/today.json; kaynak her dakikanın 1. saniyesinde yeni fiyat yayınlar, sayfa yaklaşık 2 sn sonra gösterir, saniyede bir sorulursa kaynak bağlantıyı keser; kaynak bazen yanıtın sonunu kesiyor, bu yüzden JSON.parse yerine fiyatlar metinden okunur; yedekler: aynı kaynağın /v3/today.json adresi, sonra ayrı sunucudaki finance.truncgil.com/api/today.json (28 Aralık'ta ana kaynak bir dakika boş yanıt verince eklendi, altın da var), en son open.er-api.com). Sadece kaynağın çalıştığını kontrol et (Selling değerleri 0 değil). Update_Date bugünün tarihi mi, dolar TCMB kuruna yakın mı (en çok %2 fark) bak. Bozulduysa js/kur.js'deki ANA için yeni ücretsiz, CORS açık bir kaynak bul.

3. **Banka konut kredisi oranları** → `data/bankalar.json` (iki yerde). Kaynak: https://www.kamu1.net/kredi-faiz-oranlari/konut-kredisi tablosu (Banka, Aylık faiz) + Emlak Haber Ajansı / Emlak Manşet günlük "konut kredisi" haberi ve hesapkurdu ile çapraz kontrol. Alanlar: ad, oran (aylık %), kar (katılım bankası ise true), not (tutar/vade sınırı, ek ürün şartı). tel: bankanın RESMÎ müşteri hizmetleri numarası; kredi sayfasında seçilen bankanın adıyla gösterilir (Anıl 26 Aralık: WhatsApp'a kredi mesajı gelmesin). Numaralar yalnız bankanın kendi sitesinden alınır, rehber sitelerine güvenilmez; her ayın ilk güncellemesinde yeniden kontrol et, oranları güncellerken tel alanını silme. tarih ve tarihYazi güncellenir. Oran bulunamayan banka listeden çıkarılmaz, eski oranıyla kalır ve özette belirtilir.

4. **Tarih** (Anıl 25 Aralık: "günlük tarih ile"): haberin tarihi ana sayfadaki haber satırında (.gunluk) ve Haberler başlığında gün adıyla yazar; ikisi de data/gundem.json içindeki tarih ve tarihYazi alanından gelir. Ana sayfadaki satır İLK paragrafın ilk cümlesini gösterir: en yeni ve en ilgi çekici haberi başa koy. Yeni haber çıkmasa bile her gün haberlerin hâlâ doğru olduğunu kontrol edip tarihi yenile.
5. **Kur doğruluğu**: gram, çeyrek, tam altın, dolar ve euroyu o günkü haber sitelerindeki satış fiyatlarıyla karşılaştır; fark %1'i geçerse Anıl'a bildir.

## Değiştiyse güncelle (index.html, iki yerde)
- **Kredi**: oranlar ve tarih data/bankalar.json'dan gelir, index.html'de elle değişecek faiz yazısı yok.
- **Rakamlarla İstanbul** (`.mkt`): TCMB KFE İstanbul yıllık artış (her ay ~3. hafta), sahibindex İstanbul m² ortancası (BETAM, ayın ~20-23'ü), TCMB ekspertiz İstanbul m² (çeyreklik). Kaynak satırındaki dönemi de güncelle.
- **İlan mesajları**: "Görmek istiyorum" ve "Teklif ver" WhatsApp metni sayfadaki ilandan oluşur (#ilan data-adres, data-oda, .spec, .price; Anıl 26 Aralık: ilan numarası değil adres ve bilgiler yazsın). Yeni ilanda data-adres ve data-oda da değişir; adrese bina ve daire numarası yazılmaz, yalnız resmî ilanda görünen sokak.
- **İlan** (`#portfoy`): https://www.century21.com.tr/danismanlar/anil-yalcin-4686 sayfasındaki portföyleri kontrol et. Fiyat/özellik değiştiyse güncelle; ilan kalktıysa ya da yeni ilan eklendiyse siteyi DEĞİŞTİRME, Anıl'a özetle bildir (onay gerekir).
- **Başarılar** (basarilar/index.html): yeni başarı bilgisi Anıl'dan gelmeden ekleme.

## Kontrol ve rapor
- Hazır test: `node araclar/site/kontrol.js <adres/> <ekran görüntüsü öneki> "2 Ocak 2027" Cumartesi` (ana sayfa haberi, Haberler, kredi, kur şeridi, taşma ve hata; önce yerelde `python3 -m http.server`, sonra canlı adreste).
- Playwright ile sayfayı aç: hata yok, yatay taşma yok, gundem bölümü dolu, en alttaki döviz şeridinde sayı ve bugünün saati var.
- Yayından 1-2 dk sonra canlı adresi curl ile kontrol et (200).
- Sonunda kısa Türkçe özet: bugünün gündem başlıkları, değişen rakamlar, kontrol sonucu. Bir şey başarısızsa yayınlama, nedenini yaz.
