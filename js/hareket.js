/* Yumuşak kaydırma ve sahne geçişleri: Lenis + GSAP. Efektler panel ya da sekme açılınca (panel.js) oynar. */
(function () {
  var azHareket = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var perde = document.getElementById('perde');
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

  // fotoğraf penceresi açıkken arka plan kaymasın
  var lb = document.getElementById('lb');
  if (lb) new MutationObserver(function () { lb.classList.contains('on') ? lenis.stop() : lenis.start(); }).observe(lb, { attributes: true, attributeFilter: ['class'] });

  // 2. Başlıkları kelime kelime böl (iç içe <em>, <br> korunur)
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
  var SAHNE = '.kim, .git, .odul, .kap > a, .bant p, .bant .ben, .kahraman .ben, .ben-b > img, .ben-y, .lead-box, .adm > li, .sek, .kq, .res, .afford, .ktab-w, .news, .mkt > div, .gv, .ld, .more-in, .alarm, .soz > *, .kart, .faq details, .cc, .map > *, .soc, .zirve > img, .grid > .card, .uyg-a > li';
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
  window.addEventListener('panel', function (e) { sahne(e.detail); requestAnimationFrame(function () { lenis.resize(); }); });
  var acik = document.querySelector('.panel.on') || document.querySelector('main');
  if (acik) sahne(acik, true);

  // 3. Düğmeler imleci hafifçe takip etsin (masaüstü)
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    document.querySelectorAll('.btn').forEach(function (b) {
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect();
        gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * 0.18, y: (e.clientY - r.top - r.height / 2) * 0.28, duration: 0.4, ease: 'power3.out' });
      });
      b.addEventListener('mouseleave', function () { gsap.to(b, { x: 0, y: 0, duration: 0.7, ease: 'elastic.out(1, 0.4)' }); });
    });
  }

  // 4. Sayfalar arası geçiş: perde iner, yeni sayfada kalkar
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
