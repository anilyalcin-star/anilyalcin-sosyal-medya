import numpy as np,cv2,glob
from scipy import ndimage as nd
F=sorted(glob.glob('kr/*.png')); C=[cv2.imread(f)[...,::-1].astype(np.float32) for f in F]
def kirmizi(c):
    m=c[...,1:].min(2); return ((236-m)/(116)>.5)&(c[...,0]-m>40)
def enb(k):
    L,n=nd.label(k); return k if n<2 else L==(1+int(np.argmax(nd.sum(k,L,range(1,n+1)))))
R=[enb(kirmizi(c)) for c in C]; sol=np.full(500,9999)
for r in R:
    x=np.where(r.any(1),r.argmax(1),9999); sol=np.minimum(sol,x)
y=np.nonzero(sol<9999)[0]; ust,altt=y.min(),y.max(); print('bayrak satırları',ust,altt)
A=[]
for c,r in zip(C,R):
    m=c.min(2); pts=cv2.findNonZero(r.astype(np.uint8)); h=np.zeros(r.shape,np.uint8); cv2.fillConvexPoly(h,cv2.convexHull(pts),1)
    X=np.arange(750)[None,:]; sag=X>=(np.where(sol<9999,sol,9999)[:,None])
    kumas=(m<251.5)&(h>0)&sag; k=enb(nd.binary_opening(kumas|r,iterations=1)|r); k=nd.binary_fill_holes(nd.binary_closing(k,iterations=4)|k)&(h>0)&sag
    a=cv2.GaussianBlur(k.astype(np.float32),(0,0),.9); yum=np.clip((252-c[...,1:].min(2))/120,0,1); kenar=k&~nd.binary_erosion(k,iterations=2); a=np.where(kenar&(c[...,0]-m>25),np.maximum(yum,.35)*np.minimum(1,a*1.3),a); a=np.where(nd.binary_erosion(k,iterations=2),1,a)
    u=np.where(a[...,None]>.03,(c-(1-a[...,None])*255)/np.maximum(a[...,None],.03),0); A.append(np.dstack([np.clip(u,0,255),np.clip(a,0,1)*255]).astype(np.uint8))
A=np.stack(A); np.save('A.npy',A)
k=np.stack([cv2.resize(x,(94,62),interpolation=cv2.INTER_AREA).astype(np.float32)*np.array([.4,.4,.4,1]) for x in A]).reshape(len(A),-1)
en=sorted((float(np.abs(k[i]-k[j]).mean()),i,j) for i in range(8,len(A)-90) for j in range(i+90,len(A)-6)); print(en[:3], sorted((float(np.abs(k[i]-k[j]).mean()),i,j) for i in range(8,60) for j in range(i+60,165))[:3])
from PIL import Image
T=Image.new('RGB',(6*300,4*205),(30,110,170))
for n,i in enumerate(np.linspace(0,len(A)-1,24).astype(int)): im=Image.fromarray(A[i]).resize((296,197)); T.paste(im,((n%6)*300,(n//6)*205),im)
T.save('A.jpg',quality=88)
