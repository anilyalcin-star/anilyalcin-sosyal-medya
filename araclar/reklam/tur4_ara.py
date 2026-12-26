# Tur 4 (26 Aralık 2026): tek görsel, tek düğme "Şimdi Ara"; site ve form yok (Anıl: "insanların form doldurmasını istemiyorum, bilgi alıp beni arasınlar")
# Kullanım: python3 tur4_ara.py <çalışma klasörü>   (içinde foto/b<pexels no>.jpg ve fonts/<ad>/package/files; sonra html'ler 1080x1350 çekilir)
import sys,os,glob
D=os.path.abspath(sys.argv[1]); V=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../varlik')); os.makedirs(D+'/html',exist_ok=True)
F=''.join(f"@font-face{{font-family:{k};font-weight:{w};src:url(file://{D}/fonts/{k}/package/files/{k}-{s}-{w}-normal.woff2);unicode-range:{r}}}" for k in('lexend','sora','outfit','figtree') for w in(600,800) for s,r in(('latin','U+0000-00FF,U+0131,U+0152-0153,U+2000-206F'),('latin-ext','U+0100-0130,U+0132-0151,U+0154-02FF,U+20BA')))
TEL='<svg viewBox="0 0 24 24" width="{0}" height="{0}" fill="currentColor"><path d="M6.6 10.8c1.4 2.8 3.8 5.200 6.600 6.600l2.200-2.200c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.600 21 3 13.400 3 4c0-.6.4-1 1-1h3.500c.6 0 1 .4 1 1 0 1.300.2 2.500.6 3.600.1.3 0 .7-.2 1L6.600 10.800z"/></svg>'
OK='<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>'
def sayfa(css,ic): return f'<!doctype html><html lang="tr"><meta charset="utf-8"><style>{F}*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;position:relative;overflow:hidden}}div,img,h1{{position:absolute}}span,b,small{{position:static}}{css}</style><body>{ic}</body></html>'
def yirmi(st): return f'<div class="yr" style="{st}"><b>%20</b>Satılık portföylerde<br>kazanç paylaşımı</div>'
YR='.yr{text-align:center;font-weight:600;font-size:21px;line-height:1.22;border-radius:20px;padding:12px 18px 14px}.yr b{display:block;font-size:52px;line-height:1;font-weight:800}'
# 1 SATIŞ: üstte tam genişlik salon, altta sarı alan, sağda Anıl
h1=sayfa(f'''body{{background:#ffc72e;color:#1d2b53;font-family:figtree}}{YR}
.f{{left:0;top:0;width:1080px;height:560px;background:url(file://{D}/foto/b1571460.jpg) center 55%/cover}}
.e{{left:56px;top:520px;background:#1d2b53;color:#fff;font:800 30px figtree;padding:20px 28px;border-radius:16px}}
h1{{left:56px;top:632px;font:800 78px/1.02 lexend;letter-spacing:-2.500px}}
.m{{left:56px;width:600px;display:block;font-size:31px;line-height:1.25;font-weight:600;padding-left:62px}}.m b{{display:block;font-weight:800;font-size:34px}}.m i{{position:absolute;left:0;top:4px;width:44px;height:44px;border-radius:50%;background:#1d2b53;color:#ffc72e;font:800 25px/44px lexend;text-align:center}}
.t{{left:0;bottom:0;width:1080px;height:150px;background:#1d2b53;color:#fff}}''',
f'''<div class="f"></div><img src="file://{V}/c21-koyu.svg" style="left:56px;top:52px;height:78px;background:#fff;padding:20px 26px;border-radius:16px">{yirmi("right:44px;top:44px;background:#1d2b53;color:#fff")}
<img src="file://{V}/anil_kesik.png" style="right:-62px;bottom:150px;height:640px"><div class="e">GAYRİMENKUL DANIŞMANI · EV SATIŞI</div><h1>Evinizi satmadan<br>önce üç bilgi</h1>
<div class="m" style="top:818px"><i>1</i><b>Tapu harcı</b>Alıcı ve satıcı ayrı ayrı %2 öder.</div><div class="m" style="top:930px"><i>2</i><b>Doğru fiyat</b>Benzer evlerin ilanlarıyla belirlenir.</div><div class="m" style="top:1042px"><i>3</i><b>Belgeler</b>Başlamak için tapu ve kimlik yeter.</div>
<div class="t"><div style="left:56px;top:30px;width:90px;height:90px;border-radius:50%;background:#ffc72e;color:#1d2b53;display:grid;place-items:center">{TEL.format(50)}</div><div style="left:172px;top:24px;font-weight:600;font-size:29px;white-space:nowrap">Ev satışı için arayın<br><b style="font:800 56px/1.05 lexend;letter-spacing:-1px">0 536 321 29 96</b></div><div style="right:48px;top:40px;text-align:right;font-weight:600;font-size:24px;white-space:nowrap"><b style="font-size:33px;font-weight:800;display:block">Anıl Yalçın</b>Century 21 Nokta</div></div>''')
# 2 ALIŞ: turkuaz zemin, eğimli büyük aile fotoğrafı, kontrol listesi
h2=sayfa(f'''body{{background:linear-gradient(170deg,#19c7c1 0%,#0a9fb0 60%,#06798f 100%);color:#fff;font-family:outfit}}{YR}
h1{{left:56px;top:212px;font:800 88px/1.0 sora;letter-spacing:-3px}}
.e{{left:56px;top:132px;color:#06424f;background:#fff;font:800 28px outfit;padding:13px 24px;border-radius:999px}}
.f{{left:0;top:420px;width:1080px;height:436px;background:url(file://{D}/foto/b8292832.jpg) center 30%/cover;clip-path:polygon(0 9%,100% 0,100% 91%,0 100%)}}
.k{{left:56px;font-size:35px;font-weight:600;padding-left:62px;white-space:nowrap}}.k i{{position:absolute;left:0;top:-1px;width:44px;height:44px;border-radius:12px;background:#ffef5e;color:#06424f;display:grid;place-items:center}}''',
f'''<img src="file://{V}/c21-beyaz.svg" style="left:56px;top:60px;height:42px">{yirmi("right:44px;top:44px;background:#ffef5e;color:#06424f")}<div class="e">GAYRİMENKUL DANIŞMANI · EV ALIMI</div>
<h1>Beğendiğiniz evi<br>güvenle alın.</h1><div class="f"></div>
<div style="left:56px;top:868px;font:800 37px sora;letter-spacing:-.500px;color:#ffef5e">Kapora vermeden önce birlikte bakalım</div>
<div class="k" style="top:934px"><i>{OK}</i>Tapuda ipotek ya da haciz var mı?</div><div class="k" style="top:994px"><i>{OK}</i>Binanın iskânı alınmış mı?</div><div class="k" style="top:1054px"><i>{OK}</i>Aidat borcu kalmış mı?</div>
<div style="left:40px;bottom:40px;width:1000px;height:164px;border-radius:44px;background:#fff;color:#06424f"><div style="left:26px;top:-6px;width:176px;height:176px;border-radius:50%;border:8px solid #ffef5e;background:url(file://{V}/anil.jpg) center 16%/cover"></div>
<div style="left:228px;top:27px;font-size:28px;font-weight:600;white-space:nowrap">Ev almak için arayın<br><b style="font:800 58px/1.1 sora;letter-spacing:-2px">0 536 321 29 96</b></div><div style="right:38px;top:47px;text-align:right;font-size:22px;font-weight:600;white-space:nowrap"><b style="display:block;font-size:30px;font-weight:800">Anıl Yalçın</b>Century 21 Nokta</div></div>''')
# 3 SORU: mor-lila zemin, solda büyük Anıl, sağda ev sahiplerinin soruları
h3=sayfa(f'''body{{background:radial-gradient(120% 90% at 25% 60%,#a98bff 0%,#6f45f0 50%,#4a21c4 100%);color:#fff;font-family:lexend}}{YR}
h1{{left:56px;top:206px;font:800 80px/1.03 outfit;letter-spacing:-2px}}
.e{{left:56px;top:130px;background:#c8ff4d;color:#2a0f7a;font:800 27px lexend;padding:13px 22px;border-radius:14px}}
.b{{background:#fff;color:#2a0f7a;font:800 36px/1.18 outfit;padding:24px 30px;border-radius:34px 34px 34px 6px;box-shadow:0 16px 34px rgba(32,8,96,.32);white-space:nowrap}}
.f{{right:0;top:0;width:1080px;height:1350px;background:url(file://{D}/foto/b7641859.jpg) center/cover;opacity:.16;mix-blend-mode:luminosity}}''',
f'''<div class="f"></div><img src="file://{V}/c21-beyaz.svg" style="left:56px;top:58px;height:42px">{yirmi("right:44px;top:44px;background:#c8ff4d;color:#2a0f7a")}<div class="e">GAYRİMENKUL DANIŞMANI · EV ALIM SATIMI</div>
<h1>Evle ilgili sorunuzu<br>doğrudan bana sorun.</h1><img src="file://{V}/anil_kesik.png" style="left:-86px;bottom:158px;height:800px">
<div class="b" style="left:520px;top:470px">Evimin değeri ne kadar?</div><div class="b" style="left:560px;top:620px">Satarken ne kadar<br>masraf çıkar?</div><div class="b" style="left:520px;top:810px">Bütçeme uygun<br>ev var mı?</div>
<div style="left:572px;top:1010px;font:600 33px/1.3 lexend;width:450px">Hepsini telefonda<br>anlatayım.</div>
<div style="left:0;bottom:0;width:1080px;height:176px;background:#c8ff4d;color:#2a0f7a"><div style="left:56px;top:41px;width:94px;height:94px;border-radius:50%;background:#2a0f7a;color:#c8ff4d;display:grid;place-items:center">{TEL.format(52)}</div><div style="left:178px;top:33px;font-size:29px;font-weight:600;white-space:nowrap">Bilgi almak için arayın<br><b style="font:800 60px/1.08 outfit;letter-spacing:-1px">0 536 321 29 96</b></div><div style="right:48px;top:54px;text-align:right;font-size:23px;font-weight:600;white-space:nowrap"><b style="display:block;font-size:32px;font-weight:800">Anıl Yalçın</b>Century 21 Nokta</div></div>''')
for n,h in(('1-satis',h1),('2-alis',h2),('3-soru',h3)): open(f'{D}/html/{n}.html','w').write(h)
