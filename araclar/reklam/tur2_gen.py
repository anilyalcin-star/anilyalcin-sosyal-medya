import sys
S='/tmp/claude-0/s/780685727793/scratchpad/reklam2'
F=S+'/fonts'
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

def r1(h):
    st=h>1500
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px;--g:#d9bd7a}}
body{{background:#0b2a33;color:#fff;font-family:Man;position:relative}}
.bg{{position:absolute;inset:0;background:url({P}bogaz.jpg) {'30%' if st else '22%'} center/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,30,38,.92) 0%,rgba(6,30,38,.55) {'34%' if st else '40%'},rgba(6,30,38,.05) 58%,rgba(6,30,38,.35) 72%,rgba(6,30,38,.96) 88%)}}
.top{{position:absolute;left:64px;right:64px;top:{'150' if st else '64'}px;display:flex;justify-content:space-between;align-items:center}}
.top img{{height:36px}}
.rz{{background:var(--g);color:#0b2a33;border-radius:18px;padding:14px 20px;text-align:center;font-weight:800;font-size:19px;line-height:1.2}} .rz b{{font-family:DMS;font-weight:400;font-size:52px;display:block;line-height:1}}
h1{{position:absolute;left:64px;right:64px;top:{'330' if st else '190'}px;font-family:DMS;font-weight:400;font-size:{'104' if st else '96'}px;line-height:1.02;letter-spacing:-1px}}
h1 i{{font-style:normal;color:var(--g)}}
.sub{{position:absolute;left:64px;top:{'600' if st else '420'}px;font-size:34px;font-weight:700;color:#e8f1f2;max-width:760px;line-height:1.3}}
.alt{{position:absolute;left:64px;right:64px;bottom:{'230' if st else '56'}px;display:flex;align-items:center;gap:28px}}
.ft{{width:150px;height:150px;border-radius:50%;border:5px solid var(--g);background:url({P}anil.jpg) center 18%/cover;flex:none}}
.ad{{font-family:DMS;font-size:44px;line-height:1}} .un{{font-size:22px;color:#cfe0e2;margin-top:8px}}
.cta{{margin-left:auto;background:var(--g);color:#0b2a33;border-radius:999px;padding:22px 34px;display:flex;align-items:center;gap:16px}}
.cta small{{display:block;font-size:22px;font-weight:700}} .cta b{{font-size:44px;font-weight:800;letter-spacing:-.5px;white-space:nowrap}}
.ist{{position:absolute;left:64px;bottom:{'470' if st else '236'}px;font-size:24px;font-weight:700;letter-spacing:3px;color:var(--g)}}
</style></head><body><div class=bg></div><div class=sh></div>
<div class=top><img src="{P}c21-beyaz.svg"><div class=rz><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div></div>
<h1>Evinizin bugünkü<br>değeri <i>ne kadar?</i></h1>
<div class=sub>Tek telefonla, ücretsiz ve<br>yükümlülüksüz değerleme.</div>
<div class=ist>İSTANBUL'UN HER YERİNDE</div>
<div class=alt><div class=ft></div><div><div class=ad>Anıl Yalçın</div><div class=un>Century 21 Nokta<br>Gayrimenkul Danışmanı</div></div>
<div class=cta>{phone}<div><small>Hemen arayın</small><b>0 536 321 29 96</b></div></div></div>
</body></html>"""

def r2(h):
    st=h>1500
    ph= 820 if st else 600
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px;--z:#0f5b45;--l:#d7e96a;--g:#d9bd7a}}
body{{background:#f3f1e7;font-family:Man;color:#123;position:relative}}
.ph{{position:absolute;left:40px;right:40px;top:{'120' if st else '40'}px;height:{ph}px;border-radius:44px;background:url({P}p1571468.jpg) center/cover}}
.logo{{position:absolute;left:84px;top:{'160' if st else '80'}px;background:rgba(255,255,255,.92);padding:14px 22px;border-radius:16px}} .logo img{{height:30px;display:block}}
.rz{{position:absolute;right:84px;top:{'160' if st else '80'}px;background:var(--z);color:#fff;border-radius:18px;padding:14px 20px;text-align:center;font-weight:800;font-size:19px;line-height:1.2;border:3px solid var(--g)}} .rz b{{font-family:Bri;font-weight:800;font-size:50px;display:block;line-height:1;color:var(--l)}}
.blk{{position:absolute;left:40px;right:40px;top:{ph+(150 if st else 64)}px;bottom:{'120' if st else '40'}px;background:var(--z);border-radius:44px;color:#fff;padding:{'64' if st else '50'}px 56px}}
h1{{font-family:Bri;font-weight:800;font-size:{'68' if st else '62'}px;line-height:1.02;letter-spacing:-1.5px;max-width:{'640' if st else '640'}px}} h1 i{{font-style:normal;color:var(--l)}}
ul{{list-style:none;margin-top:{'44' if st else '30'}px;font-size:{'32' if st else '27'}px;font-weight:700;line-height:1.75}} li:before{{content:"";display:inline-block;width:16px;height:16px;border-radius:50%;background:var(--l);margin-right:16px;vertical-align:2px}}
.cta{{position:absolute;left:56px;bottom:{'64' if st else '46'}px;background:var(--l);color:var(--z);border-radius:999px;padding:18px 30px;display:flex;align-items:center;gap:14px}} .cta small{{display:block;font-size:20px;font-weight:700}} .cta b{{font-size:{'44' if st else '38'}px;font-weight:800;white-space:nowrap}}
.an{{position:absolute;right:{'20' if st else '0'}px;bottom:{'120' if st else '40'}px;height:{'600' if st else '600'}px}}
.ad{{position:absolute;right:70px;bottom:{'140' if st else '56'}px;text-align:right;color:#fff;font-size:20px;font-weight:700;text-shadow:0 2px 8px rgba(0,0,0,.5)}} .ad b{{font-family:Bri;font-size:34px;display:block}}
</style></head><body><div class=ph></div><div class=logo><img src="{P}c21.svg"></div><div class=rz><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div>
<div class=blk><h1>Satmadan önce<br><i>doğru fiyatı</i><br>birlikte belirleyelim.</h1>
<ul><li>Ücretsiz piyasa değerlemesi</li><li>Emsallere dayalı fiyat önerisi</li><li>İlandan tapuya kadar yanınızda</li></ul>
<div class=cta>{phone}<div><small>Hemen arayın</small><b>0 536 321 29 96</b></div></div></div>
<img class=an src="{P}anil_kesik.png"><div class=ad><b>Anıl Yalçın</b>Century 21 Nokta</div>
</body></html>"""

def r3(h):
    st=h>1500
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:{h}px;--g:#d4b46a;--a:#1d1c1a}}
body{{background:radial-gradient(120% 80% at 70% 30%,#3a3222 0%,#1d1c1a 60%);font-family:Man;color:#fff;position:relative}}
.top{{position:absolute;left:64px;right:64px;top:{'150' if st else '60'}px;display:flex;justify-content:space-between;align-items:center}} .top img{{height:34px}}
.rz{{border:3px solid var(--g);color:var(--g);border-radius:18px;padding:12px 18px;text-align:center;font-weight:800;font-size:18px;line-height:1.2}} .rz b{{font-family:Ant;font-weight:400;font-size:50px;display:block;line-height:1;color:#fff}}
.kart{{position:absolute;right:{'280' if st else '72'}px;top:{'580' if st else '230'}px;width:{'500' if st else '410'}px;transform:rotate(3deg);border:6px solid var(--g);border-radius:24px;box-shadow:0 30px 60px rgba(0,0,0,.55)}}
.bir{{position:absolute;left:{'90' if st else '64'}px;top:{'300' if st else '150'}px;font-family:Ant;font-size:{'300' if st else '260'}px;line-height:1;color:var(--g)}}
.ust{{position:absolute;left:{'360' if st else '64'}px;top:{'360' if st else '440'}px;width:{'660' if st else '480'}px;font-size:24px;font-weight:700;letter-spacing:2px;color:var(--g);line-height:1.45;text-transform:uppercase}}
h1{{position:absolute;left:64px;right:64px;top:{'1270' if st else '760'}px;font-family:Ant;font-weight:400;font-size:{'100' if st else '92'}px;line-height:1.02;text-transform:uppercase}} h1 i{{font-style:normal;color:var(--g)}}
.sub{{position:absolute;left:64px;top:{'1495' if st else '965'}px;font-size:30px;font-weight:700;color:#e9e2d0}}
.cta{{position:absolute;left:64px;bottom:{'200' if st else '60'}px;background:var(--g);color:var(--a);border-radius:999px;padding:20px 32px;display:flex;align-items:center;gap:14px}} .cta small{{display:block;font-size:21px;font-weight:700}} .cta b{{font-size:42px;font-weight:800;white-space:nowrap}}
.ad{{position:absolute;right:64px;bottom:{'210' if st else '70'}px;text-align:right;font-size:21px;color:#d8d0bd;font-weight:700}} .ad b{{font-family:Ant;font-weight:400;font-size:40px;display:block;color:#fff;letter-spacing:1px}}
</style></head><body>
<div class=top><img src="{P}c21-beyaz.svg"><div class=rz><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div></div>
<div class=bir>1.</div><div class=ust>Century 21 Türkiye-KKTC geneli<br>Günün Ciro Şampiyonu<br>7 Aralık 2026</div>
<img class=kart src="{P}basari-ciro-bg.jpg">
<h1>Sıradaki başarı<br><i>sizin eviniz</i> olsun.</h1>
<div class=sub>Ücretsiz değerleme için hemen arayın.</div>
<div class=cta>{phone}<div><small>Hemen arayın</small><b>0 536 321 29 96</b></div></div>
<div class=ad><b>ANIL YALÇIN</b>Century 21 Nokta</div>
</body></html>"""

for n,f in [('1-bogaz',r1),('2-salon',r2),('3-sampiyon',r3)]:
    for k,h in [('post',1350),('story',1920)]:
        open(f'{S}/out/{n}-{k}.html','w').write(f(h))
