# Toplanan ilanları (ham.json) okur, bozuk kayıtları eler ve aynı evin farklı emlakçılardaki ilanlarını tek ev yapar.
# Kullananlar: hazirla.py (emsal sayfası) ve ../m2/model.py (m² hesaplayıcı).
import json,re,math,collections
TR=str.maketrans('ıİğĞüÜşŞöÖçÇâî','iigguussooccai'); sade=lambda s:(s or '').translate(TR).lower()
YAS=['0 (Oturuma Hazır)','0 (Yapım Aşamasında)','1','2','3','4','5','6-10','11-15','16-20','21-25','26-30','31 Ve Üzeri','21 Ve Üzeri']
def oku(dosyalar):
    H={}
    for f in dosyalar:
        for d in json.load(open(f)): H[d['id']]=d
    return list(H.values())
def sayi(s): m=re.match(r'(-?\d+)',s or ''); return m.group(1) if m else sade(s)[:6]
def uzak(a,b): return math.hypot((a['c'][1]-b['c'][1])*84100,(a['c'][0]-b['c'][0])*111200)
def parsel(d):
    a,p=d.get('ada') or '',d.get('par') or ''
    return a+'/'+p if re.fullmatch(r'[1-9]\d{1,5}',a) and re.fullmatch(r'[1-9]\d{0,4}',p) else None
def ayni(a,b):  # aynı mahalle ve odadaki iki ilan aynı ev mi
    if sayi(a.get('bkat'))!=sayi(b.get('bkat')): return False
    fp=abs(a['fiyat']/b['fiyat']-1); fn=abs(a['net']/b['net']-1); fb=abs(a['brut']/b['brut']-1)
    if a['_p'] and b['_p']: return a['_p']==b['_p'] and fp<.12 and fn<.15
    return a.get('ksay')==b.get('ksay') and fp<=.03 and (fn<=.12 or fb<=.05) and uzak(a,b)<1000
def kat(s,top):
    s=(s or '').lower().replace('i̇','i')
    if any(k in s for k in['bahçe','zemin','düz giriş','kot','bodrum','villa katı']): return 'zemin'
    if 'giriş' in s: return 'giris'
    if 'çatı' in s or 'teras' in s: return 'ust'
    m=re.match(r'(\d+)',s)
    try:
        if m and int(m.group(1))>=int(top): return 'ust'
    except(TypeError,ValueError): pass
    return 'ara'
def dubleks(d): return bool(re.search(r'du[bp]le[kx]|triple[kx]|teras kat|cati kat',sade((d.get('baslik') or '')+' '+(d.get('bkat') or ''))))
def tekil(L):  # ev grupları: her grup aynı evin ilanları
    g=collections.defaultdict(list); out=[]
    for d in L: d['_p']=parsel(d); g[(d['tur'],d['mah'],d['oda'])].append(d)
    for v in g.values():
        gr=[]
        for d in v:
            e=[x for x in gr if any(ayni(d,z) for z in x)]; gr=[x for x in gr if x not in e]+[[d]+[z for x in e for z in x]]
        out+=gr
    return out
