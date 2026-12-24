S='/tmp/claude-0/s/780685727793/scratchpad/reklam3'
F='/tmp/claude-0/s/780685727793/scratchpad/reklam2/fonts'
fonts=f"""
@font-face{{font-family:DMS;src:url({F}/fontsource-dm-serif-display-5.0.18/package/files/dm-serif-display-latin-ext-400-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:DMS;src:url({F}/fontsource-dm-serif-display-5.0.18/package/files/dm-serif-display-latin-400-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F;}}
@font-face{{font-family:Man;font-weight:400;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-ext-400-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Man;font-weight:400;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-400-normal.woff2);unicode-range:U+0000-00FF;}}
@font-face{{font-family:Man;font-weight:700;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-ext-700-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Man;font-weight:700;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-700-normal.woff2);unicode-range:U+0000-00FF;}}
@font-face{{font-family:Man;font-weight:800;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-ext-800-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Man;font-weight:800;src:url({F}/fontsource-manrope-5.0.18/package/files/manrope-latin-800-normal.woff2);unicode-range:U+0000-00FF;}}
@font-face{{font-family:Bri;font-weight:800;src:url({F}/bricolage/package/files/bricolage-grotesque-latin-ext-800-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Bri;font-weight:800;src:url({F}/bricolage/package/files/bricolage-grotesque-latin-800-normal.woff2);unicode-range:U+0000-00FF;}}
@font-face{{font-family:Bri;font-weight:400;src:url({F}/bricolage/package/files/bricolage-grotesque-latin-ext-400-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Bri;font-weight:400;src:url({F}/bricolage/package/files/bricolage-grotesque-latin-400-normal.woff2);unicode-range:U+0000-00FF;}}
@font-face{{font-family:Ant;src:url({F}/fontsource-anton-5.0.18/package/files/anton-latin-ext-400-normal.woff2);unicode-range:U+0100-024F;}}
@font-face{{font-family:Ant;src:url({F}/fontsource-anton-5.0.18/package/files/anton-latin-400-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F;}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:var(--h);overflow:hidden}}
"""
P='file://'+S+'/foto/'

phone='<svg viewBox="0 0 24 24" width="40" height="40"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
def cta(bg,fg,b,site='#fff'):
    return f'<div class=cta style="position:absolute;left:64px;bottom:{b}px;background:{bg};color:{fg};border-radius:999px;padding:20px 32px;display:flex;align-items:center;gap:14px;box-shadow:0 14px 30px rgba(0,0,0,.25)">{phone}<div><small style="display:block;font-size:21px;font-weight:700">Hemen arayın, ücretsiz değerleme</small><b style="font-size:42px;font-weight:800;white-space:nowrap">0 536 321 29 96</b></div></div><div style="position:absolute;left:68px;bottom:{b+146}px;display:flex;align-items:center;gap:12px;font-family:Man;font-weight:800;font-size:34px;color:{site}"><svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3 3 3.8 6 3.8 9.5s-.8 6.500-3.800 9.500c-3-3-3.800-6-3.800-9.500S9 5.500 12 2.500z"/></svg>www.anilyalcin.com</div>'
def rozet(bg,fg,acc,top,right=64):
    return f'<div style="position:absolute;right:{right}px;top:{top}px;background:{bg};color:{fg};border-radius:18px;padding:12px 18px;text-align:center;font-weight:800;font-size:18px;line-height:1.2;border:3px solid #e8c766"><b style="font-family:Bri;font-size:48px;display:block;line-height:1;color:{acc}">%20</b>Satılık portföylerde<br>kazanç paylaşımı</div>'

