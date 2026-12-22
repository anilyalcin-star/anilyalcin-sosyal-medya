/* Yumuşak kaydırma ve sahne geçişleri: Lenis + GSAP. Panelli sayfada (panel.js) efektler panel ya da sekme açılınca oynar. */
(function () {
  var azHareket = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var perde = document.getElementById('perde');
  var panelli = !!document.querySelector('.panel, .sp');
  function perdeKaldir() { if (perde) perde.classList.add('git'); }
  if (azHareket || !window.gsap || !window.ScrollTrigger || !window.Lenis) { perdeKaldir(); return; }

  gsap.registerPlugin(ScrollTrigger);
  document.documentElement.classList.add('hareketli');

  // 1. Yumuşak kaydırma
  var lenis = new Lenis({ lerp: 0.09, wheelMultiplier: 1, smoothWheel: true });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
  gsap.ticker.lagSmoothing(0);
  window.lenis = lenis;

  // sayfa içi bağlantılar yumuşak gitsin
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]');
    if (!a || panelli) return;
    var id = a.getAttribute('href');
    if (id.length < 2) { e.preventDefault(); lenis.scrollTo(0, { duration: 1.4 }); return; }
    var hedef = document.querySelector(id);
    if (!hedef) return;
    e.preventDefault();
    lenis.scrollTo(hedef, { offset: -96, duration: 1.4, easing: function (x) { return 1 - Math.pow(1 - x, 4); } });
  });

  // fotoğraf penceresi açıkken arka plan kaymasın
  var lb = document.getElementById('lb');
  if (lb) new MutationObserver(function () { lb.classList.contains('on') ? lenis.stop() : lenis.start(); }).observe(lb, { attributes: true, attributeFilter: ['class'] });

  // 2. Menü: aşağı inerken gizlen, yukarı çıkarken görün
  var hd = document.querySelector('header');
  if (hd && !panelli) {
    var son = 0;
    lenis.on('scroll', function (l) {
      var y = l.scroll;
      hd.classList.toggle('gizli', y > 260 && y > son);
      son = y;
    });
  }

  // 3. Başlıkları kelime kelime böl (iç içe <em>, <br> korunur)
  function bol(el) {
    if (el.dataset.bol) return; el.dataset.bol = '1';
    (function yuru(n) {
      Array.prototype.slice.call(n.childNodes).forEach(function (c) {
        if (c.nodeType === 3) {
          var parca = c.textContent.split(/(\s+)/), frag = document.createDocumentFragment();
          parca.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(p)); return; }
            var d = document.createElement('span'); d.className = 'k';
            var i = document.createElement('span'); i.className = 'ki'; i.textContent = p;
            d.appendChild(i); frag.appendChild(d);
          });
          c.parentNode.replaceChild(frag, c);
        } else if (c.nodeType === 1 && c.tagName !== 'BR') yuru(c);
      });
    })(el);
  }

  // Panelli sayfa: açılan panelin başlığı kelime kelime, kartları akarak gelir
  var SAHNE = '.eyebrow, .lead, .sub, .ticks, .award-chip, .me, .kutu > a, .fay, .lead-box, .acd, .sek, .kq, .res, .afford, .ktab-w, .rates, .news, .mkt > div, .gv, .ld, .more-in, .alarm, .ab-t > p, .ph, .vm > div, .soz > *, .yon-k, .faq details, .cc, .save, .map > *, .soc, .stats .in > *, .story > p, .big, .cta, .poster, .grid > .card, .tl > div';
  function sahne(el, ilk) {
    var h = gsap.utils.toArray(el.querySelectorAll('h1, h2')).filter(function (x) { return x.offsetParent; });
    var k = gsap.utils.toArray(el.querySelectorAll(SAHNE)).filter(function (x) { return x.offsetParent; });
    var g = ilk ? 0.45 : 0;
    h.forEach(function (x) {
      bol(x);
      gsap.fromTo(x.querySelectorAll('.ki'), { yPercent: 115, rotate: 3 }, { yPercent: 0, rotate: 0, duration: 0.85, ease: 'expo.out', stagger: 0.035, delay: g, overwrite: true });
    });
    gsap.fromTo(k, { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.65, ease: 'power3.out', stagger: { each: 0.04, amount: Math.min(0.45, k.length * 0.04) }, delay: g + 0.05, overwrite: true, clearProps: 'transform,opacity' });
  }
  if (panelli) {
    window.addEventListener('panel', function (e) { sahne(e.detail); requestAnimationFrame(function () { lenis.resize(); }); });
    var acik = document.querySelector('.panel.on') || document.querySelector('main');
    if (acik) sahne(acik, true);
  }

  var basliklar = panelli ? [] : gsap.utils.toArray('h1, h2');
  basliklar.forEach(function (h) {
    bol(h);
    var ic = h.querySelectorAll('.ki');
    var ilk = h.closest('.hero');
    gsap.from(ic, {
      yPercent: 115, rotate: 3, duration: 1.1, ease: 'expo.out', stagger: 0.045,
      delay: ilk ? 0.55 : 0,
      scrollTrigger: ilk ? null : { trigger: h, start: 'top 88%' }
    });
    // altın vurgu: başlığın arkasından geçen ışık şeridi
    var serit = document.createElement('span'); serit.className = 'serit'; h.appendChild(serit);
    gsap.fromTo(serit, { scaleX: 0, transformOrigin: 'left center' }, {
      scaleX: 1, duration: 0.55, ease: 'power3.inOut', delay: ilk ? 0.45 : 0,
      scrollTrigger: ilk ? null : { trigger: h, start: 'top 88%' },
      onComplete: function () { gsap.to(serit, { scaleX: 0, transformOrigin: 'right center', duration: 0.55, ease: 'power3.inOut' }); }
    });
  });

  if (!panelli) {
  // 4. Küçük yazılar ve kartlar akarak gelsin
  gsap.utils.toArray('.eyebrow, .lead, .hero p.sub, .ticks, .award-chip, .me, .story > p, .big').forEach(function (el) {
    var ilk = el.closest('.hero');
    gsap.from(el, { y: 26, opacity: 0, duration: 1, ease: 'power3.out', delay: ilk ? 0.8 : 0,
      scrollTrigger: ilk ? null : { trigger: el, start: 'top 90%' } });
  });
  var kartSec = '.card, .soz > div, .mkt > div, .cc, .vm > div, .step, .faq details, .rc, .news, .save, .mapbox, .alarm, .ld, .kq, .res, .afford, .ktab-w, .stats .in > div, .stats .in > a, .yon-k, .grid > .card, .tl > div';
  ScrollTrigger.batch(kartSec, {
    start: 'top 92%',
    onEnter: function (b) { gsap.fromTo(b, { y: 48, opacity: 0 }, { y: 0, opacity: 1, duration: 1, ease: 'expo.out', stagger: 0.08, overwrite: true }); }
  });
  gsap.set(kartSec, { opacity: 0 });

  // 5. Fotoğraflar perde açılır gibi, hafif yakınlaşmayla
  gsap.utils.toArray('.gv-st, .ph img, .poster, .map iframe').forEach(function (el) {
    gsap.fromTo(el, { clipPath: 'inset(12% 8% 12% 8% round 16px)' }, {
      clipPath: 'inset(0% 0% 0% 0% round 16px)', duration: 1.3, ease: 'expo.out',
      scrollTrigger: { trigger: el, start: 'top 90%' }
    });
    var img = (el.tagName === 'IMG' || el.classList.contains('gv-st')) ? null : el.querySelector('img');
    if (img) gsap.fromTo(img, { scale: 1.18 }, { scale: 1, duration: 1.6, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 90%' } });
  });

  // 6. Arka plan fotoğrafları kaydırdıkça derinlik versin
  gsap.utils.toArray('.hero .bg, .hero-bg').forEach(function (bg) {
    gsap.to(bg, { yPercent: 14, scale: 1.06, ease: 'none', scrollTrigger: { trigger: bg.closest('section'), start: 'top top', end: 'bottom top', scrub: true } });
  });
  var kutu = document.querySelector('.lead-box');
  if (kutu) gsap.from(kutu, { y: 60, opacity: 0, duration: 1.2, ease: 'expo.out', delay: 0.7 });
  }

  // 7. Düğmeler imleci hafifçe takip etsin (masaüstü)
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.btn').forEach(function (b) {
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * 0.18, y: (e.clientY - r.top - r.height / 2) * 0.28, duration: 0.4, ease: 'power3.out' });
      });
      b.addEventListener('mouseleave', function () { gsap.to(b, { x: 0, y: 0, duration: 0.7, ease: 'elastic.out(1, 0.4)' }); });
    });
  }

  // 8. Sayfalar arası geçiş: perde iner, yeni sayfada kalkar
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey) return;
    var h = a.getAttribute('href');
    if (!h || h.charAt(0) === '#' || /^(tel:|mailto:|https?:|javascript:)/.test(h) || /\.(vcf|pdf|jpg)$/i.test(h)) return;
    if (!perde) return;
    e.preventDefault();
    perde.classList.remove('git'); perde.classList.add('gel');
    requestAnimationFrame(function () { requestAnimationFrame(function () { perde.classList.add('ac'); }); });
    setTimeout(function () { location.href = a.href; }, 680);
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted && perde) { perde.classList.remove('gel', 'ac'); perde.classList.add('git'); } });

  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
  requestAnimationFrame(perdeKaldir);
})();
