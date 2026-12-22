# Kullanım: python3 model.py piyasa.json cikti.json ilanlar1.json [ilanlar2.json ...] [--ozellik ozellik.json]
# Gerçek emlakjet ilanlarından: (1) özellik katsayıları, (2) mahalle/ilçe düzeltmesi
# (Endeksa ortalaması BRÜT m²'dir; düzeltme onu o mahalledeki gerçek ilanların NET m² fiyatına çevirir).
# Az ilanı olan mahallede düzeltme ilçeye, ilçede İstanbul'a doğru küçültülür (shrinkage).
import json,re,math,sys,collections,numpy as np
a=sys.argv[1:]; OZ={}
if '--ozellik' in a: i=a.index('--ozellik'); OZ=json.load(open(a[i+1])); del a[i:i+2]
P=json.load(open(a[0])); CIK=a[1]; D={}
for f in a[2:]:
    j=json.load(open(f)); 
    for d in (j['yeni'] if isinstance(j,dict) else j): D[d['url']]=d
# Aynı evin farklı emlakçılardaki ilanları tek ev sayılır (en düşük fiyatlısı alınır): aynı mahalle ve oda, aynı kat,
# parsel biliniyorsa aynı parsel (fiyat farkı %12'den az), bilinmiyorsa aynı bina kat sayısı, fiyat farkı en çok %3, m² yakın.
def sayi(s):
    m=re.match(r'(\d+)',s or ''); return m.group(1) if m else (s or '').lower()[:6]
def ayni(a,b):
    if not(a.get('fiyat') and b.get('fiyat') and a.get('net') and b.get('net')) or sayi(a.get('Bulunduğu Kat'))!=sayi(b.get('Bulunduğu Kat')): return False
    fp=abs(a['fiyat']/b['fiyat']-1); fn=abs(a['net']/b['net']-1); fb=abs((a.get('brut') or a['net'])/(b.get('brut') or b['net'])-1)
    if a.get('Parsel') and b.get('Parsel'): return (a.get('Ada'),a['Parsel'])==(b.get('Ada'),b['Parsel']) and fp<.12 and fn<.15
    return a.get('Kat Sayısı')==b.get('Kat Sayısı') and fp<=.03 and (fn<=.12 or fb<=.05)
def tekil(L):
    g=collections.defaultdict(list); out=[]
    for d in L: g[(d['tur'],d.get('mahalle'),d.get('Oda Sayısı'))].append(d)
    for v in g.values():
        gr=[]
        for d in v:
            e=[x for x in gr if any(ayni(d,z) for z in x)]
            gr=[x for x in gr if x not in e]+[[d]+[z for x in e for z in x]]
        out+=[min(x,key=lambda z:z.get('fiyat') or 9e12) for x in gr]
    return out
n0=len(D); D={d['url']:d for d in tekil(list(D.values()))}; print('ilan',n0,'-> farklı ev',len(D))
# Bina yaşı düz çizgi değil: ilan aralıklarının ortası alınır, aradaki yaşlar doğrusal tamamlanır, 28'den sonra düz
ORTA={'6-10':8,'11-15':13,'16-20':18,'21-25':23,'26-30':28,'31 Ve Üzeri':28,'21 Ve Üzeri':28}; YK=[0,3,8,13,18,23,28]
def dubleks(d): return bool(re.search(r'du[bp]le[kx]|triple[kx]|teras kat|cati kat',(d['url'].split('/ilan/')[-1].replace('-',' ')+' '+(d.get('Bulunduğu Kat') or '')).lower().translate(str.maketrans('çğıöşü','cgiosu'))))
MAHSINIR=.22  # mahalle düzeltmesi en çok ±%25 (testte doğruluğu bozmuyor, sıçramayı önlüyor)
mah={r['slug']:r for r in P['mahalle']}
def kat(s,top):
    s=(s or '').lower()
    if any(k in s for k in ['bahçe','zemin','düz giriş','kot','bodrum','villa katı']): return 'zemin'
    if 'giriş' in s: return 'giris'
    if 'çatı' in s or 'teras' in s: return 'ust'
    m=re.match(r'(\d+)',s)
    try:
        if m and int(m.group(1))>=int(top): return 'ust'
    except (TypeError,ValueError): pass
    return 'ara'
YN=[f'y{k}' for k in YK[1:]]
N0=['ln_m2','oda','banyo','k_zemin','k_giris','k_ust','site','asansor','i_merkezi','i_yerden','i_soba','dubleks']+YN
EK={'satilik':['rayli','e5','deniz','havuz'],'kiralik':['esyali','rayli','havuz']}
def satir(d,tur):
    r=mah.get(d.get('mahalle')); f=d.get('f')
    if f is None: f=(OZ.get(d['url']) or {}).get('f')
    if d['tur']!=tur or not r or not r[tur].get('m2') or not d.get('fiyat') or not d.get('net') or f is None: return
    b=r[tur]['m2']; ym=d.get('Bina Yaşı') or ''; y=re.match(r'(\d+)',ym); o=re.match(r'(\d+)',d.get('Oda Sayısı') or '')
    if not y or not o or not 25<=d['net']<=500: return
    if d.get('brut') and not .5*d['brut']<=d['net']<=d['brut']: return
    up=d['fiyat']/d['net']
    if not .3*b<up<5*b: return
    try: ban=int(d['Banyo Sayısı'])
    except (TypeError,ValueError): ban=1
    k=kat(d['Bulunduğu Kat'],d['Kat Sayısı']); isi=d.get('Isıtma Tipi') or ''; f=set(f)
    x=dict(ln_m2=math.log(d['net']),oda=int(o.group(1)),banyo=min(ban,5),k_zemin=k=='zemin',k_giris=k=='giris',k_ust=k=='ust',
      site=d['Site İçerisinde']=='Evet',asansor=d['Asansör']=='Var',i_merkezi=isi.startswith('Merkezi'),i_yerden=isi=='Yerden Isıtma',i_soba=isi in('Sobalı','Doğalgaz Sobalı','Isıtma Yok'),
      rayli=bool(f&{'Metro','Marmaray','Tramvay'}),e5='E-5' in f,deniz=bool(f&{'Deniz Manzaralı','Boğaz Manzaralı'}),havuz='Kapalı Havuz' in f,
      esyali=(d.get('Eşya Durumu') or '').startswith('Eşyalı'))
    x['dubleks']=dubleks(d); yas=min(ORTA.get(ym,int(y.group(1))),YK[-1]); x.update({n:np.interp(yas,YK,[q==k for q in YK]) for n,k in zip(YN,YK[1:])})
    return [float(x[n]) for n in N0+EK[tur]],math.log(up/b),r['ilce'],r['slug']
