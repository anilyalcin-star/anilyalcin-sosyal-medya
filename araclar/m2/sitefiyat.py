# Sitedeki "Evinizin değerini öğrenin" bölümünün fiyat verisi: sablon.html (m² hesaplayıcı) -> docs/data/fiyat.json
# Kullanım: python3 araclar/m2/sitefiyat.py     (guncelle.py ve sina.js'ten sonra; ardından dosya gh-pages köküne de kopyalanır: data/fiyat.json)
# Site hesaplayıcının modelini kullanır, böylece aynı eve iki sayfa aynı rakamı verir (Anıl'ın ölçüsü: Bostancı 3+1, 80 m², 2 banyo, 8 yaş ≈ 16 milyon TL).
# Sitede yalnız mahalle, net m², oda, banyo, yaş ve durum sorulur; gerisi varsayılır: ara kat, kombi, site dışı, 18 yaşa kadar asansörlü.
# Bu varsayımla görülmemiş evlerde ortanca hata %15,7 (hesaplayıcıda %12,4), yön %+0,5; aralık bu yüzden 1,265 kat geniş (0,2318 / 0,1832, 28 Aralık 2026 ölçümü).
import json,re,os
GENIS=1.265; EN_AZ=5  # mahallede satılık ev sayısı bundan azsa sitede rakam gösterilmez (1-2 ilanlı yerde ortanca hata %22)
B=os.path.dirname(os.path.abspath(__file__)); DOCS=B+'/../../docs/'
D=json.loads(re.search(r'\nconst D=(\{.*\});\n',open(B+'/sablon.html').read()).group(1)); V=json.loads(re.search(r'const V=(\{.*?\});',open(DOCS+'js/yer.js').read()).group(1))
sade=lambda s:re.sub(r'[^a-z0-9]','',re.sub(r'\b(merkez|mahallesi|mah)\b','',s.replace('I','ı').replace('İ','i').lower().translate(str.maketrans('çğıöşüâîû','cgiosuaiu'))))
k=(1+D['sah']['s']/D['sah']['eS'])/2; M=D['mod']['satilik']; m={}; yok=[]
for il,L in D['m'].items():
    ad={sade(a):a for a in V.get(il,'').split('|')}
    for r in L:  # [ad, net m² satış, kira, değişimler, gün, satılık ilan, kiralık ilan, enlem, boylam, satış tavanı, kira tavanı]
        if not r[1] or r[6]<EN_AZ: continue
        if sade(r[0]) in ad: m.setdefault(il,{})[ad[sade(r[0])]]=[r[1],r[8],r[9],r[10]]
        else: yok.append(il+'/'+r[0])
n=sum(map(len,m.values()))
if n<480: raise SystemExit(f'HATA: yalnız {n} mahalle; fiyat.json yazılmadı')
json.dump({'gun':D['gun'],'k':round(k,5),'sd':round(M['sd']*GENIS,4),'c':M['c'],'yas':M['yas'],'g':M['g'],'dm':M['dm'],'a':M['a'],'m':m},open(DOCS+'data/fiyat.json','w'),ensure_ascii=False,separators=(',',':'))
print(f"tamam: {n} mahalle, {len(m)} ilçe, ilanlar {D['gun']}, {os.path.getsize(DOCS+'data/fiyat.json')//1024} KB, sitede adı olmayan: {', '.join(yok) or 'yok'}")
