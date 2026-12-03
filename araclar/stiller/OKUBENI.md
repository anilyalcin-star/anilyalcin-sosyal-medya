# Görsel stilleri

Her gün farklı bir stil kullanılır: stil = ["klasik","renkli","blok","manset"][yılın günü % 4]

Yerleşim (çalışma klasöründe):
- ./icerik/base.css  ← araclar/stiller/base.css
- ./icerik/sahne.js  ← araclar/stiller/sahne.js (renkli stil için İstanbul illüstrasyonu)
- ./icerik/varlik/anil.jpg ← araclar/varlik/anil.jpg
- ./icerik/YYYY-AA-GG/post.html ve story.html ← araclar/stiller/<stil>/post.html, story.html
- ./fonts/ içinde: npm pack @fontsource/space-grotesk@5.0.18 @fontsource/inter@5.0.18 @fontsource/playfair-display@5.0.18
  ve her tgz'yi `tar xzf X.tgz --one-top-level=X` ile aç.

Şablonlarda yalnızca metin, rakam, tarih ve kaynak değiştirilir. Rakamlar ile etiketlerin anlamı
birbiriyle tutarlı olmalı (ör. Türkiye ortalaması "Satıyorsanız" başlığının yanında durmamalı).
"Son dakika" gibi ifadeler yalnızca gerçekten o gün açıklanan haber için kullanılır.
