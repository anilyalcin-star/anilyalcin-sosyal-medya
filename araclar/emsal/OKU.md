# Emsal ilanlar sayfası – güncelleme

Sayfa: https://claude.ai/artifact/Q3jS55bcAbjw5iLpeYy8VL (yalnız Anıl açar; paylaşılmaz, içinde başka emlakçıların ilanları var; link değişmez)

Eve en yakın gerçek emlakjet ilanlarını gösterir. Dosyalar: index.html (sayfa.html), veri/<ilce>.json + veri/genel.json (evler), harita/<ilce>.json (sokak haritası, depoda), ham.json (toplanan ilanların ham kaydı; tazelemeyi hızlandırır). HAM İLAN VERİSİ DEPOYA KONMAZ.

## Tazeleme (~5-10 dk)
`pip install requests shapely` gerekir. <s> = scratchpad'de boş bir klasör.
1. Artifact'ten oku (action read, url yukarıda): `path: "ham.json"` ve `path: "veri/genel.json"`; dosyaların kaydedildiği yeri not al. Dosya listesini de al (action list, scope files).
2. `python3 araclar/emsal/topla.py <s>/ham.json --eski <okunan ham.json>` (arka planda; yalnız yeni ve fiyatı değişen ilanları açar). "DUR" yazarsa ya da ilan sayısı öncekinin %75'inden azsa yayınlama, bildir.
3. `python3 araclar/emsal/hazirla.py <s>/veri <bugünün tarihi YYYY-AA-GG> <ortalama> araclar/emsal/harita <s>/ham.json`
   <ortalama>: aynı gün m² hesaplayıcı güncellendiyse onun yeni piyasa.json'u, değilse 1. adımda okunan genel.json.
   "gerçekçi olmayan ucuz ev" sayısı 250-550 arasında olmalı; çok dışındaysa nedenine bakmadan yayınlama.
   "eksik" 200'ü geçerse yeni mahalle eklenmiştir: harita.py başındaki açıklamaya göre haritayı ve mahalleler.json'u yenile.
4. `node araclar/emsal/sina.js <s>/veri` : gerçek evlerle sınar ve sonucu genel.json'a yazar. "yeri belli" ortanca sapma satışta %14, kirada %12 altında olmalı; değilse yayınlama, bildir.
5. sayfa.html'i <s> içine kopyala, aynı url'ye yayınla: files = veri/ içindeki 40 dosya + ham.json (root <s>). harita/ değişmediyse gönderilmez, yayında kalır.

## Hesap (sayfa.html içindeki HESAP bölümü; sina.js aynı kodu kullanır)
- En benzer 12 ev: uzaklık (0,4 km), net m² (%25), oda, yaş (9 yıl), kat, dubleks, site, asansör, manzara, havuz, ısıtma, banyo ve fiyatın ne kadar çevrilmesi gerektiği. Hisseli ve arsa tapulu evler alınmaz (fiyatları emsalinden %8-10 düşük), aynı binadaki benzer daireler tek emsaldir, aynı evin farklı ilanları birleşir.
- Fiyatlar m² hesaplayıcının özellik katsayılarıyla girilen eve çevrilir; büyük yazılan fiyat ortadakidir (Anıl 22 Aralık; alt çeyrek yalnız aralıkta görünür). Yapılı −%3, tadilat gerekli −%3 ve net m² başına 12.000 TL (hesaplayıcıyla aynı).
- Beylikdüzü ve Esenyurt'ta 0-10 yaş evlerden, m² modelinin beklediğinin %60'ından ucuz olanlar alınmaz (hazirla.py, SAHTE; 22 Aralık'ta 381 ev). 3-5 yıllık kiraya denk geliyorlar, normali 9-14 yıl; çoğu birkaç firmanın aynı başlık şablonuyla verdiği ilanlar. Kural bütün İstanbul'a YAYILMAZ: Kadıköy, Maltepe, Üsküdar, Küçükçekmece gibi yerlerdeki çok ucuz evler gerçektir (hisseli, arsa tapulu, eski, fırsat).
- Son test (22 Aralık 2026, 5.000 gerçek ev): ortanca sapma satılıkta %10,9, kiralıkta %9,3.
