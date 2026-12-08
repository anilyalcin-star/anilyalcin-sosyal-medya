---
name: paylas
description: Anıl'ın onayladığı içeriği (post, story, Reels/video) Instagram, Facebook ve TikTok'ta yayınlar ve linkleri bildirir. "/paylas" ya da "paylaş/onaylıyorum" denince kullan.
---
# /paylas
1. Dosyaları depoda gorseller/YYYY-AA-GG/ altına koy, commit (user.name "Anıl Yalçın", email noreply@users.noreply.github.com) ve `git -c push.negotiate=true push origin main`; raw.githubusercontent.com bağlantılarının 200 döndüğünü doğrula.
2. Instagram: Windsor (instagram, 17841455464696629) create_image_post / create_story / create_video_post (share_to_feed true). Zaman aşımında önce get_data ile kontrol et, körlemesine tekrar etme.
3. Facebook/TikTok: Windsor'da facebook_organic / tiktok_organic_v2 bağlıysa oradan; değilse Metricool (blogId 8483015). Metricool limit hatası verirse bildir ve Windsor bağlantı linklerini hatırlat.
4. Sonra yayın durumunu kontrol et, linkleri bildir, GECMIS.md'ye kısa not ekle.