def grup(res,g):
    d=collections.defaultdict(list)
    for v,k in zip(res,g): d[k].append(v)
    return d
def tau2(d,s2):  # gruplar arası gerçek değişkenlik
    v=[(np.mean(x),len(x)) for x in d.values() if len(x)>=4]
    if len(v)<5: return .002
    return max(.0005,np.var([m for m,_ in v])-np.mean([s2/n for _,n in v]))
def kur(A,Y,I,M,duz=True):
    mu=A.mean(0); X=np.c_[np.ones(len(A)),A-mu]; ui={};um={}; off=np.zeros(len(Y)); keep=np.ones(len(Y),bool)
    for it in range(8):
        bb=np.linalg.lstsq(X[keep],(Y-off)[keep],rcond=None)[0]; r=Y-X@bb; sd=(r-off)[keep].std(); keep=np.abs(r-off)<2.5*sd
        if duz:
            s2=sd**2; k=np.where(keep)[0]
            gi=grup(r[k]-[um.get(M[j],0) for j in k],I[k]); t=tau2(gi,s2); ui={g:np.sum(v)/(len(v)+s2/t) for g,v in gi.items()}
            gm=grup(r[k]-[ui.get(I[j],0) for j in k],M[k]); t=tau2(gm,s2); um={g:float(np.clip(np.sum(v)/(len(v)+s2/t),-MAHSINIR,MAHSINIR)) for g,v in gm.items()}
            off=np.array([ui.get(i,0)+um.get(m,0) for i,m in zip(I,M)])
    return dict(bb=bb,mu=mu,ui=ui,um=um,sd=sd,keep=keep)
def tah(m,A,I,M): return m['bb'][0]+(A-m['mu'])@m['bb'][1:]+np.array([m['ui'].get(i,0)+m['um'].get(k,0) for i,k in zip(I,M)])
def olc(e): return f"medyan hata %{100*np.median(np.abs(np.exp(e)-1)):.1f}, ±%15 içinde %{100*np.mean(np.abs(np.exp(e)-1)<.15):.0f}, sapma %{100*(np.exp(np.median(e))-1):+.1f}"
out={}
for tur in ('satilik','kiralik'):
    R=[z for z in (satir(d,tur) for d in D.values()) if z]
    A=np.array([z[0] for z in R]);Y=np.array([z[1] for z in R]);I=np.array([z[2] for z in R]);M=np.array([z[3] for z in R]); nm=N0+EK[tur]
    fold=np.random.default_rng(1).integers(0,5,len(Y)); e={True:np.zeros(len(Y)),False:np.zeros(len(Y))}
    for f in range(5):
        for dz in e: m=kur(A[fold!=f],Y[fold!=f],I[fold!=f],M[fold!=f],dz); e[dz][fold==f]=tah(m,A[fold==f],I[fold==f],M[fold==f])-Y[fold==f]
    m=kur(A,Y,I,M); k=m['keep']; X=np.c_[np.ones(k.sum()),A[k]-m['mu']]; se=np.sqrt(np.diag(m['sd']**2*np.linalg.pinv(X.T@X)))
    print(f"== {tur} ilan {len(Y)} (kullanılan {k.sum()}), sd {m['sd']:.3f}, sabit {m['bb'][0]:.4f}\n  düzeltmesiz: {olc(e[False])}\n  düzeltmeli : {olc(e[True])}")
    for n,b,s in zip(nm,m['bb'][1:],se[1:]): print(f"  {n:10s} {100*(math.exp(b)-1):+6.1f}%  t={b/s:+.1f}")
    nM=collections.Counter(M[k]); print('  mahalle',len(m['um']),{i.replace('istanbul-',''):round(100*(math.exp(v)-1)) for i,v in sorted(m['ui'].items(),key=lambda z:z[1])})
    out[tur]={'n':int(k.sum()),'sd':round(float(m['sd']),4),'b0':round(float(m['bb'][0]),4),'c':{n:[round(float(b),5),round(float(u),4)] for n,b,u in zip(nm,m['bb'][1:],m['mu']) if n not in YN},
      'yas':{'k':YK,'v':[0]+[round(float(b),4) for n,b in zip(nm,m['bb'][1:]) if n in YN],'ort':round(float(sum(b*u for n,b,u in zip(nm,m['bb'][1:],m['mu']) if n in YN)),4)},
      'ilce':{i:round(float(v),4) for i,v in m['ui'].items()},'mah':{s:[round(float(v),4),nM[s]] for s,v in m['um'].items()}}
json.dump(out,open(CIK,'w'),ensure_ascii=False)
