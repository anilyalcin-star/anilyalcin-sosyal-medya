import json,glob,math,random,numpy as np
from PIL import Image
from scipy import ndimage as nd
random.seed(7); N={};W={};R={}
for f in sorted(glob.glob('v/o?.json')):
    try: d=json.load(open(f))
    except Exception: continue
    for e in d['elements']: {'node':N,'way':W,'relation':R}[e['type']][e['id']]=e
C=(40.956428,29.108006); k=math.cos(math.radians(C[0]))*111320; K=110950
ll=lambda la,lo:((lo-C[1])*k,(la-C[0])*K); xy=lambda n:ll(N[n]['lat'],N[n]['lon'])
def tile(z):
    T={}
    for f in glob.glob(f'v/t_{z}_*.png'): _,_,x,y=f[:-4].split('_'); a=np.asarray(Image.open(f).convert('RGB')).astype(np.float64); T[int(x),int(y)]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    xs=sorted({a for a,_ in T}); ys=sorted({b for _,b in T}); M=np.vstack([np.hstack([T[x,y] for x in xs]) for y in ys]); n=2**z*256
    def ornek(X,Y):
        lo=X/k+C[1]; la=np.radians(Y/K+C[0]); px=(lo+180)/360*n-xs[0]*256-.5; py=(1-np.arcsinh(np.tan(la))/math.pi)/2*n-ys[0]*256-.5; return nd.map_coordinates(M,[py,px],order=1,mode='nearest')
    return ornek
z14,z11=tile(14),tile(11)
# yakın arazi ızgarası: 10 m, x -2600..2000, y -3000..1300
X0,X1,Y0,Y1,D=-2500,1900,-2900,1250,10; gx=np.arange(X0,X1+1,D); gy=np.arange(Y0,Y1+1,D); GX,GY=np.meshgrid(gx,gy); H=nd.gaussian_filter(z14(GX,GY),4)
# kıyı: deniz sağda
seg=[]
for w in W.values():
    if w.get('tags',{}).get('natural')=='coastline':
        P=[xy(n) for n in w['nodes'] if n in N]; seg+=[(P[i],P[i+1]) for i in range(len(P)-1)]
A=np.array([(a[0],a[1],b[0],b[1]) for a,b in seg]); 
def deniz(px,py):
    en=np.full(px.shape,1e18); s=np.zeros(px.shape)
    for a,b,c,d in A:
        ux,uy=c-a,d-b; L=ux*ux+uy*uy+1e-9; t=np.clip(((px-a)*ux+(py-b)*uy)/L,0,1); q=(px-a-t*ux)**2+(py-b-t*uy)**2; sg=ux*(py-b)-uy*(px-a); m=q<en-1e-6; en=np.where(m,q,en); s=np.where(m,sg,s)
    return s<0,np.sqrt(en)
DN,U=deniz(GX,GY); H=np.where(DN,-np.minimum(6,U*.2),np.minimum(np.maximum(H,2.2),U*.3))
zem=lambda x,y:float(nd.map_coordinates(H,[[(y-Y0)/D],[(x-X0)/D]],order=1,mode='nearest')[0])
print('arazi',H.shape,'bina zemini',round(zem(0,0),1),'m; deniz payı',round(DN.mean(),2))
def al(P): return sum(a*d-c*b for (a,b),(c,d) in zip(P,P[1:]+P[:1]))/2
BN=[]
for w in W.values():
    t=w.get('tags',{})
    if 'building' not in t: continue
    if any(n not in N for n in w['nodes']): continue
    P=[xy(n) for n in w['nodes'][:-1]]; a=al(P)
    if abs(a)<18 or len(P)<3: continue
    if a<0: P=P[::-1]
    cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P)
    if not(X0+40<cx<X1-40 and Y0+40<cy<Y1-40): continue
    r=random.Random(w['id']); bl=t.get('building:levels'); a=abs(a); ty=t['building']
    try: kat=float(bl)
    except Exception: kat=None
    if kat is None: kat=1 if a<45 else r.choice((2,3,3,4)) if a<110 else r.choice((4,4,5,5,5,6)) if a<420 else r.choice((5,6,7,8)) if a<900 else 4
    ozel=0
    if ty in('mosque',) or t.get('amenity')=='place_of_worship': ozel=1; kat=2
    elif ty in('school',) or t.get('amenity')=='school': kat=min(kat,4)
    if w['id']==1238873023: ozel=2; kat=4
    z=min(zem(*p) for p in P); BN.append([[round(v,2) for p in P for v in p],round(z,2),kat,ozel,w['id']%9973])
