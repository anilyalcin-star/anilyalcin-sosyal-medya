---
name: gunluk-icerik
description: Günün emlak gündemine bağlı Instagram post + story + hareketli Reels/TikTok videosunu hazırlar ve Anıl'ın onayına sunar. "/gunluk-icerik" ya da "bugünkü içeriği hazırla" denince kullan.
---

> PAYLAŞIM STANDARDI (Anıl 16 Aralık, her şeyin önünde): görselde "Satılık portföylerde %20 kazanç paylaşımı"; gerçek fotoğraf; Alıcıysanız/Satıcıysanız YOK; açıklama tek cümle, cesaretlendirici ve ikna edici; renkler bir önceki günden farklı; gündemle ilgili doğru bilgi.


> PAYLAŞIM GÜNLERİ (Anıl 25 Aralık): yalnız pazartesi, çarşamba ve cumartesi. Diğer günler içerik hazırlanmaz, Anıl açıkça isterse yapılır.

> KURAL (Anıl 15 Aralık): Hareketli video/Reels HAZIRLAMA. Yalnızca sabit gönderi + sabit story; video sadece açıkça istenirse.

# /gunluk-icerik
1. CLAUDE.md ve GECMIS.md'yi oku; son 3 günün konu ve stilini (gorseller/, git log) kontrol et, tekrarlama.
2. WebSearch (extended) ile son 24-48 saatin Türkiye/İstanbul emlak ve ekonomi haberlerini bul; rakamları en az 2 kaynakla doğrula.
3. Günün mesajını seç (gerekirse "bu hafta evinizi ilgilendiren 3 gelişme" formatı). Alıcıya ve satıcıya "size ne anlama geliyor, ben nasıl yardım ederim" açısı.
4. Stil: araclar/stiller/ içinden dün kullanılmayan biri (gundem, renkli, blok, manset). Century 21 renkleri ve gerçek logo, Anıl'ın fotoğrafı, tanıtım bölümü. Siyah zemin yok.
5. node araclar/render.js ile PNG üret, kontrol et; JPEG post (1080x1350) ve story (1080x1920).
6. Story'yi CSS animasyonuyla hareketlendir (araclar/stiller/gundem/story_anim.html örneği), kare kare kaydet, 10-15 sn MP4; MÜZİKSİZ hazırla (üretilmiş müzik eklenmez; Anıl uygulamadan ekler ya da onaylı gerçek telifsiz parça kullanılır).
7. Instagram, Facebook ve TikTok metinlerini yaz: kısa, olumlu, şeffaflık sözü, net çağrı; hashtag/emoji/kaynak satırı yok.
8. Dosyaları SendUserFile ile gönder, metinleri kod bloğunda ver ve "onaylıyorum" bekle. Onaysız paylaşma.
