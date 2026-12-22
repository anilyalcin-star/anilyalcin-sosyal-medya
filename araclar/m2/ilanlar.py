# Kullanım: python3 ilanlar.py yeni.json eski.json piyasa.json  -> emlakjet ilan örneklemi (yalnız eskide olmayan ilanlar çekilir)
# Kadıköy, Maltepe, Ataşehir: her mahallenin bütün ilanları; diğer ilçeler: ilk 5 satılık + 3 kiralık sayfa.
# Deneme: SADECE=istanbul-adalar python3 ilanlar.py ...  (yalnız o ilçeler)
import re,json,subprocess,html,sys,time,os
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def get(u):
    for i in range(3):
        r=subprocess.run(["curl","-s","-L","-m","40","-A",UA,u],capture_output=True,text=True).stdout
        if r and len(r)>20000: return r
        time.sleep(2)
    return ''
ilceler=sorted(set(re.findall(r'/emlak-piyasasi/satilik-konut/(istanbul-[a-z0-9-]+)"',get("https://www.emlakjet.com/emlak-piyasasi/satilik-konut/istanbul"))))
if os.environ.get('SADECE'): ilceler=os.environ['SADECE'].split(',')
def liste(a):  # bir ilçe ya da mahallenin ilan listesi, en çok n sayfa
    tur,yer,n=a; out=[]
    for s in range(1,n+1):
        h=get(f"https://www.emlakjet.com/{tur}-daire/{yer}"+(f"?sayfa={s}" if s>1 else ""))
        u=[x for x in dict.fromkeys(re.findall(r'"url":"(https://www.emlakjet.com/ilan/[^"]+)","image"',h)) if x not in out]
        out+=u
        if len(u)<15: break
    return [(tur,x) for x in out]
CORE=('istanbul-kadikoy','istanbul-maltepe','istanbul-atasehir')
PIY=json.load(open(sys.argv[3]))['mahalle']
jobs=[(t,i,n) for i in ilceler if i not in CORE for t,n in (('satilik',5),('kiralik',3))]+[(t,r['slug'],30) for r in PIY if r['ilce'] in CORE and r['ilce'] in ilceler for t in ('satilik','kiralik')]
with ThreadPoolExecutor(4) as ex: L=[x for r in ex.map(liste,jobs) for x in r]
OUT,ESKI=sys.argv[1],sys.argv[2]
old=json.load(open(ESKI)) if os.path.exists(ESKI) else []
var={d['url'] for d in old}
L=list(dict.fromkeys(L)); goruldu=[u for _,u in L]; L=[x for x in L if x[1] not in var]; print('ilan',len(L),file=sys.stderr)
def det(a):
    tur,u=a; h=get(u)
    if not h: return None
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',t)); t=re.sub(r'\s*\n\s*','\n',t)
    d={'tur':tur,'url':u}
    m=re.search(r'\n([\d.]+) ₺\n',t); d['fiyat']=int(m.group(1).replace('.','')) if m else None
    keys=['Oda Sayısı','Bulunduğu Kat','Banyo Sayısı','Kat Sayısı','Bina Yaşı','Isıtma Tipi','Otopark','Site İçerisinde','Asansör','Balkon','Eşya Durumu','Kullanım Durumu','Ada','Parsel']
    for k in keys:
        m=re.search('\n'+k+r'\n([^\n]+)',t); d[k]=m.group(1) if m else None
    m=re.search(r'\n([\d.]+) m²\nBrüt\n([\d.]+) m²\nNet',t)
    if m: d['brut']=int(m.group(1).replace('.','')); d['net']=int(m.group(2).replace('.',''))
    m=re.search(r'href="/'+tur+r'-daire/(istanbul-[a-z0-9-]+-mahallesi)"',h); d['mahalle']=m.group(1) if m else None
    d['f']=sorted(set(n for n,v in re.findall(r'LocationFeatureSpecification\\?",\\?"name\\?":\\?"([^"\\]+)\\?",\\?"value\\?":(true|false)',h) if v=='true'))
    d['cekildi']=time.strftime('%Y-%m-%d')
    return d
D=[]
with ThreadPoolExecutor(5) as ex:
    for n,x in enumerate(ex.map(det,L),1):
        if x: D.append(x)
        if n%500==0:
            json.dump({'yeni':D,'goruldu':goruldu},open(OUT,'w'),ensure_ascii=False); print(n,len(D),file=sys.stderr,flush=True)
json.dump({'yeni':D,'goruldu':goruldu},open(OUT,'w'),ensure_ascii=False)
print('bitti',len(D),file=sys.stderr)
