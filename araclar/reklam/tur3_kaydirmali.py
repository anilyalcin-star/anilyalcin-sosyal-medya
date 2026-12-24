src=open('gen.py').read()
exec(src[:src.index('def cta')])
GL='<svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3 3 3.8 6 3.8 9.5s-.8 6.500-3.800 9.500c-3-3-3.800-6-3.800-9.500S9 5.500 12 2.500z"/></svg>'
T={
'1-anahtar':dict(bg='linear-gradient(150deg,#ff8a3d 0%,#ff5e62 38%,#a23cc4 75%,#5b2a9e 100%)',ink='#fff',acc='#ffe066',pbg='#ffe066',pfg='#3b1466',rbg='#3b1466',f='DMS',w=400,sz=80,lh=1.05,tt='none',ph='p8293778.jpg',pos='center 40%',h='Yeni hayatınız<br><i>bir anahtar</i> uzağınızda.'),
'2-deger':dict(bg='linear-gradient(165deg,#0a3cff 0%,#0a3cff 45%,#00c2c7 100%)',ink='#fff',acc='#9dfff0',pbg='#fff',pfg='#0a3cff',rbg='#062a99',f='Bri',w=800,sz=70,lh=1.05,tt='none',ph='p323780.jpg',pos='center 35%',h='Eviniz, düşündüğünüzden<br><i>daha değerli</i> olabilir.'),
'3-ilk-adim':dict(bg='radial-gradient(90% 80% at 80% 65%,#ffd1dc 0%,#ff7a8a 55%,#ff4f6d 100%)',ink='#2a0b1a',acc='#2a0b1a',pbg='#2a0b1a',pfg='#fff',rbg='#2a0b1a',f='Ant',w=400,sz=84,lh=1.2,tt='uppercase',ph='p7578939.jpg',pos='center',h='Evinizi satmak mı?<br><i>İlk adımı birlikte</i> atalım.'),
}
def page(t,h1,body,pill):
    hc='#fff'
    racc='#ff9fb0' if t['rbg']=='#2a0b1a' else t['acc']
    return f"""<!doctype html><html lang=tr><head><meta charset=utf-8><style>{fonts}
:root{{--h:1080px}} body{{font-family:Man;color:{t['ink']};position:relative;background:{t['bg']}}}
h1{{position:absolute;left:56px;right:40px;top:200px;font-family:{t['f']};font-weight:{t['w']};font-size:{t['sz']}px;line-height:{t['lh']};text-transform:{t['tt']};color:{hc};letter-spacing:-1px}} h1 i{{font-style:normal;color:{t['acc']}}}
.r{{position:absolute;right:56px;top:48px;background:{t['rbg']};color:#fff;border-radius:18px;padding:12px 18px;text-align:center;font-weight:800;font-size:18px;line-height:1.2;border:3px solid #e8c766}} .r b{{font-family:Bri;font-size:48px;display:block;line-height:1;color:{racc}}}
.p{{position:absolute;left:56px;bottom:56px;background:{t['pbg']};color:{t['pfg']};border-radius:999px;padding:20px 34px;display:flex;align-items:center;gap:16px;box-shadow:0 14px 30px rgba(0,0,0,.25)}} .p small{{display:block;font-size:23px;font-weight:700}} .p b{{font-size:42px;font-weight:800;white-space:nowrap}}
</style></head><body><img src="{P}c21-beyaz.svg" style="position:absolute;left:56px;top:72px;height:36px"><div class=r><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div>
<h1>{h1}</h1>{body}<div class=p>{pill}</div></body></html>"""
for n,t in T.items():
    ara=f'''<div style="position:absolute;left:56px;top:430px;width:530px;height:400px;border-radius:32px;border:6px solid #fff;background:url({P}{t['ph']}) {t['pos']}/cover;box-shadow:0 20px 40px rgba(0,0,0,.25)"></div>
<img src="{P}anil_kesik.png" style="position:absolute;right:-6px;bottom:0;height:650px">'''
    open(f'kare/{n}-1-ara.html','w').write(page(t,t['h'],ara,phone+'<div><small>Hemen arayın, ücretsiz değerleme</small><b>0 536 321 29 96</b></div>'))
    site=f'''<div style="position:absolute;right:64px;top:420px;width:380px;height:760px;border-radius:48px;border:12px solid #1a1a1a;background:url({P}site-ana.png) top center/100% auto #252526;box-shadow:0 24px 50px rgba(0,0,0,.4)"></div>
<div style="position:absolute;left:56px;top:440px;width:500px;font-size:35px;font-weight:800;line-height:1.35">Birkaç soruyu yanıtlayın, çalışmamı hazırlayıp sizi arayayım.</div>
<div style="position:absolute;left:56px;top:690px;display:flex;align-items:center;gap:22px"><div style="width:140px;height:140px;border-radius:50%;border:5px solid #fff;background:url({P}anil.jpg) center 18%/cover"></div><div style="font-size:22px;font-weight:700"><b style="font-size:34px;font-weight:800;display:block">Anıl Yalçın</b>Century 21 Nokta</div></div>'''
    open(f'kare/{n}-2-site.html','w').write(page(t,'Önce incelemek isterseniz<br><i>sitem</i> size açık.',site,GL+'<div><small>Sitemi ziyaret edin</small><b style="font-size:36px">www.anilyalcin.com</b></div>'))
