import json,re,math,numpy as np,sys
P=json.load(open('veri/piyasa.json')); D=json.load(open('veri/ilanlar.json')); O=json.load(open('konum/ozellik.json'))
mah={r['slug']:r for r in P['mahalle']}
def base(d,tur):
    r=mah.get(d['mahalle'])
    if r and r[tur]['m2']: return r[tur]['m2']
    for il,v in P['ilce'].items():
        if d['mahalle'] and d['mahalle'].startswith(il+'-') and v.get(tur,{}).get('m2'): return v[tur]['m2']
def kat(s,top):
    s=(s or '').lower()
    if any(k in s for k in ['bahçe','zemin','düz giriş','kot','bodrum','villa katı']): return 'zemin'
    if 'giriş' in s: return 'giris'
    if 'çatı' in s or 'teras' in s: return 'ust'
    m=re.match(r'(\d+)',s)
    if m:
        try:
            if int(m.group(1))>=int(top): return 'ust'
        except: pass
    return 'ara'
LOC=['Metro','Marmaray','Metrobüs','Tramvay','Hastaneye Yakın','Okula Yakın','Alışveriş Merkezi','Caddeye Yakın','Anayol','E-5','TEM','Deniz Manzaralı','Boğaz Manzaralı','Denize Sıfır','Denize Yakın','Yeşil Alan Manzaralı','Çocuk Parkı','Güney Cepheli','Ebeveyn Banyo','Ankastre Mutfak','Güvenlik','Kapalı Havuz','Açık Havuz','Isı Yalıtımı']
out={}
for tur in ['satilik','kiralik']:
    X=[];y=[]
    for d in D:
        o=O.get(d['url'])
        if d['tur']!=tur or not d.get('fiyat') or not d.get('net') or o is None: continue
        b=base(d,tur); m=re.match(r'(\d+)',d.get('Bina Yaşı') or ''); oo=re.match(r'(\d+)',d.get('Oda Sayısı') or '')
        if not b or not m or not oo or d['net']<25 or d['net']>500: continue
        if d.get('brut') and (d['net']>d['brut'] or d['net']<0.5*d['brut']): continue
        up=d['fiyat']/d['net']
        if up<b*0.3 or up>b*5: continue
        try: ban=int(d['Banyo Sayısı'])
        except: ban=1
        k=kat(d['Bulunduğu Kat'],d['Kat Sayısı']); f=set(o['f']); isi=d.get('Isıtma Tipi') or ''; ku=d.get('Kullanım Durumu') or ''
        row={'ln_m2':math.log(d['net']),'yas':min(int(m.group(1)),60),'oda':int(oo.group(1)),'banyo':min(ban,5),
          'k_zemin':k=='zemin','k_giris':k=='giris','k_ust':k=='ust','site':d['Site İçerisinde']=='Evet','asansor':d['Asansör']=='Var',
          'balkon':d.get('Balkon')=='Var','i_merkezi':isi.startswith('Merkezi'),'i_yerden':isi=='Yerden Isıtma','i_soba':isi in('Sobalı','Doğalgaz Sobalı','Isıtma Yok'),
          'u_kiraci':ku=='Kiracı Oturuyor','u_sahip':ku=='Mülk Sahibi Oturuyor','nfeat':math.log1p(len(f))}
        if tur=='kiralik': row['esyali']=(d.get('Eşya Durumu') or '').startswith('Eşyalı')
        for L in LOC: row['L_'+L]=L in f
        row['L_Rayli']=bool(f&{'Metro','Marmaray','Tramvay'})
        for z in ('L_Metro','L_Marmaray','L_Tramvay'): row.pop(z)
        X.append(row); y.append(math.log(up/b))
    names=list(X[0].keys()); A=np.array([[float(r[n]) for n in names] for r in X]); Y=np.array(y)
    mu=A.mean(0); Ac=np.c_[np.ones(len(A)),A-mu]; keep=np.ones(len(Y),bool)
    for it in range(3):
        bb,*_=np.linalg.lstsq(Ac[keep],Y[keep],rcond=None); res=Y-Ac@bb; sd=res[keep].std(); keep=np.abs(res)<2.5*sd
    res=Y[keep]-Ac[keep]@bb; s2=(res**2).sum()/(keep.sum()-len(bb)); se=np.sqrt(np.diag(s2*np.linalg.inv(Ac[keep].T@Ac[keep])))
    r2=1-(res**2).sum()/((Y[keep]-Y[keep].mean())**2).sum()
    out[tur]={'n':int(keep.sum()),'r2':float(r2),'sd':float(res.std()),'sabit':float(bb[0]),'coef':{n:{'b':float(bb[i+1]),'se':float(se[i+1]),'ort':float(mu[i]),'pay':float(A[:,i].mean())} for i,n in enumerate(names)}}
    print('==',tur,'n',out[tur]['n'],'r2',round(r2,3),'sabit',round(bb[0],4))
    for n,c in out[tur]['coef'].items():
        t=c['b']/c['se']; print(f"{n:28s} {100*(math.exp(c['b'])-1):+6.1f}%  t={t:+5.1f} {'*' if abs(t)>2 else ''}")
json.dump(out,open('konum/model3.json','w'),ensure_ascii=False,indent=1)
