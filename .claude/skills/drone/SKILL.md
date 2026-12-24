---
name: drone
description: Bir semtin OpenStreetMap verisinden gerçek ölçekli 3B sanal drone uçuşu videosu üretir (sokak adları yolda düz yazılı, önemli noktalar işaretli, müziksiz). "/drone <semt>" ile kullan.
---
# /drone
1. Semtin sınır kutusunu belirle; api.openstreetmap.org/api/0.6/map.json?bbox=... ile bina, yol, park, kıyı verisini indir (büyükse parçalara böl).
2. three.js sahnesi kur: binalar (kat bilgisinden yükseklik, yoksa tahmini ve bunu altta belirt), yollar, sokak adları yola düz yazı, deniz/park renkli.
3. Kamera rotası: denizden ya da ana caddeden başla, mahalle içinden geç, yükselerek bitir. 1080x1920, 20-30 sn, kare kare kayıt.
4. Alt bilgi: "Harita verisi © OpenStreetMap katkıcıları (ODbL)". Century 21 Nokta markası.
5. Müziksiz hazırla (Anıl kendi üretilen müziği istemiyor), önizleme gönder, onay bekle.
6. Hazır araç: araclar/drone/ (OKU.md); yeni sahne kurma, bunu yeni konuma uyarla.
