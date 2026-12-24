# Sanal drone uçuşu (ilk kullanım: Altıntepe, Kevser Sokağı, 24 Aralık 2026)

Gerçek bina yerleri, yollar ve arazi yüksekliğiyle 29 saniyelik dikey (1080x1920) uçuş. Gerçek çekim DEĞİL; videonun altında "Bilgisayar canlandırması" yazısı kalır.

1. Konum: Century 21 ilan sayfasının kaynağındaki `googleMapOperations.lat / lng` iğnesi. hazirla.py içindeki `C` ve seçili binanın OpenStreetMap numarası (`1238873023`) yeni portföye göre değişir.
2. Veri `v/` klasörüne iner: `api.openstreetmap.org/api/0.6/map.json?bbox=...` parçaları `o1.json, o2.json…`; arazi `s3.amazonaws.com/elevation-tiles-prod/terrarium/{14 ve 11}/x/y.png` dosyaları `t_14_x_y.png`, `t_11_x_y.png`.
3. `python3 hazirla.py` → `s/sahne.json, h.bin, uzak.bin`. three.js 0.160 paketi `s/three`, logo `s/nokta-beyaz.svg`.
4. `node dene.js 1.5 15 27` deneme kareleri; rota `RT`, etiketler `ETK`, yazılar `YZ` sahne.html içinde.
5. `kare/` klasörünü aç, `bash s/hepsi.sh` ile 870 kare (yaklaşık 5-6 dakika), sonra ffmpeg ile MP4.

Kurallar: seçili binanın önünü komşu bina kapatmasın (kamera sokağın açık tarafından dolaşsın), kapı numarası yazılmaz, uzaklıklar haritadan ölçülür ve "kuş uçuşu" diye yazılır, deniz görüntüsü dairenin manzarası gibi sunulmaz, müzik eklenmez.
