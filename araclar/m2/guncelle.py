# Kullanım: python3 guncelle.py piyasa.json  -> sablon.html içindeki veriyi yeniler
# piyasa.json: python3 piyasa.py piyasa.json (emlakjet/Endeksa mahalle ortalamaları)
# sah.json: BETAM sahibindex aylık İstanbul satılık/kiralık m² ortancası (s,k) ve aynı ayın Endeksa İstanbul değeri (eS,eK)
# model.json: python3 model.py ... (özellik katsayıları + mahalle düzeltmesi; Endeksa brüt ortalamasını net m² fiyatına çevirir; ağaçlar)
import json,sys,re,collections,os,math,datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(sys.argv[1]));MOD=json.load(open('model.json'));ILCE=json.load(open('ilce.json'));SAH=json.load(open('sah.json'))
iad=lambda s:ILCE.get(s.replace('istanbul-',''),s)
L=open('sablon.html').read().split('\n')
i=next(n for n,l in enumerate(L) if l.startswith('const D='))
old=json.loads(L[i][L[i].index('=')+1:L[i].rindex(';')])
def net(v,tur,ilce,slug=None):  # Endeksa brüt m² ortalaması -> gerçek ilanlara göre net m² ortalaması
    if not v: return None
    m=MOD[tur]; return round(v*math.exp(m['b0']+m['ilce'].get(ilce,0)+(m['mah'].get(slug,[0])[0] if slug else 0)))
nil=lambda tur,slug:MOD[tur]['mah'].get(slug,[0,0])[1]
yer=lambda *s:next((MOD['yer'][k] for k in s if k in MOD['yer']),[0,0])  # ağaçların kullandığı mahalle yeri
tav=lambda *s:[next(MOD[t]['tavan'][k] for k in(*s,'istanbul') if k in MOD[t]['tavan']) for t in('satilik','kiralik')]  # en pahalı %5 sınırı
d={}
for r in P['mahalle']:
    s,k=r['satilik'],r['kiralik']
    if not s.get('m2') and not k.get('m2'): continue
    d.setdefault(iad(r['ilce']),[]).append([r['ad'],net(s['m2'],'satilik',r['ilce'],r['slug']),net(k['m2'],'kiralik',r['ilce'],r['slug']),s['degisim'],k['degisim'],s['gun'],nil('satilik',r['slug']),nil('kiralik',r['slug']),*yer(r['slug'],r['ilce']),*tav(r['slug'],r['ilce'])])
for v in d.values(): v.sort(key=lambda x:x[0])
il={iad(sl):[net(v['satilik'].get('m2'),'satilik',sl),net(v.get('kiralik',{}).get('m2'),'kiralik',sl),*yer(sl),*tav(sl)] for sl,v in P['ilce'].items()}
nm=sum(len(v) for v in d.values()); no=sum(len(v) for v in old['m'].values())
if nm<0.9*no: sys.exit(f'HATA: mahalle sayısı düştü ({nm} < {no}); yayınlanmadı')
don=collections.Counter(r['satilik'].get('donem') for r in P['mahalle'] if r['satilik'].get('donem')).most_common(1)[0][0]
G=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3)))  # ilanların toplandığı gün, sayfada görünür
D={'m':d,'i':il,'mod':{t:{'sd':m['sd'],'n':m['n'],'c':m['c'],'yas':m['yas'],'g':MOD['girdi'][t],'dm':m['dm'],'a':m['agac']} for t,m in MOD.items() if t in('satilik','kiralik')},'donem':don,'sah':SAH,'gun':f"{G.day} {'Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()[G.month-1]} {G.year}"}
L[i]='const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
open('sablon.html','w').write('\n'.join(L))
print(f'tamam: {nm} mahalle, dönem {don}, sahibinden {SAH["donem"]}')