print('bina',len(BN))
G={'motorway':22,'trunk':20,'trunk_link':8,'primary':13,'primary_link':7,'secondary':11,'secondary_link':7,'tertiary':9,'residential':6.4,'living_street':5.5,'unclassified':6,'service':4,'pedestrian':5,'footway':2,'cycleway':2.4,'steps':2,'path':1.6}
Y=[];RY=[];PK=[];AG=[]
def ornekle(P,ad=9):
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        L=math.dist(a,b); n=max(1,int(L//ad)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(1,n+1)]
    return o
for w in W.values():
    t=w.get('tags',{}); P=[xy(n) for n in w['nodes'] if n in N]
    if len(P)<2: continue
    ic=[p for p in P if X0+30<p[0]<X1-30 and Y0+30<p[1]<Y1-30]
    if len(ic)<2: continue
    if t.get('highway') in G and t.get('tunnel')!='yes': Y.append([t['highway'],G[t['highway']],t.get('name',''),[round(v,1) for p in ornekle(ic) for v in p],1 if t.get('bridge') else 0])
    elif t.get('railway') in('rail','light_rail') and t.get('tunnel')!='yes': RY.append([round(v,1) for p in ornekle(ic) for v in p])
    elif (t.get('leisure') in('park','garden','pitch','playground') or t.get('landuse') in('grass','forest','cemetery','recreation_ground','village_green') or t.get('natural') in('wood','scrub','grassland')) and len(ic)>2 and w['nodes'][0]==w['nodes'][-1]: PK.append([t.get('leisure') or t.get('landuse') or t.get('natural'),[round(v,1) for p in ic for v in p]])
print('yol',len(Y),'ray',len(RY),'yeşil',len(PK),'ağaç düğümü',sum(n.get('tags',{}).get('natural')=='tree' for n in N.values()))
for n in N.values():
    if n.get('tags',{}).get('natural')=='tree': p=ll(n['lat'],n['lon']); AG.append([round(p[0],1),round(p[1],1)])
# uzak arazi (Adalar, kıyılar): 60 m
fx=np.arange(-12000,12001,80); fy=np.arange(-14500,9001,80); FX,FY=np.meshgrid(fx,fy); F=z11(FX,FY); 
Adalar=nd.gaussian_filter(F,.8); np.asarray(H,np.float32).tofile('s/h.bin'); np.asarray(Adalar,np.float32).tofile('s/uzak.bin'); print('uzak',F.shape,'güney en yüksek',F[:120].max())
DUR=[(n.get('tags',{}).get('name'),{q:v for q,v in n['tags'].items() if q in('station','railway','network','line','subway','train','operator')},[round(v) for v in ll(n['lat'],n['lon'])]) for n in N.values() if n.get('tags',{}).get('railway')=='station']; print(DUR)
json.dump(dict(X0=X0,Y0=Y0,D=D,nx=len(gx),ny=len(gy),fx0=-12000,fy0=-14500,fd=80,fnx=len(fx),fny=len(fy),bina=BN,yol=Y,ray=RY,yesil=PK,agac=AG),open('s/sahne.json','w'))
nm={}
for h,g,a,p,_ in Y:
    if a and h in('residential','living_street','tertiary','secondary','primary'):
        for i in range(0,len(p),2):
            q=math.hypot(p[i],p[i+1]); 
            if q<200 and q<nm.get(a,(999,))[0]: nm[a]=(round(q),h)
print(nm)
