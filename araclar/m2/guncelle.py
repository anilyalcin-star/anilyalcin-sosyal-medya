# Kullanım: python3 guncelle.py piyasa.json  -> sablon.html içindeki veriyi yeniler
# piyasa.json: python3 piyasa.py piyasa.json (emlakjet/Endeksa mahalle ortalamaları)
# sah.json: BETAM sahibindex aylık İstanbul satılık/kiralık m² ortancası (s,k) ve aynı ayın Endeksa İstanbul değeri (eS,eK)
import json,sys,re,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(sys.argv[1]));ILCE=json.load(open('ilce.json'));SAH=json.load(open('sah.json'))
iad=lambda s:ILCE.get(s.replace('istanbul-',''),s)
L=open('sablon.html').read().split('\n')
i=next(n for n,l in enumerate(L) if l.startswith('const D='))
old=json.loads(L[i][L[i].index('=')+1:L[i].rindex(';')])
d={}
for r in P['mahalle']:
    s,k=r['satilik'],r['kiralik']
    if not s.get('m2') and not k.get('m2'): continue
    d.setdefault(iad(r['ilce']),[]).append([r['ad'],s['m2'],k['m2'],s['degisim'],k['degisim'],s['gun']])
for v in d.values(): v.sort(key=lambda x:x[0])
il={iad(sl):[v['satilik'].get('m2'),v.get('kiralik',{}).get('m2')] for sl,v in P['ilce'].items()}
nm=sum(len(v) for v in d.values()); no=sum(len(v) for v in old['m'].values())
if nm<0.9*no: sys.exit(f'HATA: mahalle sayısı düştü ({nm} < {no}); yayınlanmadı')
don=collections.Counter(r['satilik'].get('donem') for r in P['mahalle'] if r['satilik'].get('donem')).most_common(1)[0][0]
D={'m':d,'i':il,'mod':old['mod'],'donem':don,'sah':SAH}
L[i]='const D='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';'
open('sablon.html','w').write('\n'.join(L))
print(f'tamam: {nm} mahalle, dönem {don}, sahibinden {SAH["donem"]}')
