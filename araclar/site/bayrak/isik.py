from PIL import Image,ImageEnhance
import numpy as np
def isik(im,golge=.55,parlak=1.10,renk=1.22):
    x=np.asarray(im).astype(np.float32)/255; l=x.mean(2,keepdims=True); x=x**(1-golge*(1-l)**1.3); x=np.clip(x*parlak,0,1); x=1-(1-x)**1.02
    return ImageEnhance.Color(Image.fromarray((x*255).astype(np.uint8))).enhance(renk)
