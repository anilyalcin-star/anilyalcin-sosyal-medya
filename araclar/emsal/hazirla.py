# Toplanan ilanlardan emsal sayfasının veri dosyalarını kurar.
# Kullanım: python3 hazirla.py cikti_klasoru YYYY-AA-GG ortalama.json harita_klasoru ham.json [ham2.json ...]
#  ortalama.json: m² hesaplayıcının yeni piyasa.json'u ya da sayfada yayında olan veri/genel.json (ara tazelemede)
#  cikti_klasoru/genel.json  : ilçe ve mahalle listesi, m² modelinin katsayıları, veri tarihi
#  cikti_klasoru/<ilce>.json : her satır bir ev (sıra: ALAN); aynı evin farklı emlakçılardaki ilanları tek ev
import json,re,math,sys,os,collections,datetime,statistics
from shapely.geometry import LineString,Point
from shapely.strtree import STRtree
BURA=os.path.dirname(os.path.abspath(__file__))
from ev import sade,YAS,oku,kat,dubleks,tekil
OUT,TARIH,PIY,HAR=sys.argv[1:5]; os.makedirs(OUT,exist_ok=True)
J=json.load(open(PIY)); TUR=('satilik','kiralik'); TAB={}  # mahalle -> [satılık, kiralık] ortalama net m² fiyatının logaritması
if 'alan' in J:
    MOD=J['mod']
    for k,I in J['ilce'].items():
        for m in I['mah']: TAB[f'istanbul-{k}-{m[1]}']=m[2:4]
else:
    M=json.load(open(os.path.join(BURA,'../m2/model.json'))); MOD={t:{k:M[t][k] for k in('b0','c','yas','sd')} for t in TUR}
    for r in J['mahalle']: TAB[r['slug']]=[round(math.log(r[t]['m2'])+M[t]['ilce'].get(r['ilce'],0)+M[t]['mah'].get(r['slug'],[0])[0],4) if r[t].get('m2') else None for t in TUR]
MAH=[r.split('|') for r in json.load(open(os.path.join(BURA,'mahalleler.json')))]  # ilçe|mahalle|ad|komşu ilçeler
ALAN=['id','tur','mah','fiyat','net','brut','oda','yas','kat','ksay','ban','isi','oz','kul','lat','lng','sok','yayin','baslik','gecmis','durum','ayni','bina','tapu']
SIFIR=datetime.date(2018,1,1); gun=lambda s:(datetime.date.fromisoformat(s)-SIFIR).days if s else 0
def katyaz(s): return re.sub(r'\s*\(.*?\)','',(s or '').replace('.Kat','. kat').replace('Kot 1 (-1). kat','Kot 1')).replace('Düz Giriş','Zemin').replace('Yüksek Giriş','Yüksek giriş').replace('Bahçe Katı','Bahçe katı').replace('Bodrum Kat','Bodrum').replace('Çatı Katı','Çatı katı').replace(' Dublex',' dubleks').replace(' Dubleks',' dubleks').strip()
def temizbaslik(s):
    s=re.sub(r'[^\w\s.,+/&%²³()\'’:;!?-]',' ',re.sub(r'[*_=~|•·]+',' ',s or '')); s=re.sub(r'\b0?5\d{2}[\s.-]?\d{3}[\s.-]?\d{2}[\s.-]?\d{2}\b','',s); return re.sub(r'\s+',' ',s).strip(' -.,')[:90]
TAPU={'Kat Mülkiyeti':0,'Kat İrtifakı':1,'Hisseli Tapu':2,'Arsa Tapulu':3,'Kooperatiften Tapu':4,'İntifa Hakkı Tesisli':5,'Tapu Kaydı Yok':6}
ML={r[1] for r in MAH}; HAM=oku(sys.argv[5:]); say=collections.Counter()
im=collections.defaultdict(list); ham=[]
for d in HAM:
    if d['net']: im[d['tur'],d['ilce']].append(d['fiyat']/d['net'])
