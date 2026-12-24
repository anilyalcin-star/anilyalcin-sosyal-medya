import numpy as np,cv2,os
from PIL import Image
A=np.load('A.npy'); al=A[...,3]>128; U=[];B=[]
for n in range(20,150,5):
    yy,xx=np.nonzero(al[n]); m=xx<260; yy,xx=yy[m],xx[m]; q=np.argmin(xx*.25+yy); U.append((xx[q],yy[q])); l=np.argmax(yy-xx*1.2); B.append((xx[l],yy[l]))
us,alt=np.median(U,0),np.median(B,0); aci=float(np.degrees(np.arctan2(us[0]-alt[0],alt[1]-us[1]))); boy=float(np.hypot(*(alt-us)))
M=cv2.getRotationMatrix2D((float(us[0]),float(us[1])),-aci,1); print('eğim',round(aci,1)); 
# dönüşümden sonra direk kenarı dik mi: iki işareti de dene
def dene(a):
    m=cv2.getRotationMatrix2D((float(us[0]),float(us[1])),a,1); return abs((m@np.array([alt[0],alt[1],1]))[0]-us[0])
a=min((aci,-aci),key=dene); print('kalan sapma',round(dene(a),2)); M=cv2.getRotationMatrix2D((float(us[0]),float(us[1])),a,1); M[0,2]+=14-us[0]; M[1,2]+=110-us[1]
def isle(x):
    e=cv2.erode(x[...,3],np.ones((3,3),np.uint8)).astype(np.float32)/255; e=cv2.GaussianBlur(e,(0,0),.7); return cv2.warpAffine(np.dstack([x[...,:3].astype(np.float32)*e[...,None],e*255]),M,(640,520))
P=[isle(x) for x in A]
# en iyi eş: gerçek kesikler üzerinde
k=np.stack([cv2.resize(p,(96,78),interpolation=cv2.INTER_AREA) for p in P]).reshape(len(P),-1)/255
en=sorted((float(np.abs(k[i:i+8]-k[j:j+8]).mean()),i,j) for i in range(0,60) for j in range(i+90,len(P)-8)); print([(round(e*1000,1),i,j) for e,i,j in en[:4]])
_,i0,j0=en[0]; N=8; D=P[i0+N:j0]
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[0:520,0:640].astype(np.float32)
g=lambda p:np.clip(p[...,3]*.5+p[...,1]*.5,0,255).astype(np.uint8)
def ak(a,b): return cv2.GaussianBlur(dis.calc(cv2.GaussianBlur(g(a),(0,0),4),cv2.GaussianBlur(g(b),(0,0),4),None),(0,0),9)
kay=lambda p,f:cv2.remap(p,xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR)
G=[]
for t in range(N):
    a_,b_=P[j0+t],P[i0+t]; q=(t+1)/(N+1); q=q*q*(3-2*q); G.append((1-q)*kay(a_,ak(b_,a_)*q)+q*kay(b_,ak(a_,b_)*(1-q)))
D=D+G; D=D[::2]; print('kare',len(D))
mx=np.max([d[...,3] for d in D],0)>20; Y,X=np.nonzero(mx); y0,y1,x1=max(0,Y.min()-3),min(520,Y.max()+4),min(640,X.max()+4); W=380; H=int(round((y1-y0)/x1*W)); fr=[]
for d in D:
    q=cv2.resize(d[y0:y1,:x1],(W,H),interpolation=cv2.INTER_AREA); e=q[...,3:]; fr.append(Image.fromarray(np.dstack([np.clip(np.where(e>1,q[...,:3]/np.maximum(e,1)*255,0),0,255),e]).astype(np.uint8)))
print('kutu',W,H,'direk x',round(14/x1,4),'üst',round((110-y0)/(y1-y0),4),'alt',round((110-y0+boy)/(y1-y0),4))
fr[0].save('bayrak.webp',save_all=True,append_images=fr[1:],duration=75,loop=0,quality=50,method=4,alpha_quality=70); fr[len(fr)//2].save('bayrak-kare.png'); print(os.path.getsize('bayrak.webp')//1024,'KB')
T=Image.new('RGB',(6*250,4*215),(60,130,180)); s=len(fr); L=[int(v) for v in np.linspace(0,s-9,16)]+list(range(s-6,s))+[0,1]
for n,v in enumerate(L): f=fr[v].resize((246,int(246*H/W))); T.paste(f,((n%6)*250,(n//6)*215),f)
T.save('W.jpg',quality=88)
