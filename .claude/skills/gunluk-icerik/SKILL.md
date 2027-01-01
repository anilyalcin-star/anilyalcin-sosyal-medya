---
name: gunluk-icerik
description: Günün emlak gündemine bağlı içeriği hazırlar ve Anıl'ın onayına sunar; pazartesi ve cumartesi post + hikâye, çarşamba Reels. "/gunluk-icerik" ya da "bugünkü içeriği hazırla" denince kullan.
---

> PAYLAŞIM STANDARDI (Anıl 16 Aralık, her şeyin önünde): görselde "Satılık portföylerde %20 kazanç paylaşımı"; gerçek fotoğraf; Alıcıysanız/Satıcıysanız YOK; açıklama tek cümle, cesaretlendirici ve ikna edici; renkler bir önceki günden farklı; gündemle ilgili doğru bilgi.


> PAYLAŞIM GÜNLERİ (Anıl 1 Ocak 2027): PAZARTESİ ve CUMARTESİ post (sabit gönderi + sabit hikâye), ÇARŞAMBA Reels (sabit gönderi yok). Diğer günler içerik hazırlanmaz, Anıl açıkça isterse yapılır.

> Pazartesi ve cumartesi hareketli video hazırlanmaz.

# /gunluk-icerik
1. CLAUDE.md ve GECMIS.md'yi oku; son 3 günün konu ve stilini (gorseller/, git log) kontrol et, tekrarlama.
2. WebSearch (extended) ile son 24-48 saatin Türkiye/İstanbul emlak ve ekonomi haberlerini bul; rakamları en az 2 kaynakla doğrula.
3. Günün mesajını seç (gerekirse "bu hafta evinizi ilgilendiren 3 gelişme" formatı). Alıcıya ve satıcıya "size ne anlama geliyor, ben nasıl yardım ederim" açısı.
4. Stil: araclar/stiller/ içinden dün kullanılmayan biri (gundem, renkli, blok, manset). Century 21 renkleri ve gerçek logo, Anıl'ın fotoğrafı, tanıtım bölümü. Siyah zemin yok.
5. node araclar/render.js ile PNG üret, kontrol et; JPEG post (1080x1350) ve story (1080x1920).
6. YALNIZ ÇARŞAMBA, 5. adım yerine: Reels (1080x1920 MP4, yaklaşık 25-30 sn, 5 sakin sahne). CLAUDE.md "BEĞENİLEN REELS TARZI"na göre: gerçek çekim, büyüyüp küçülen renkli panelde kısa başlık, bir rakam karşılaştırması, sonda Anıl'ın fotoğrafı + telefon + site. Müzik ve çekim Mixkit'ten, sayfasındaki lisans "Free" olmalı ("Restricted" olmaz); araclar/muzik.py müziği kullanılmaz, seslendirme yok. Kapak görselini de hazırla.
7. Instagram, Facebook ve TikTok metinlerini yaz: kısa, olumlu, şeffaflık sözü, net çağrı; hashtag/emoji/kaynak satırı yok.
8. Dosyaları SendUserFile ile gönder, metinleri kod bloğunda ver ve "onaylıyorum" bekle. Onaysız paylaşma.
