import sys,os; sys.path.insert(0,'.')
from isik import isik
from PIL import Image
g=isik(Image.open('b/galata_b.jpg').convert('RGB').resize((2000,1125),Image.LANCZOS)); g.save('docs/img/fon/istanbul.webp',quality=60,method=6)
g.crop((0,20,2000,470)).save('docs/img/fon/istanbul-bant.webp',quality=64,method=6)
d=Image.open('b/dik_b.jpg').convert('RGB').crop((0,925,2160,3840)); d=isik(d.resize((1080,int(1080*2915/2160)),Image.LANCZOS),.35,1.08,1.2); d.save('docs/img/fon/istanbul-dik.webp',quality=62,method=6); print('dik',d.size)
a=Image.open('bayrak.webp'); fr=[]
for n in range(a.n_frames): a.seek(n); fr.append(a.convert('RGBA').resize((270,188),Image.LANCZOS))
fr[0].save('docs/img/bayrak-k.webp',save_all=True,append_images=fr[1:],duration=75,loop=0,quality=48,method=4,alpha_quality=70)
os.system('cp bayrak.webp docs/img/bayrak.webp')
for f in ('fon/istanbul.webp','fon/istanbul-bant.webp','fon/istanbul-dik.webp','bayrak.webp','bayrak-k.webp'): print(f,os.path.getsize('docs/img/'+f)//1024,'KB')
