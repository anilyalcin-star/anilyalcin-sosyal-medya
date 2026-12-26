/* Telefona yükleme özelliği 26 Aralık 2026'da kaldırıldı (Anıl istedi). Bu dosya SİLİNMEZ: siteyi daha önce açmış telefonlarda kalan eski çalışanı ve önbelleğini temizler. */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('anilyalcin')).map(x=>caches.delete(x)))).then(()=>self.registration.unregister())));
