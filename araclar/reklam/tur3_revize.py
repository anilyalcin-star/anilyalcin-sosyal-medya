# Tur 3 (revize): ilk bakışta "gayrimenkul, ev alım satımı" okunan kaydırmalı kartlar
src=open('gen.py').read(); exec(src[:src.index('def cta')])
import os; os.makedirs('kare2',exist_ok=True)
GL='<svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c3 3 3.800 6 3.800 9.500s-.8 6.500-3.800 9.500c-3-3-3.800-6-3.800-9.500s.8-6.500 3.800-9.500z"/></svg>'
T={
'1-satis':dict(bg='linear-gradient(160deg,#0a8df0 0%,#0b6fd6 55%,#073a8c 100%)',acc='#ffc93c',on='#0a2a5c',f='Bri',w=800,sz=74,lh=1.04,ph='p323780.jpg',pos='center 40%',et='EV SATIŞI',
  h='Evinizi satmak mı<br>istiyorsunuz?',s='Gerçek değerini birlikte belirleyelim, doğru alıcıyla buluşturalım.',
  shot='site-satmak.png',h2='Evinizin değerini<br>sitemde öğrenin.',s2='Evinizin bilgilerini yazın, çalışmamı hazırlayıp sizi arayayım.'),
'2-alis':dict(bg='linear-gradient(160deg,#12b886 0%,#0a8f6c 50%,#05564a 100%)',acc='#e6ff5c',on='#04443a',f='DMS',w=400,sz=80,lh=1.0,ph='p5998138.jpg',pos='center 60%',et='EV ALIMI',
  h='Ev almak mı<br>istiyorsunuz?',s='Bütçenize ve hayalinize uyan evi birlikte bulalım.',
  shot='site-almak.png',h2='Aradığınız evi<br>sitemde anlatın.',s2='Bütçenizi ve isteklerinizi yazın, uygun evlerle sizi arayayım.'),
'3-alim-satim':dict(bg='linear-gradient(150deg,#ff8a3d 0%,#ff5e62 45%,#b52d7e 100%)',acc='#ffe66b',on='#6a1245',f='Bri',w=800,sz=70,lh=1.04,ph='p8293778.jpg',pos='center 40%',et='EV ALIM SATIMI',
  h='Evinizi satarken de<br>yenisini alırken de<br>yanınızdayım.',s='',
  shot='site-ana.png',h2='Satmak da almak da<br>bir adım uzağınızda.',s2='Sitemde isteğinizi seçin, bilgilerinizi bırakın, sizi arayayım.'),
}
def page(t,h,s,body,pill):
    top=300 if True else 0
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:1080px}} body{{font-family:Man;color:#fff;position:relative;background:{t['bg']}}}
.et{{position:absolute;left:56px;top:140px;background:{t['acc']};color:{t['on']};font-weight:800;font-size:31px;padding:12px 24px;border-radius:14px;letter-spacing:.5px}}
h1{{position:absolute;left:56px;top:226px;font-family:{t['f']};font-weight:{t['w']};font-size:{t['sz']}px;line-height:{t['lh']};letter-spacing:-1px}}
.r{{position:absolute;right:48px;top:44px;background:{t['on']};border-radius:18px;padding:12px 16px;text-align:center;font-weight:800;font-size:18px;line-height:1.2;border:3px solid #e8c766}} .r b{{font-family:Bri;font-size:46px;display:block;line-height:1;color:{t['acc']}}}
.s{{position:absolute;left:56px;top:404px;width:560px;font-size:32px;font-weight:700;line-height:1.3}}
.p{{position:absolute;left:56px;bottom:48px;background:{t['acc']};color:{t['on']};border-radius:999px;padding:18px 34px;display:flex;align-items:center;gap:16px;box-shadow:0 14px 30px rgba(0,0,0,.28);z-index:3}} .p small{{display:block;font-size:24px;font-weight:800}} .p b{{font-size:42px;font-weight:800;white-space:nowrap}}
</style></head><body><img src="{P}c21-beyaz.svg" style="position:absolute;left:56px;top:66px;height:38px"><div class=r><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div>
<div class=et>GAYRİMENKUL DANIŞMANI · {t['et']}</div><h1>{h}</h1><div class=s>{s}</div>{body}<div class=p>{pill}</div></body></html>"""
for n,t in T.items():
    ust=490 if n=='3-alim-satim' else 530
    ara=f'''<div style="position:absolute;left:56px;top:{ust}px;width:580px;height:{880-ust}px;border-radius:32px;border:6px solid #fff;background:url({P}{t['ph']}) {t['pos']}/cover;box-shadow:0 20px 40px rgba(0,0,0,.28)"></div>
<img src="{P}anil_kesik.png" style="position:absolute;right:-30px;bottom:0;height:650px">
<div style="position:absolute;right:40px;bottom:48px;background:#fff;color:{t['on']};border-radius:16px;padding:12px 20px;font-size:21px;font-weight:700;z-index:3"><b style="display:block;font-size:30px;font-weight:800">Anıl Yalçın</b>Century 21 Nokta</div>'''
    open(f'kare2/{n}-1-ara.html','w').write(page(t,t['h'],t['s'],ara,phone+'<div><small>Ev alım satımı için arayın</small><b>0 536 321 29 96</b></div>'))
    site=f'''<div style="position:absolute;right:56px;top:300px;width:390px;height:844px;border-radius:50px;border:12px solid #10151c;background:url({P}{t['shot']}) top center/100% auto #fff;box-shadow:0 24px 50px rgba(0,0,0,.4)"></div>
<div style="position:absolute;left:56px;top:660px;display:flex;align-items:center;gap:22px"><div style="width:180px;height:180px;border-radius:50%;border:6px solid #fff;background:url({P}anil.jpg) center 18%/cover"></div><div style="font-size:25px;font-weight:700"><b style="font-size:38px;font-weight:800;display:block">Anıl Yalçın</b>Century 21 Nokta</div></div>'''
    p=page(dict(t,sz=(54 if n=='3-alim-satim' else 62) if t['f']=='Bri' else 72),t['h2'],t['s2'],site,GL+'<div><small>Sitemi ziyaret edin</small><b style="font-size:36px">www.anilyalcin.com</b></div>')
    p=p.replace('.s{position:absolute;left:56px;top:404px;width:560px','.s{position:absolute;left:56px;top:420px;width:500px')
    open(f'kare2/{n}-2-site.html','w').write(p)
