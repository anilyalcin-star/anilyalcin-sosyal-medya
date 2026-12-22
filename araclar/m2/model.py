# m² hesaplayıcının modelini gerçek emlakjet ilanlarından kurar.
# Kullanım: python3 model.py piyasa.json model.json ham.json     (ham.json: ../emsal/topla.py; pip install numpy lightgbm)
# 1) Doğrusal kısım: özellik katsayıları + ilçe/mahalle düzeltmesi. Endeksa ortalaması BRÜT m²'dir; düzeltme onu NET m² fiyatına çevirir.
#    Az ilanı olan mahallede düzeltme ilçeye, ilçede İstanbul'a doğru küçültülür (shrinkage).
# 2) Ağaçlar (LightGBM): aynı özelliğin (büyüklük, yaş, site...) her semtte farklı etkisini öğrenir. Yön kuralları vardır (YON):
#    ev büyüyünce toplam fiyat, oda/banyo/site/asansör/manzara eklenince m² fiyatı düşmez; bina yaşlanınca ya da zemin katta artmaz.
# 3) Gerçekçi olmayan ucuz ilanlar (beklenenin %60'ından ucuz) kullanılmaz: 3-7 yıllık kiraya denk geliyorlar (normali 11-18 yıl),
#    çoğu Beylikdüzü ve Esenyurt'ta. Büyüklük dışı etkilerin toplamı, mahalledeki gerçek ilanların en pahalı %5'inin sınırını (TAVAN) geçmez.
# Test: ev, 110 m'lik karesindeki bütün ilanlarla birlikte saklanıp tahmin edilir (binasında hiç ilan görülmemiş ev gibi).
import json,re,math,sys,os,collections,zlib
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')  # işler ayrı süreçlerde koşar; yoksa birbirini yavaşlatır
import numpy as np,lightgbm as lgb
from multiprocessing import Pool
BURA=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(BURA,'../emsal'))
from ev import oku,tekil,kat,dubleks
# Bina yaşı düz çizgi değil: ilan aralıklarının ortası alınır, aradaki yaşlar doğrusal tamamlanır, 28'den sonra düz
ORTA={'0 (Oturuma Hazır)':0,'0 (Yapım Aşamasında)':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6-10':8,'11-15':13,'16-20':18,'21-25':23,'26-30':28,'31 Ve Üzeri':28,'21 Ve Üzeri':28}
YK=[0,3,8,13,18,23,28]; YN=[f'y{k}' for k in YK[1:]]
N0=['ln_m2','oda','banyo','k_zemin','k_giris','k_ust','site','asansor','i_merkezi','i_yerden','i_soba','dubleks']+YN
EK={'satilik':['rayli','e5','deniz','havuz'],'kiralik':['esyali','rayli','havuz']}
BUY=('ln_m2','oda','banyo'); UST=math.log(1.2); MAHSINIR=.22; YEM=math.log(.6); TAVAN=.95  # doğrusal kısımda büyüklük dışı toplam en çok +%20, mahalle düzeltmesi en çok ±%25
YER=['lat','lng','lr']  # mahallenin yeri (41/29'dan binde derece) ve net m² ortalamasının logaritması
GIR={t:['net','oda','banyo','k_zemin','k_giris','k_ust','site','asansor','i_merkezi','i_yerden','i_soba','deniz','havuz','rayli','e5','yas']+(['esyali'] if t=='kiralik' else [])+YER for t in EK}
YON=dict(net=1,oda=1,banyo=1,k_zemin=-1,k_giris=-1,site=1,asansor=1,i_merkezi=1,i_yerden=1,i_soba=-1,deniz=1,havuz=1,rayli=1,e5=-1,esyali=1,yas=-1)
DM=.35; AGAC={'satilik':(31,150,40),'kiralik':(8,80,60)}  # yaprak, ağaç, yaprakta en az ev (kiralıkta ilan az, küçük model yetiyor). DM: ağaçlar büyüklük eğiminin bu kadarını kendileri öğrenir (artan olarak), böylece toplam fiyat büyüklükle hep artar
def evler(P,ham):
    B={r['slug']:r for r in P['mahalle']}; say=collections.Counter(); L=[]
    for d in ham:
        b=((B.get(d['mah']) or {}).get(d['tur']) or {}).get('m2'); o=re.match(r'(\d+)',d.get('oda') or '')
        if not b: say['mahalle ortalaması yok']+=1; continue
        if d.get('tapu') in('Hisseli Tapu','Arsa Tapulu') and d['tur']=='satilik': say['hisseli/arsa tapulu']+=1; continue  # emsalinden %8-10 ucuz
        if not d['c'] or not d['net'] or not d['brut'] or d.get('yas') not in ORTA or not 25<=d['net']<=500 or not .5*d['brut']<=d['net']<=d['brut'] or not .3*b<d['fiyat']/d['net']<5*b: say['bozuk']+=1; continue
        d['b']=b; d['on']=int(o.group(1)) if o else 1; L.append(d)
    R={t:[] for t in EK}
    for v in tekil(L):
        d=min(v,key=lambda z:(z['fiyat'],z['yayin'])); f=set(d['oz']); isi=d.get('isi') or ''; k=kat(d.get('bkat'),d.get('ksay')); m=re.match(r'\d+',d.get('ban') or '')
        x=dict(ln_m2=math.log(d['net']),net=d['net'],oda=d['on'],banyo=min(5,int(m.group()) if m else 1),k_zemin=k=='zemin',k_giris=k=='giris',k_ust=k=='ust',site=d.get('site')=='Evet',asansor=d.get('as')=='Var',
          i_merkezi=isi.startswith('Merkezi'),i_yerden=isi=='Yerden Isıtma',i_soba=isi in('Sobalı','Doğalgaz Sobalı','Isıtma Yok'),dubleks=dubleks(d),rayli=bool(f&{'Metro','Marmaray','Tramvay'}),e5='E-5' in f,
          deniz=bool(f&{'Deniz Manzaralı','Boğaz Manzaralı'}),havuz='Kapalı Havuz' in f,esyali=(d.get('esya') or '').startswith('Eşyalı'),yas=ORTA[d['yas']])
        x.update({n:np.interp(x['yas'],YK,[q==int(n[1:]) for q in YK]) for n in YN}); kr=f"{round(d['c'][0]/.001)},{round(d['c'][1]/.0013)}"
        R[d['tur']].append(dict(x=x,b=math.log(d['b']),y=math.log(d['fiyat']/d['net']),ilce=d['ilce'],mah=d['mah'],c=d['c'],kare=kr))
    print('ilan',len(ham),dict(say),'-> ev',{t:len(v) for t,v in R.items()}); return R
def merkez(R):  # mahallenin (ilanı yoksa ilçenin) ilanlarının orta noktası
    g=collections.defaultdict(list)
    for v in R.values():
        for r in v: g[r['mah']].append(r['c']); g[r['ilce']].append(r['c'])
    return {k:[round((np.median([c[0] for c in v])-41)*1000),round((np.median([c[1] for c in v])-29)*1000)] for k,v in g.items()}
def matris(R,ad): return np.array([[float(r['x'][n]) for n in ad] for r in R])
def grup(res,g):
    d=collections.defaultdict(list)
    for v,k in zip(res,g): d[k].append(v)
    return d
def tau2(d,s2):  # gruplar arası gerçek değişkenlik
    v=[(np.mean(x),len(x)) for x in d.values() if len(x)>=4]
    if len(v)<5: return .002
    return max(.0005,np.var([m for m,_ in v])-np.mean([s2/n for _,n in v]))
def kur(R,ad):
    A=matris(R,ad); Y=np.array([r['y']-r['b'] for r in R]); I=np.array([r['ilce'] for r in R]); M=np.array([r['mah'] for r in R])
    mu=A.mean(0); X=np.c_[np.ones(len(A)),A-mu]; ui={};um={}; off=np.zeros(len(Y)); keep=np.ones(len(Y),bool)
    for it in range(8):
        bb=np.linalg.lstsq(X[keep],(Y-off)[keep],rcond=None)[0]; r=Y-X@bb; sd=(r-off)[keep].std(); keep=np.abs(r-off)<2.5*sd; s2=sd**2; k=np.where(keep)[0]
        gi=grup(r[k]-[um.get(M[j],0) for j in k],I[k]); t=tau2(gi,s2); ui={g:np.sum(v)/(len(v)+s2/t) for g,v in gi.items()}
        gm=grup(r[k]-[ui.get(I[j],0) for j in k],M[k]); t=tau2(gm,s2); um={g:float(np.clip(np.sum(v)/(len(v)+s2/t),-MAHSINIR,MAHSINIR)) for g,v in gm.items()}
        off=np.array([ui.get(i,0)+um.get(m,0) for i,m in zip(I,M)])
    se=np.sqrt(np.diag(s2*np.linalg.pinv(X[keep].T@X[keep]))); nM=collections.Counter(M); yc=[float(b) for n,b in zip(ad,bb[1:]) if n in YN]
    return {'n':len(R),'b0':round(float(bb[0]),4),'c':{n:[round(float(b),5),round(float(u),4)] for n,b,u in zip(ad,bb[1:],mu) if n not in YN},'yas':{'k':YK,'v':[0]+[round(b,4) for b in yc],'ort':round(float(sum(b*mu[ad.index(n)] for n,b in zip(YN,yc))),4)},
      'ilce':{i:round(float(v),4) for i,v in ui.items()},'mah':{s:[round(v,4),nM[s]] for s,v in um.items()}},dict(zip(ad,bb[1:]/se[1:]))
def boy(m,R): return (matris(R,BUY)-[m['c'][k][1] for k in BUY])@[m['c'][k][0] for k in BUY]  # büyüklük, oda, banyo etkisi
def dogrusal(m,R):  # sayfadaki hesabın doğrusal kısmı (dubleks sorulmadığı için 0) -> (mahalle ortalaması, özellikler)
    ad=[k for k in m['c'] if k!='dubleks']; X=matris(R,ad); C=np.array([m['c'][k] for k in ad]); E=(X-C[:,1])*C[:,0]; d=m['c'].get('dubleks',[0,0]); y=np.interp([r['x']['yas'] for r in R],YK,m['yas']['v'])-m['yas']['ort']-d[0]*d[1]
    oz=E[:,[i for i,k in enumerate(ad) if k not in BUY]].sum(1)+y; return np.array([r['b']+m['b0']+m['ilce'].get(r['ilce'],0)+m['mah'].get(r['mah'],[0])[0] for r in R]),E.sum(1)+y+np.minimum(0,UST-oz)
def gercek(R,ad):  # gerçekçi olmayan ucuz ilanlar False
    y=np.array([r['y'] for r in R]); t=np.ones(len(R),bool)
    for _ in range(3): t=y-sum(dogrusal(kur([r for r,q in zip(R,t) if q],ad)[0],R))>YEM
    return t
def tavanlar(m,R):  # ilanların mahalle ortalamasından sapmasının en üst %5 sınırı; az ilanı olan yerde ilçeye, ilçede İstanbul'a yaklaştırılır
    e=np.array([r['y'] for r in R])-dogrusal(m,R)[0]-boy(m,R); o={'istanbul':float(np.quantile(e,TAVAN))}
    for ad,ust in(('ilce',lambda k:'istanbul'),('mah',{r['mah']:r['ilce'] for r in R}.get)):
        for k,v in grup(e,[r[ad] for r in R]).items(): o[k]=float((np.quantile(v,TAVAN)*len(v)+o[ust(k)]*30)/(len(v)+30))
    return {k:round(v,3) for k,v in o.items()}
def tavan(m,r): return next(m['tavan'][k] for k in(r['mah'],r['ilce'],'istanbul') if k in m['tavan'])
def girdi(R,tur,lr,yer): Z=matris(R,GIR[tur][:-3]); K=np.array([yer.get(r['mah']) or yer.get(r['ilce']) or [0,0] for r in R]); return np.c_[Z,K,np.round(lr,3)]
def dal(a):  # LightGBM ağacı -> iç içe liste: [girdi no, eşik, <= dalı, > dalı]; yaprak = on binde birlik tam sayı
    if 'split_feature' not in a: return round(a['leaf_value']*1e4)
    return [a['split_feature'],round(a['threshold'],4),dal(a['left_child']),dal(a['right_child'])]
def yurut(a,Z,ix,out):
    if not isinstance(a,list): out[ix]+=a/1e4; return
    s=Z[ix,a[0]]<=a[1]; yurut(a[2],Z,ix[s],out); yurut(a[3],Z,ix[~s],out)
def hesap(m,R,tur,yer):  # model.json'dan ln(net m² fiyatı): sayfayla aynı
    lr,s=dogrusal(m,R)
    if not m.get('agac'): return lr+s
    Z=girdi(R,tur,lr,yer); t=np.zeros(len(R)); ix=np.arange(len(R)); b=boy(m,R)
    for a in m['agac']: yurut(a,Z,ix,t)
    return lr+b+np.minimum(s-b+t-m['dm']*(np.log(Z[:,0])-4.5),[tavan(m,r) for r in R])
def egit(R,tur,yer):
    ad=N0+EK[tur]; R=[r for r,q in zip(R,gercek(R,ad)) if q]; m,t=kur(R,ad); m['tavan']=tavanlar(m,R); h=np.array([zlib.crc32(('i'+r['kare']).encode())%5 for r in R]); e=np.zeros(len(R)); lr=np.zeros(len(R))
    for f in range(5):  # ağaçlar, doğrusal kısmın GÖRMEDİĞİ evlerdeki hatasını öğrenir
        l,s=dogrusal(kur([r for r,q in zip(R,h) if q!=f],ad)[0],[r for r,q in zip(R,h) if q==f]); e[h==f]=l+s; lr[h==f]=l
    Z=girdi(R,tur,lr,yer); y=np.array([r['y'] for r in R])-e+DM*(np.log(Z[:,0])-4.5)
    d=lgb.train(dict(objective='fair',fair_c=.08,learning_rate=.1,num_leaves=AGAC[tur][0],min_data_in_leaf=AGAC[tur][2],feature_fraction=.75,bagging_fraction=.8,bagging_freq=1,verbose=-1,num_threads=1,seed=1,deterministic=True,monotone_constraints=[YON.get(k,0) for k in GIR[tur]]),lgb.Dataset(Z,y),AGAC[tur][1])
    m['dm']=DM; m['agac']=[dal(q['tree_structure']) for q in d.dump_model()['tree_info']]; return m,t
def parca(a): R,tur,yer,f,k=a; te=[r for r,q in zip(R,k) if q==f]; m,_=egit([r for r,q in zip(R,k) if q!=f],tur,yer); lr,s=dogrusal(m,te); return f,hesap(m,te,tur,yer),lr+s
def olc(e): a=np.abs(np.exp(e)-1); return f"ortanca hata %{100*np.median(a):.1f}, ±%15 içinde %{100*np.mean(a<.15):.0f}, yön %{100*(np.exp(np.median(e))-1):+.1f}"
if __name__=='__main__':
    P=json.load(open(sys.argv[1])); CIK=sys.argv[2]; R=evler(P,oku(sys.argv[3:])); yer=merkez(R); eski=json.load(open(CIK)) if os.path.exists(CIK) else None; out={'girdi':GIR,'yer':yer}
    with Pool(min(4,os.cpu_count())) as hv:
        for tur in EK:
            T=R[tur]; k=np.array([zlib.crc32(r['kare'].encode())%10 for r in T]); y=np.array([r['y'] for r in T]); p=np.zeros(len(T)); q=np.zeros(len(T)); son=hv.apply_async(egit,(T,tur,yer))
            for f,a,b in hv.imap_unordered(parca,[(T,tur,yer,f,k) for f in range(10)]): p[k==f]=a; q[k==f]=b
            m,t=son.get(); g=gercek(T,N0+EK[tur]); e=(y-p)[g]; m['sd']=round(float((np.quantile(e,.75)-np.quantile(e,.25))/2/.6745),4)  # ortadaki yarının genişliği, görülmemiş evlerde
            m['hata']=round(100*float(np.median(np.abs(np.exp(-e)-1))),1); out[tur]=m
            print(f"== {tur}: {len(T)} ev, {len(T)-g.sum()} gerçekçi olmayan ucuz ilan çıkarıldı, sd {m['sd']}\n  yeni, görülmemiş evler : {olc((p-y)[g])} (ucuz ilanlar dahil {olc(p-y)})\n  yalnız doğrusal kısım  : {olc((q-y)[g])}"+(f"\n  önceki model (evlerin çoğunu görerek öğrendi): {olc((hesap(eski[tur],T,tur,eski.get('yer',yer))-y)[g])}" if eski else ''))
            print('  '+', '.join(f"{n} {100*(math.exp(m['c'][n][0])-1):+.1f}% (t {t[n]:.0f})" for n in m['c'])+' | yaş '+', '.join(f"{a}: {100*(math.exp(b)-1):+.0f}%" for a,b in zip(YK[1:],m['yas']['v'][1:])),flush=True)
    # sina.js için uydurma evler ve model sonuçları: sayfanın aynı hesabı yaptığı bununla denetlenir
    z=np.random.default_rng(5); out['sinama']=[]
    for tur in EK:
        for _ in range(60):
            r=P['mahalle'][z.integers(len(P['mahalle']))]; b=(r.get(tur) or {}).get('m2'); i=int(z.integers(6)); k=int(z.integers(6))
            if not b: continue
            x=dict(net=int(z.integers(40,200)),oda=int(z.integers(1,6)),banyo=int(z.integers(1,4)),k_zemin=int(k==1),k_giris=int(k==2),k_ust=int(k==3),i_merkezi=int(i==1),i_yerden=int(i==2),i_soba=int(i==3),yas=int(z.integers(0,35)),**{q:int(z.integers(2)) for q in('site','asansor','deniz','havuz','rayli','e5','esyali')})
            v=hesap(out[tur],[dict(x={**x,'ln_m2':math.log(x['net'])},b=math.log(b),ilce=r['ilce'],mah=r['slug'])],tur,yer)[0]; out['sinama'].append([0 if tur=='satilik' else 1,r['ilce'],r['ad'],x,round(float(v),4)])
    json.dump(out,open(CIK,'w'),ensure_ascii=False,separators=(',',':'))
