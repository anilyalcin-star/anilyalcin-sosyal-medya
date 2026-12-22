# Branda metinlerini şablona yerleştirir: branda-altin.html / branda-antrasit.html -> <ad>-altin.html, <ad>-antrasit.html
import re
Y={
 'atasozu':dict(b='“Ev alma,<br><em>komşu al”</em>',boy=190,v='Satarken de komşunuza danışın.',m='Evinizi gezerim, benzer evlerin fiyatını önünüze koyarım,<br>güvenle karar verirsiniz. Değerleme benden, ücretsiz.'),
 'soru':dict(b='“Bizim ev<br><em>ne kadar eder?”</em>',boy=149,v='Sorun, söyleyeyim. Komşuyuz.',m='Evinizi gezer, benzer evlerin fiyatını tek tek gösteririm.<br>Rakam havada kalmaz, güveniniz boşa çıkmaz. Üstelik ücretsiz.'),
 'cay':dict(b='Önce çay,<br><em>sonra fiyat.</em>',boy=183,v='Komşulukta güven böyle başlar.',m='Oturur tanışırız, evinizi gezerim, benzer evlerin fiyatını gösteririm.<br>Acele yok, söz de rakam da açık. Değerleme ücretsiz.')}
Y['rahat']=dict(b='Evinizi<br>komşunuz satsın,<br><em>içiniz rahat olsun.</em>',boy=131,ust=92,v='Güvenle arayın, değerleme ücretsiz.',m='')
for ad,y in Y.items():
    for r in('altin','antrasit'):
        s=open(f'branda-{r}.html').read()
        def d(p,b,n=1):
            global s; s,k=re.subn(p,lambda _:b,s,flags=re.S); assert k==n,(p,k)
        d(r'<div class="a mesaj">.*?</div>',f'<div class="a mesaj">{y["b"]}</div>'); d(r'<div class="a is">.*?</div>',f'<div class="a is">{y["v"]}</div>'); d(r'<div class="a is2">.*?</div>',f'<div class="a is2">{y["m"]}</div>')
        d(r'<b>Anıl Yalçın</b><span>.*?</span>','<b>Anıl Yalçın</b><span>Mahallenizin gayrimenkul danışmanı</span><span class="k2">Ev satış, alım ve kiralama</span>')
        d(r'<div class="a yetki">.*?</div>','<div class="a yuz">Satılık portföylerde<br>%20 kazanç paylaşımı</div>\n<div class="a yetki">Ticaret Yetki Belge No: 3408544</div>')
        d(r'\.mesaj\{[^}]*\}',f'.mesaj{{left:1340mm;top:{y.get("ust",78 if y["boy"]>160 else 118)}mm;font-size:{y["boy"]}mm;line-height:.96;font-weight:800;letter-spacing:-.028em;white-space:nowrap;text-indent:{-0.42 if "“" in y["b"] else 0}em}}')
        d(r'\.is\{[^}]*\}','.is{left:1352mm;top:468mm;font-size:64mm;line-height:1.1;font-weight:800;white-space:nowrap}')
        d(r'\.is2\{[^}]*\}','.is2{left:1352mm;top:554mm;font-size:34.5mm;line-height:1.32;font-weight:600;color:var(--y);white-space:nowrap}')
        d(r'\.yetki\{[^}]*\}','.yuz{left:2010mm;top:860mm;font-size:33mm;line-height:1.12;font-weight:700;color:var(--w);white-space:nowrap}\n.yetki{right:92mm;width:400mm;top:419mm;text-align:center;font-size:21mm;line-height:1.2;font-weight:600;color:var(--m);white-space:nowrap}\n.plaka .k2{margin-top:7mm;color:#fff}')
        d(r'\.plaka\{left:80mm;bottom:80mm','.plaka{left:80mm;bottom:70mm')
        if not y['m']: s=s.replace('top:468mm;font-size:64mm','top:546mm;font-size:59mm')
        open(f'{ad}-{r}.html','w').write(s)
