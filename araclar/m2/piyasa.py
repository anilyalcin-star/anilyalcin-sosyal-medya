import re,json,subprocess,html,sys,time
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def get(u):
    for i in range(3):
        r=subprocess.run(["curl","-s","-L","-m","40","-A",UA,u],capture_output=True,text=True).stdout
        if r and 'emlak-piyasasi' in r: return r
        time.sleep(2)
    return r or ''
def txt(h):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',t)); return re.sub(r'\s*\n\s*','\n',t)
def num(s): return float(s.replace('.','').replace(',','.'))
def parse(t):
    d={}
    m=re.search(r'itibarıyla ortalama m² (?:fiyatı|kira bedeli)\n([\d.,]+) ₺/m²',t); d['m2']=num(m.group(1)) if m else None
    m=re.search(r'(\w+ \d{4}) itibarıyla ortalama m²',t); d['donem']=m.group(1) if m else None
    m=re.search(r'Son 12 ayda (?:fiyatlar|kiralar)\n%([\d,]+)\n(arttı|azaldı)',t); d['degisim']=(num(m.group(1))*(1 if m.group(2)=='arttı' else -1)) if m else None
    m=re.search(r'brüt getiri\n%([\d,]+)',t); d['getiri']=num(m.group(1)) if m else None
    m=re.search(r'ortalama\n(\d+) gün\n yayında|ortalama\n(\d+) gün',t); d['gun']=int(m.group(1) or m.group(2)) if m else None
    m=re.search(r'İlan Sayısı\n([\d.]+)',t); d['ilan']=int(m.group(1).replace('.','')) if m else None
    m=re.search(r'Bina Yaşı|<h1[^>]*>',t)
    return d
ist=get("https://www.emlakjet.com/emlak-piyasasi/satilik-konut/istanbul")
ilceler=sorted(set(re.findall(r'/emlak-piyasasi/satilik-konut/(istanbul-[a-z0-9-]+)"',ist)))
def mah(ilce):
    h=get(f"https://www.emlakjet.com/emlak-piyasasi/satilik-konut/{ilce}")
    l=sorted(set(re.findall(r'/emlak-piyasasi/satilik-konut/('+ilce+r'-[a-z0-9-]+)"',h)))
    # names from anchor text
    names={}
    for s in l:
        m=re.search(r'href="/emlak-piyasasi/satilik-konut/'+s+r'"[^>]*>(.*?)</a>',h,re.S)
        names[s]=html.unescape(re.sub(r'<[^>]+>',' ',m.group(1))).strip() if m else s
    t=txt(h); return ilce,l,names,parse(t)
with ThreadPoolExecutor(4) as ex: res=list(ex.map(mah,ilceler))
slugs=[]; meta={}
for ilce,l,names,d in res:
    meta[ilce]={'ad':None,'satilik':d}
    for s in l: slugs.append((ilce,s,names[s]))
print(len(ilceler),'ilce',len(slugs),'mahalle',file=sys.stderr)
def bolge(arg):
    ilce,s,ad=arg; out={'ilce':ilce,'slug':s,'ad':ad}
    for tur in ['satilik','kiralik']:
        h=get(f"https://www.emlakjet.com/emlak-piyasasi/{tur}-konut/{s}")
        out[tur]=parse(txt(h))
    return out
with ThreadPoolExecutor(4) as ex: rows=list(ex.map(bolge,slugs))
ilc=[]
def ilcekira(ilce):
    return ilce,parse(txt(get(f"https://www.emlakjet.com/emlak-piyasasi/kiralik-konut/{ilce}")))
with ThreadPoolExecutor(4) as ex: kr=dict(ex.map(ilcekira,ilceler))
for ilce in ilceler: meta[ilce]['kiralik']=kr[ilce]
IST={'satilik':parse(txt(ist)),'kiralik':parse(txt(get('https://www.emlakjet.com/emlak-piyasasi/kiralik-konut/istanbul')))}
json.dump({'istanbul':IST,'ilce':meta,'mahalle':rows},open('sys.argv[1]','w'),ensure_ascii=False)
print('bitti',len(rows),file=sys.stderr)
