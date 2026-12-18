"""Make a one-draw palette from PixPal. No external images or generator pixels."""
import io
import numpy as np
from PIL import Image
def pack(raw):
    # Preserve the complete 128-square atlas and add 10 m of bonded brick.
    # 48 sample sites per metre: modules 250 mm × 83.3 mm.
    out={}
    for key in ['BaseColor','Emission','ORM']:
        pix=np.array(Image.open(io.BytesIO(raw[key])).convert('RGB'))
        tex=np.zeros((512,512,3),dtype=np.uint8)
        tex[:128,:128]=pix
        if key=='BaseColor':
            # Closest warm, nonmetallic palette ink which can supply the red masonry.
            sky=pix[63:95,16:48].astype(float)
            desired=np.array([184,94,66])
            error=sky-desired
            j,i=np.unravel_index(np.sum(np.where(error<0,25*error**2,error**2),2).argmin(),sky.shape[:2])
            ink=sky[j,i]
            rng=np.random.default_rng(181)
            y,x=np.indices((384,512))
            row=y//4
            shifted=x+(row%2)*6
            random_grade=rng.uniform(.92,1.08,(96,44))[row,shifted//12]
            wear=rng.normal(0,.018,(384,512))
            tint=desired/np.maximum(ink,1)
            brick=ink*np.minimum(1,tint)*(random_grade+wear)[:,:,None]
            mortar=(y%4==0)|(shifted%12==0)
            brick[mortar]=brick[mortar]*.78+np.array([209,174,130])*.22
            tex[128:]=np.rint(brick).clip(0,255)
        elif key=='ORM':
            tex[128:]=[255,226,0]
        buf=io.BytesIO()
        Image.fromarray(tex).save(buf,format='PNG',compress_level=9)
        out[key]=buf.getvalue()
    return out
