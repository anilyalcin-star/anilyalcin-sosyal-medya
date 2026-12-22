# Emsal sayfası için emlakjet daire ilanlarını toplar (robots.txt ilan sayfalarına izin veriyor; sahibinden.com çekilmez).
# Kullanım: python3 topla.py yeni.json [--eski ham.json] [--ilce kadikoy,maltepe] [--is 8]
#  - Liste sayfalarından ilan numarası ve güncel fiyat alınır; yalnız yeni ya da fiyatı değişen ilanın sayfası açılır.
#  - --eski verilirse listede artık görünmeyen ilanlar düşer. Danışman adı/telefonu alınmaz.
import re,json,sys,html,time,math,os,threading
from concurrent.futures import ThreadPoolExecutor
import requests
a=sys.argv[1:]
def opt(n,v=None):
    if n in a: i=a.index(n); v=a[i+1]; del a[i:i+2]
    return v
ESKI=opt('--eski'); ILCE=opt('--ilce'); IS=int(opt('--is','8')); OUT=a[0]
KOK='https://www.emlakjet.com'; yerel=threading.local()
def get(u):
    s=getattr(yerel,'s',None)
    if not s: s=yerel.s=requests.Session(); s.headers.update({'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36','Accept-Language':'tr'})
    for i in range(3):
        try:
            r=s.get(u,timeout=40)
            if r.status_code in(404,410): return '',r.url
            if r.ok and len(r.text)>20000: return r.text,r.url
        except requests.RequestException: pass
        time.sleep(2+3*i)
    return None,u
def rsc(h): # sayfadaki düzenli veri (Next.js parçaları)
    try: return ''.join(json.loads('"'+p+'"') for p in re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>',h,flags=re.S))
    except ValueError: return ''
SAT=re.compile(r'\[null,"([A-Z]+)",(\d+),[^,]*,"(\d+)","\2"')
def sayfa(tur,yer,s):
    h,u=get(f'{KOK}/{tur}-daire/{yer}'+(f'?sayfa={s}' if s>1 else ''))
    if not h or (s>1 and 'sayfa=' not in u): return h,{}
    d={}
    for pb,i,f in SAT.findall(html.unescape(h.replace('\\"','"'))): d[i]=(pb,int(f))
    return h,d
def adet(h):
    t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h or '',flags=re.S))); m=re.search(r'([\d.]+)\s+(?:adet\s+)?ilan',t); return int(m.group(1).replace('.','')) if m else 0
def yerlistesi(x):
    tur,yer=x; h,d=sayfa(tur,yer,1); n=adet(h); return tur,yer,n,d,h
PROP={'heating_type':'isi','usability':'kul','suitability_for_credit':'kredi','in_site':'site','deed_status':'tapu','block_of_buildings':'ada','parcel_of_land':'par','elevator':'as','furniture_status':'esya','balcony_condition':'bal'}
QI={'Oda Sayısı':'oda','Banyo Sayısı':'ban','Bulunduğu Kat':'bkat','Binanın Kat Sayısı':'ksay','Brüt / Net':'m2','Binanın Yaşı':'yas'}
SON=re.compile(r'\n(EmlakZeka|Bu İlana Bakanlar Bunlara da Baktı|Komşu Bölgeler|Benzer İlanlar|Aynı Taşınmaz Numarasına Sahip Diğer İlanlar|Semt Özellikleri|Fiyat Değişimi|Konum Bilgisi)\n')
TR=str.maketrans('ıİğĞüÜşŞöÖçÇâî','iigguussooccai'); sade=lambda s:(s or '').translate(TR).lower()
YOK=r'(tadilat|masraf|bakim)\w*\s+(gerek\w*|ihtiyac\w*|iste\w*)?\s*(yok|bulunmamakta|duymaz|olmayan|gerektirme\w*|istemez|istemeyen)|masraf gerektirme|tadilat gerektirme|masrafi yok|tadilat ihtiyaci yok'
KOT=r'tadilat (ister|istiyor|gerek|ihtiyac|yapilmasi|yapilmali|isteyen)|tadilata (ihtiyac|muhtac)|tadilatlik|tadilatsiz|tadilat yapilarak|masraf (ister|istiyor|gerektir)|masrafli|yenilenmeli|yenilenmesi gerek|yenilenmeye|bakima ihtiyac|bakim gerek|orijinal (hal|durum)|orjinal (hal|durum)|ici eski|(kendi )?zevkinize gore (yenile|dizayn|tadil|tasarla|duzenle|dekore)|eski yapi(li)? ic'
IYI=r'tadilatli|full yapili|ici (full |komple |tamamen )?yapili|\byapili (daire|ev|satilik)|masrafsiz|(komple|tamamen|bastan asagi|sifirdan|yeni|yeniden|ici|full)\s+(yenilen|tadil|yapil)|yenilenmis|tadilat(tan)? (yeni|gecmis|gordu|gormus|yapilmis|yapildi)|tadilati (yapil|yeni)|sifir (ayarinda|tadilat|yapildi)|bakimli'
def durum(metin):  # ilan metnine göre: 1 yapılı/masrafsız, 2 tadilat gerekli, 0 belirsiz
    t=re.sub(YOK,' masrafsiz ',sade(metin)); k=bool(re.search(KOT,t)); i=bool(re.search(IYI,t)); return 2 if k and not i else 1 if i and not k else 0