def v1(h):  # gün batımı turuncu-mor, anahtar
    st=h>1500; t=150 if st else 60; b=230 if st else 56
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px}} body{{font-family:Man;color:#fff;position:relative;background:linear-gradient(160deg,#ff8a3d 0%,#ff5e62 38%,#a23cc4 75%,#5b2a9e 100%)}}
.ph{{position:absolute;left:64px;right:64px;top:{t+120}px;height:{'620' if st else '450'}px;border-radius:40px;background:url({P}p8293778.jpg) center 40%/cover;box-shadow:0 30px 60px rgba(60,10,80,.45);border:6px solid #fff}}
h1{{position:absolute;left:64px;right:64px;top:{t+(800 if st else 610)}px;font-family:DMS;font-weight:400;font-size:{'86' if st else '78'}px;line-height:1.02;letter-spacing:-1px}} h1 i{{font-style:normal;color:#ffe066}}
.sub{{position:absolute;left:64px;right:300px;top:{t+(1020 if st else 800)}px;font-size:{'34' if st else '30'}px;font-weight:700;line-height:1.3}}
.an{{position:absolute;right:10px;bottom:{b-10}px;height:{'600' if st else '470'}px}}
</style></head><body>
<img src="{P}c21-beyaz.svg" style="position:absolute;left:64px;top:{t+20}px;height:34px">{rozet('#3b1466','#fff','#ffe066',t)}
<div class=ph></div>
<h1>Yeni hayatınız<br><i>bir anahtar</i> uzağınızda.</h1>
<div class=sub>Evinizi doğru fiyatla, gönül rahatlığıyla birlikte satalım.</div>
<img class=an src="{P}anil_kesik.png">{cta('#ffe066','#3b1466',b)}
</body></html>"""

def v2(h):  # elektrik mavi-turkuaz, apartman
    st=h>1500; t=150 if st else 60; b=230 if st else 56
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px}} body{{font-family:Man;color:#fff;position:relative;background:#0a3cff}}
.ph{{position:absolute;inset:0 0 auto 0;height:{'1080' if st else '760'}px;background:url({P}p323780.jpg) center 30%/cover}}
.ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,60,255,.55) 0%,rgba(10,60,255,0) 22%,rgba(10,60,255,0) {'42' if st else '38'}%,#0a3cff {'58' if st else '57'}%,#00c2c7 100%)}}
h1{{position:absolute;left:64px;right:64px;top:{'1000' if st else '700'}px;font-family:Bri;font-weight:800;font-size:{'76' if st else '76'}px;line-height:.98;letter-spacing:-2px}} h1 i{{font-style:normal;color:#9dfff0}}
.sub{{position:absolute;left:64px;right:330px;top:{'1200' if st else '880'}px;font-size:{'34' if st else '29'}px;font-weight:700;line-height:1.3}}
.kart{{position:absolute;right:56px;bottom:{b+130}px;width:{'260' if st else '230'}px;text-align:center}}
.kart div{{width:100%;aspect-ratio:1;border-radius:50%;border:6px solid #9dfff0;background:url({P}anil.jpg) center 18%/cover;box-shadow:0 16px 30px rgba(0,0,0,.3)}}
.kart b{{display:block;font-family:Bri;font-size:30px;margin-top:10px}} .kart span{{font-size:19px;font-weight:700}}
</style></head><body><div class=ph></div><div class=ov></div>
<img src="{P}c21-beyaz.svg" style="position:absolute;left:64px;top:{t+20}px;height:34px">{rozet('#062a99','#fff','#9dfff0',t)}
<h1>Eviniz, düşündüğünüzden<br><i>daha değerli</i> olabilir.</h1>
<div class=sub>Ücretsiz değerlemeyle gerçek değerini birlikte öğrenelim.</div>
<div class=kart><div></div><b>Anıl Yalçın</b><span>Century 21 Nokta</span></div>
{cta('#fff','#0a3cff',b)}
</body></html>"""

def v3(h):  # mercan-pembe, anıl büyük + maket ev
    st=h>1500; t=150 if st else 60; b=230 if st else 56
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px}} body{{font-family:Man;color:#2a0b1a;position:relative;background:radial-gradient(90% 70% at 80% 60%,#ffd1dc 0%,#ff7a8a 55%,#ff4f6d 100%)}}
h1{{position:absolute;left:64px;right:64px;top:{t+(165 if st else 145)}px;font-family:Ant;font-weight:400;font-size:{'108' if st else '92'}px;line-height:1.18;text-transform:uppercase;color:#fff;text-shadow:0 6px 0 rgba(120,0,40,.18)}} h1 i{{font-style:normal;color:#2a0b1a}}
.ev{{position:absolute;left:64px;top:{t+(600 if st else 510)}px;width:{'400' if st else '370'}px;height:{'400' if st else '300'}px;border-radius:36px;background:url({P}p7578939.jpg) center/cover;border:6px solid #fff;transform:rotate(-4deg);box-shadow:0 24px 40px rgba(120,0,40,.3)}}
.sub{{position:absolute;left:64px;width:{'400' if st else '430'}px;top:{t+(1050 if st else 860)}px;font-size:{'32' if st else '27'}px;font-weight:800;line-height:1.3}}
.an{{position:absolute;right:-10px;bottom:{b-10}px;height:{'880' if st else '760'}px}}
.ad{{position:absolute;right:64px;bottom:{b+20}px;text-align:right;color:#fff;font-weight:700;font-size:20px;text-shadow:0 2px 8px rgba(0,0,0,.4)}} .ad b{{font-family:Ant;font-weight:400;font-size:38px;display:block}}
</style></head><body>
<img src="{P}c21-beyaz.svg" style="position:absolute;left:64px;top:{t+20}px;height:34px">{rozet('#2a0b1a','#fff','#ff9fb0',t)}
<h1>Evinizi satmak mı?<br><i>İlk adımı birlikte</i> atalım.</h1>
<img class=an src="{P}anil_kesik.png"><div class=ev></div>
<div class=sub>Fiyat, süreç ve masraflar baştan açık. Tek telefonla ücretsiz değerleme.</div>
{cta('#2a0b1a','#fff',b,'#2a0b1a')}
</body></html>"""
for n,f in [('1-anahtar',v1),('2-deger',v2),('3-ilk-adim',v3)]:
    for k,h in [('post',1350),('story',1920)]:
        open(f'{S}/out/{n}-{k}.html','w').write(f(h))