im={k:statistics.median(v) for k,v in im.items()}
for d in HAM:
    say['ilan']+=1; t=d['tur']; b=(TAB.get(d['mah']) or [None]*2)[TUR.index(t)]
    if d['mah'] not in ML or not d['c'] or not d['net'] or not d['brut'] or not d.get('oda') or d.get('yas') not in YAS: say['eksik']+=1; continue
    if not 20<=d['net']<=600 or not .5*d['brut']<=d['net']<=d['brut']: say['m² tutarsız']+=1; continue
    b=math.exp(b) if b else im[t,d['ilce']]  # mahalle ortalaması yoksa ilçenin ortancası
    if not .3*b<d['fiyat']/d['net']<5*b: say['fiyat olağandışı']+=1; continue
    ham.append(d)
EV=tekil(ham)
YL=[]
for f in sorted(os.listdir(HAR)):
    H=json.load(open(f'{HAR}/{f}')); ox,oy=H['o']
    for c,n,a in H['yol']:
        if not n or c not in(1,2,3,4): continue
        x,y=a[0],a[1]; L=[(ox+x*1e-5,oy+y*1e-5)]
        for i in range(2,len(a),2): x+=a[i]; y+=a[i+1]; L.append((ox+x*1e-5,oy+y*1e-5))
        YL.append((H['adlar'][n],LineString(L)))
YT=STRtree([l for _,l in YL])
KIS=[(r'\bCaddesi\b','Cad.'),(r'\bSokağı\b','Sk.'),(r'\bSokak\b','Sk.'),(r'\bBulvarı\b','Blv.')]
def sokak(c):
    p=Point(c[1],c[0]); i=YT.query_nearest(p,max_distance=9e-4)
    if not len(i): return ''
    s=YL[int(i[0])][0]
    for a,b in KIS: s=re.sub(a,b,s)
    return s
mi={}; genel={'tarih':TARIH,'alan':ALAN,'ilce':{},'mod':MOD}
for il,sl,ad,kom in sorted(MAH,key=lambda r:(r[0],r[1])):
    k=il[9:]; I=genel['ilce'].setdefault(k,{'ad':json.load(open(f'{HAR}/{k}.json'))['ad'],'mah':[]}); mi[sl]=len(I['mah'])
    I['mah'].append([ad,sl[len(il)+1:],*(TAB.get(sl) or [None]*2),kom.split(',') if kom else []])
# Beylikdüzü ve Esenyurt'taki yeni binalarda 3-5 yıllık kiraya denk gelen satış ilanları var (normali 9-14 yıl; en ucuzların %82'si aynı başlık şablonuyla).
# Oradaki 0-10 yaş evlerden, m² modelinin beklediğinin %60'ından ucuz olanlar alınmaz. Diğer ilçelerdeki çok ucuz evler gerçektir (hisseli, arsa tapulu, eski, fırsat); onlara dokunulmaz.
SAHTE=('istanbul-beylikduzu','istanbul-esenyurt'); YO=[0,0,1,2,3,4,5,8,13,18,23,28,28,28]  # bina yaşı aralıklarının ortası (YAS sırasıyla)
def beklenen(d,oz,ban,isi):  # m² modeline göre ln(net m² satış fiyatı)
    m=MOD['satilik']; o=re.match(r'\d+',d['oda']); x=dict(ln_m2=math.log(d['net']),oda=int(o.group()) if o else 1,banyo=min(ban,5),i_merkezi=isi==1,i_yerden=isi==2,i_soba=isi==3,**{n:oz>>9==i+1 for i,n in enumerate(('k_zemin','k_giris','k_ust'))},**{n:oz>>i&1 for i,n in enumerate(('site','asansor','dubleks','rayli','e5','deniz','havuz'))})
    E={n:c*(x[n]-u) for n,(c,u) in m['c'].items()}; K,V=m['yas']['k'],m['yas']['v']; a=YO[YAS.index(d['yas'])]; i=next((i for i in range(1,len(K)) if a<=K[i]),len(K)-1); b=sum(E[n] for n in('ln_m2','oda','banyo'))
    return TAB[d['mah']][0]+m['b0']+b+min(math.log(1.2),sum(E.values())-b+V[i-1]+(V[i]-V[i-1])*(min(a,K[-1])-K[i-1])/(K[i]-K[i-1])-m['yas']['ort'])
