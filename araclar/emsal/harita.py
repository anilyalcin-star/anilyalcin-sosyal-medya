# Emsal sayfasının harita dosyaları ve mahalle listesi. Bir kez üretilir; yalnız yeni mahalle/sokak gerekince yeniden çalıştırılır.
# Kaynak: OpenStreetMap (© OpenStreetMap katkıcıları, ODbL)
#   curl -o marmara.osm.pbf https://download.openstreetmap.fr/extracts/europe/turkey/marmara-latest.osm.pbf   (175 MB)   ·   pip install osmium shapely
# Kullanım: python3 harita.py marmara.osm.pbf piyasa.json ilanlar1.json [ilanlar2.json ...]   → harita/<ilce>.json ve mahalleler.json
import json,sys,os,re,collections,math
from concurrent.futures import ProcessPoolExecutor
from shapely.geometry import LineString,Point,Polygon,MultiPolygon,box
from shapely.ops import linemerge,unary_union,polygonize
from shapely.strtree import STRtree
from shapely.prepared import prep
BURA=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(BURA,'harita')
BB=(27.95,40.78,29.98,41.62); ic=lambda x,y:BB[0]<=x<=BB[2] and BB[1]<=y<=BB[3]
SINIF={'motorway':0,'trunk':0,'primary':1,'secondary':2,'tertiary':3,'residential':4,'living_street':4,'unclassified':4,'pedestrian':4,'motorway_link':5,'trunk_link':5,'primary_link':5,'secondary_link':5}
DUZELT={'Keveser Sokağı':'Kevser Sokağı','Ilkbahar Çıkmazı Sokağı':'İlkbahar Çıkmazı Sokağı'}  # haritadaki yazım hataları
def osm_oku(pbf):
    import osmium
    yol=[];kiyi=[];ray=[];ist=[];alan=[]
    for o in osmium.FileProcessor(pbf).with_locations().with_areas().with_filter(osmium.filter.KeyFilter('highway','railway','natural','boundary','station')):
        T=o.tags
        if o.is_way():
            try: P=[(round(n.lon,6),round(n.lat,6)) for n in o.nodes if n.location.valid()]
            except osmium.InvalidLocationError: continue
            if len(P)<2 or not any(ic(*p) for p in (P[0],P[len(P)//2],P[-1])): continue
            if T.get('highway') in SINIF: n=T.get('name') or ''; yol.append((SINIF[T['highway']],DUZELT.get(n,n),T.get('ref') or '',P))
            elif T.get('natural')=='coastline': kiyi.append(P)
            elif T.get('railway') in('rail','subway','light_rail','tram') and not T.get('service'): ray.append((T['railway'],P,T.get('tunnel')=='yes'))
        elif o.is_node():
            if ic(o.lon,o.lat) and (T.get('railway')=='station' or T.get('station')) and T.get('name'): ist.append((T['name'],T.get('station') or T.get('railway'),o.lon,o.lat))
        elif o.is_area() and T.get('boundary')=='administrative' and T.get('admin_level') in('4','6','8'):
            R=[[(round(n.lon,6),round(n.lat,6)) for n in r] for r in o.outer_rings()]
            if R and any(ic(*p) for r in R for p in r[::20]): alan.append((T['admin_level'],T.get('name'),R))
    return dict(yol=yol,kiyi=kiyi,ray=ray,ist=ist,alan=alan)
TR=str.maketrans('ıİğĞüÜşŞöÖçÇâÂîÎûÛ','iigguussooccaaiiuu'); sade=lambda s:re.sub(r'[^a-z0-9]+','-',(s or '').translate(TR).lower()).strip('-')
def cok(R): return MultiPolygon([x for x in (Polygon(r).buffer(0) for r in R if len(r)>3) if x.geom_type=='Polygon' and not x.is_empty])
def eslestir(O,M): # M: {(ilçe slug, mahalle slug): ad}
    A={lv:[(n,cok(R)) for l,n,R in O['alan'] if l==lv] for lv in('4','6','8')}; il=[g for n,g in A['4'] if n=='İstanbul'][0].buffer(1e-6)
    gerek={i[9:] for i,_ in M}; ilce={sade(n):(n,g) for n,g in A['6'] if n and sade(n) in gerek and il.contains(g.representative_point())}; mh=collections.defaultdict(dict)
    for n,g in A['8']:
        p=g.representative_point()
        for s,(_,ig) in ilce.items():
            if ig.contains(p): mh[s][sade(re.sub(r'\s+(Mahallesi|Mah\.?|Köyü)$','',n or ''))]=(n,g); break
    es={}
    for i,m in M:
        k=re.sub(r'-(mahallesi|koyu)$','',m[len(i)+1:]); c=mh[i[9:]]; duz=k.replace('-','')
        z=[x for x in c if x==k] or [x for x in c if x.replace('-','')==duz] or [x for x in c if x.startswith(k+'-') or k.startswith(x+'-') or x.replace('-','')==duz+'koy']
        if len(z)==1: es[m]=c[z[0]]
    return dict(ilce=ilce,es=es)
TOL={0:4e-5,1:4e-5,2:3e-5,3:3e-5,4:2.5e-5,5:4e-5}
def cizgiler(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    return [x for x in getattr(g,'geoms',[]) for x in cizgiler(x)]
def deniz(bb):
    k=[x for l in KIYI if l.intersects(bb) for x in cizgiler(l.intersection(bb))]
    if not k: return []
    F=list(polygonize(unary_union(k+[bb.exterior]))); T=STRtree(F); oy=collections.Counter()
    for l in k:
        c=list(l.coords)
        for (x0,y0),(x1,y1) in list(zip(c,c[1:]))[::max(1,len(c)//200)]:
            d=math.hypot(x1-x0,y1-y0)
            if d<2e-6: continue
            mx,my,nx,ny=(x0+x1)/2,(y0+y1)/2,-(y1-y0)/d*4e-6,(x1-x0)/d*4e-6
            for s,p in ((-1,Point(mx+nx,my+ny)),(1,Point(mx-nx,my-ny))): # solda kara, sağda deniz
                for i in T.query(p):
                    if F[i].contains(p): oy[int(i)]+=s*d
    return [F[i] for i,v in oy.items() if v>0]
def yap(k):
    ad,G=S['ilce'][k]; x0,y0,x1,y1=G.bounds; X0,Y0=round(x0-.02,2),round(y0-.02,2)
    q=lambda c:[(round((x-X0)*1e5),round((y-Y0)*1e5)) for x,y in c]
    def kod(c):
        p=q(c); o=[*p[0]]; a=p[0]
        for b in p[1:]:
            if b!=a: o+=[b[0]-a[0],b[1]-a[1]]; a=b
        return o
    PG=prep(G); grup=collections.defaultdict(list)
    for i in YT.query(G):
        l=YOL[i]
        if not PG.intersects(l): continue
        g=l if PG.contains(l) else l.intersection(G); s,n,ref=O['yol'][i][0],O['yol'][i][1],O['yol'][i][2]
        for z in cizgiler(g): grup[(s,n or ('' if s not in(0,1) else ref))].append(z)
    adl=[''];adi={'':0};yol=[]; sok=collections.defaultdict(list)
    mah=[(sl,n,g) for sl,(n,g) in S['es'].items() if sl.startswith(f'istanbul-{k}-')]; MT=STRtree([g for _,_,g in mah]) if mah else None
    for (s,n),ls in sorted(grup.items(),key=lambda z:(z[0][0],z[0][1])):
        if n not in adi: adi[n]=len(adl); adl.append(n)
        m=linemerge(ls) if len(ls)>1 else ls[0]
        for z in cizgiler(m):
            c=kod(z.simplify(TOL[s],preserve_topology=False).coords)
            if len(c)>=4: yol.append([s,adi[n],c])
        if n and s in(1,2,3,4) and MT is not None:
            for i in MT.query(m):
                p=mah[i][2].intersection(m); L=cizgiler(p)
                if L and sum(z.length for z in L)>2e-4: sok[(int(i),n)]+=L
    sk=[[] for _ in mah]
    for (i,n),L in sok.items():
        b=max(cizgiler(linemerge(L)) if len(L)>1 else L,key=lambda z:z.length); p=b.interpolate(.5,normalized=True); sk[i].append([adi[n],*q([(p.x,p.y)])[0]])
    bb=box(x0-.03,y0-.025,x1+.03,y1+.025); dn=[]
    for p in deniz(bb):
        p=p.simplify(5e-5)
        for z in (p.geoms if p.geom_type=='MultiPolygon' else [p]):
            if z.area>2e-8: dn.append([kod(z.exterior.coords)]+[kod(r.coords) for r in z.interiors if Polygon(r).area>2e-8])
    ry=[[O['ray'][i][0],1 if O['ray'][i][2] else 0,kod(z.simplify(4e-5).coords)] for i,l in enumerate(RAY) if l.intersects(G) for z in cizgiler(l.intersection(G))]
    gor=set();it=[]
    for n,t,x,y in O['ist']:
        n=re.sub(r'\s+(İstasyonu|Metro İstasyonu|Marmaray İstasyonu)$','',n)
        if G.contains(Point(x,y)):
            kk=(n,round(x,2),round(y,2))
            if kk in gor: continue
            gor.add(kk); it.append([n,t,*q([(x,y)])[0]])
    ms=[]
    for i,(sl,n,g) in enumerate(mah):
        gs=g.simplify(5e-5); P=[z for z in (gs.geoms if gs.geom_type=='MultiPolygon' else [gs]) if z.area>1e-8]; c=g.representative_point()
        ms.append([sl,q([(c.x,c.y)])[0],[kod(z.exterior.coords) for z in P],sorted(sk[i],key=lambda z:adl[z[0]])])
    J={'ilce':k,'ad':ad,'o':[X0,Y0],'sinir':[round(v,5) for v in (x0,y0,x1,y1)],'adlar':adl,'yol':yol,'deniz':dn,'ray':ry,'ist':it,'mah':ms}
    t=json.dumps(J,ensure_ascii=False,separators=(',',':')); open(f'{OUT}/{k}.json','w').write(t)
    return k,len(yol),len(adl),sum(map(len,sk)),len(dn),len(it),len(t)//1024
def baslat(o,s):
    global O,S,YOL,YT,KIYI,RAY
    O,S=o,s; YOL=[LineString(y[3]) for y in O['yol']]; YT=STRtree(YOL); KIYI=[LineString(k) for k in O['kiyi']]; RAY=[LineString(r[1]) for r in O['ray']]
if __name__=='__main__':
    import multiprocessing as mp
    o=osm_oku(sys.argv[1]); M={(r['ilce'],r['slug']):r['ad'] for r in json.load(open(sys.argv[2]))['mahalle']}
    for f in sys.argv[3:]:
        for d in json.load(open(f)):
            if d['mah'] and d['ilce']: M.setdefault((d['ilce'],d['mah']),re.sub(r'\s+(Mahallesi|Köyü)$','',d['mahad'] or ''))
    s=eslestir(o,M); print('mahalle',len(M),'haritada yeri bulunan',len(s['es']),'bulunamayan',[m for _,m in M if m not in s['es']])
    sat=[]
    for (i,m),ad in sorted(M.items()):
        e=s['es'].get(m); kom=[x for x,(_,g) in s['ilce'].items() if e and x!=i[9:] and g.distance(e[1])<.007]  # ~700 m içindeki komşu ilçeler
        sat.append('|'.join([i,m,ad,','.join(sorted(kom))]))
    json.dump(sat,open(os.path.join(BURA,'mahalleler.json'),'w'),ensure_ascii=False,indent=0)
    os.makedirs(OUT,exist_ok=True); baslat(o,s)
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex: T=list(ex.map(yap,s['ilce']))
    for z in sorted(T,key=lambda z:-z[-1])[:6]: print(*z)
    print(len(T),'ilçe, toplam',sum(z[-1] for z in T),'KB')