OZ={'Metro','Marmaray','Tramvay','E-5','Deniz Manzaralı','Boğaz Manzaralı','Kapalı Havuz'}
def ilan(x):
    i,tur,f=x; h,_=get(f'{KOK}/ilan/{i}')
    if h is None: return i,'hata'
    t=rsc(h); k=t.find('"initialListing":{')
    if k<0: return i,None
    try: L=json.JSONDecoder().raw_decode(t[k+17:])[0]
    except ValueError: return i,'hata'
    if str(L.get('id'))!=i: return i,None
    yk=L['location']; p={PROP[z['key']]:z['value'] for z in L.get('properties') or [] if z.get('key') in PROP}; q={QI[z['name']]:z['value'] for z in L.get('quickInfos') or [] if z.get('name') in QI}
    oz=[]
    def topla(v):
        if isinstance(v,str): oz.append(v)
        elif isinstance(v,dict): [topla(z) for z in v.values()]
        elif isinstance(v,list): [topla(z) for z in v]
    topla(L.get('attributes') or {})
    tx=re.sub(r'\s*\n\s*','\n',html.unescape(re.sub(r'<[^>]+>','\n',re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)))); j=tx.find('\nİlan Açıklaması\n'); ac=SON.split(tx[j+17:])[0][:5000] if j>0 else ''
    m=re.search(r'([\d.]+) m²(?: / ([\d.]+) m²)?',q.pop('m2','') or ''); n=lambda s:int(s.replace('.','')) if s else None
    c=yk.get('coordinates') or {}; pr=L['price']
    return i,dict(id=i,tur=tur,baslik=L.get('title'),fiyat=pr.get('amount'),ilce=(yk.get('district') or {}).get('slug'),mah=(yk.get('neighborhood') or {}).get('slug'),mahad=(yk.get('neighborhood') or {}).get('name'),
        c=[round(c['lat'],5),round(c['lng'],5)] if c.get('lat') else None,brut=n(m.group(1)) if m else None,net=n(m.group(2)) if m else None,yayin=(L.get('createdAt') or '')[:10],gunc=(L.get('updatedAt') or '')[:10],
        gecmis=[[z['date'][:10],z['price']] for z in L.get('priceHistory') or [] if isinstance(z,dict) and z.get('price')],oz=sorted(OZ&set(oz)),durum=durum((L.get('title') or '')+' . '+ac),**p,**q)
if __name__=='__main__':
    t0=time.time(); PIY=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mahalleler.json')))
    il=['istanbul-'+x for x in ILCE.split(',')] if ILCE else sorted({r.split('|')[0] for r in PIY})
    eski={d['id']:d for d in json.load(open(ESKI))} if ESKI else {}; gor={}; bekl=0
    with ThreadPoolExecutor(IS) as ex:
        isler=[]
        for tur,yer,n,d,h in ex.map(yerlistesi,[(t,i) for i in il for t in('satilik','kiralik')]):
            bekl+=n; gor.update({k:(tur,)+v for k,v in d.items()})
            if n>1500: isler+=[(tur,r.split('|')[1],s) for r in PIY if r.split('|')[0]==yer for s in [0]]  # site en çok 50 sayfa gösteriyor: mahalle mahalle
            else: isler+=[(tur,yer,s) for s in range(2,math.ceil(n/30)+1)]
        ek=[]
        for tur,yer,n,d,h in ex.map(yerlistesi,[(t,y) for t,y,s in isler if s==0]):
            gor.update({k:(tur,)+v for k,v in d.items()}); ek+=[(tur,yer,s) for s in range(2,min(50,math.ceil(n/30))+1)]
        isler=[z for z in isler if z[2]]+ek
        for (tur,_,_),(h,d) in zip(isler,ex.map(lambda z:sayfa(*z),isler)): gor.update({k:(tur,)+v for k,v in d.items()})
        gor={k:v for k,v in gor.items() if v[1]=='TRY'}
        if len(gor)<.9*bekl: sys.exit(f'DUR: listelerde {bekl} ilandan yalnız {len(gor)} tanesi görüldü; site yanıt vermiyor olabilir. Eski veri korunmalı, sonra yeniden dene.')
        L=[(k,v[0],v[2]) for k,v in gor.items() if k not in eski or eski[k]['fiyat']!=v[2]]
        print(f'sitedeki ilan ~{bekl}, listede görülen {len(gor)}, açılacak {len(L)}, süre {time.time()-t0:.0f} sn',file=sys.stderr,flush=True)
        D={k:d for k,d in eski.items() if k in gor or d['ilce'] not in il}; hata=0
        for s,(i,d) in enumerate(ex.map(ilan,L),1):
            if d=='hata':
                hata+=1
                if i in D: D[i]['fiyat']=gor[i][2]
            elif d: D[i]=d
            if s%1000==0: json.dump(list(D.values()),open(OUT,'w'),ensure_ascii=False); print(s,len(D),f'{time.time()-t0:.0f} sn',file=sys.stderr,flush=True)
    json.dump(list(D.values()),open(OUT,'w'),ensure_ascii=False); print(f'bitti: {len(D)} ilan, açılamayan {hata}, düşen {len(set(eski)-set(D))}, süre {time.time()-t0:.0f} sn',file=sys.stderr,flush=True)