YZ={n:i for i,n in enumerate(YAS)}; KUL={'Boş':0,'Mülk Sahibi Oturuyor':1,'Kiracı Oturuyor':2}
dosya=collections.defaultdict(list); bina={}
for v in EV:
    d=min(v,key=lambda z:(z['fiyat'],z['yayin'])); f=set(d['oz']); isi=d.get('isi') or ''
    try: ban=min(6,int(d.get('ban') or 1))
    except ValueError: ban=6 if '6' in d['ban'] else 1
    k={'zemin':1,'giris':2,'ust':3,'ara':0}[kat(d.get('bkat'),d.get('ksay'))]
    oz=(d.get('site')=='Evet')|(d.get('as')=='Var')<<1|dubleks(d)<<2|bool(f&{'Metro','Marmaray','Tramvay'})<<3|('E-5' in f)<<4|bool(f&{'Deniz Manzaralı','Boğaz Manzaralı'})<<5|('Kapalı Havuz' in f)<<6|((d.get('esya') or '').startswith('Eşyalı'))<<7|(d.get('bal')=='Var')<<8|k<<9
    ik=1 if isi.startswith('Merkezi') else 2 if isi=='Yerden Isıtma' else 3 if isi in('Sobalı','Doğalgaz Sobalı','Isıtma Yok') else 0
    if d['tur']=='satilik' and d['ilce'] in SAHTE and YO[YAS.index(d['yas'])]<=8 and d.get('tapu') not in('Hisseli Tapu','Arsa Tapulu') and (TAB.get(d['mah']) or [None])[0] and math.log(d['fiyat']/d['net'])<beklenen(d,oz,ban,ik)+math.log(.6): say['gerçekçi olmayan ucuz ev']+=1; continue
    h=[[gun(x),y] for x,y in reversed(d['gecmis'])]; h=[z for i,z in enumerate(h) if i==0 or z[1]!=h[i-1][1]]
    if h and h[-1][1]!=d['fiyat']: h.append([gun(max(d['gunc'] or '',d['gecmis'][0][0])),d['fiyat']])
    while len(h)>1 and not .6<h[0][1]/h[1][1]<1.67: h=h[1:]  # yazım hatası düzeltmesi
    diger=sorted([[int(z['id']),z['fiyat']] for z in v if z is not d],key=lambda z:z[1])
    ilk=min(z['yayin'] for z in v if z['yayin'])
    bn=0
    if d['_p']: bn=bina.setdefault((d['mah'],d['_p']),len(bina)+1)
    dosya[d['ilce'][9:]].append([int(d['id']),0 if d['tur']=='satilik' else 1,mi[d['mah']],d['fiyat'],d['net'],d['brut'],d['oda'].replace('Stüdyo (1+0)','1+0'),YZ[d['yas']],katyaz(d.get('bkat')),int(re.sub(r'\D','',d.get('ksay') or '0') or 0),ban,ik,oz,KUL.get(d.get('kul'),0),round(d['c'][0]*1e5),round(d['c'][1]*1e5),sokak(d['c']),gun(ilk),temizbaslik(d['baslik']),h if len(h)>1 else 0,d['durum'],diger or 0,bn,(TAPU.get(d.get('tapu'),7) if d['tur']=='satilik' else 0)+(10 if d.get('kredi')=='Krediye Uygun Değil' else 0)])
tot=collections.Counter()
for k in genel['ilce']:
    L=sorted(dosya.get(k,[]),key=lambda z:(z[1],z[2],z[3])); genel['ilce'][k]['n']=[sum(z[1]==0 for z in L),sum(z[1]==1 for z in L)]; tot['s']+=genel['ilce'][k]['n'][0]; tot['k']+=genel['ilce'][k]['n'][1]
    open(f'{OUT}/{k}.json','w').write('[\n'+',\n'.join(json.dumps(z,ensure_ascii=False,separators=(',',':')) for z in L)+'\n]')
genel['ilan']=say['ilan']; genel['ucuz']=say['gerçekçi olmayan ucuz ev']; genel['ev']=[tot['s'],tot['k']]
json.dump(genel,open(f'{OUT}/genel.json','w'),ensure_ascii=False,separators=(',',':'))
print(dict(say),'-> ev',dict(tot),'boyut KB',sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT))//1024)
