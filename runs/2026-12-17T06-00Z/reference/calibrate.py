from PIL import Image
import numpy as np
import math
from pathlib import Path
im=Image.open(Path(__file__).parent/'generated-orthographic-atlas.png').convert('RGBA')
def warp(name, crop, xanchors, yanchors):
 v=np.asarray(im.crop(crop)); w,h=864,648
 xout,xin=zip(*xanchors); yout,yin=zip(*yanchors)
 m=np.dstack(np.meshgrid(np.interp(np.arange(w),xout,xin,left=-2,right=-2), np.interp(np.arange(h),yout,yin,left=-2,right=-2))).astype(np.float32)
 x,y=m[:,:,0],m[:,:,1]; xi,yi=np.floor(x).astype(int),np.floor(y).astype(int)
 u=(x-xi)[...,None]; t=(y-yi)[...,None]
 xi=xi.clip(0,v.shape[1]-2);yi=yi.clip(0,v.shape[0]-2)
 z=np.rint((1-t)*((1-u)*v[yi,xi]+u*v[yi,xi+1])+t*((1-u)*v[yi+1,xi]+u*v[yi+1,xi+1])).astype(np.uint8)
 z[(x<0)|(y<0)]=0
 c=Image.fromarray(z); c.save(Path(__file__).parent/f'{name}.png',optimize=True)
 print(name,c.getchannel('A').getbbox())
src=np.array(im); base=src.copy()
for y in range(177,324):
 row=src[y,0:825]; xx=np.where(row[:,3]>31)[0]
 if len(xx)>500:
  left,right=xx.min(),xx.max()
  scales=np.linspace(left,right,790)
  for ch in range(4):base[y,13:803,ch]=np.interp(scales,np.arange(825),row[:,ch])
  base[y,:13]=0;base[y,803:825]=0
im=Image.fromarray(base)
# 72 px/m, front x right / z up with z=0 at y524.
warp('front',(0,0,825,724),[(102,0),(122,13),(432,408),(742,803),(760,824)],[(198,150),(214,177),(317,320),(492,516),(524,577),(546,610)])
# Side image right points to house rear (positive Y); Y=0 at x432.
warp('right',(825,0,1411,724),[(157,0),(184,14),(230,46),(432,331),(634,560),(654,585)],[(199,145),(214,164),(317,320),(492,513),(524,563),(546,596)])
# Top x right and rear up; front edge Y=-2.8 at y526, ridge Y=0 at y324.
warp('top',(1411,0,2172,724),[(106,11),(122,31),(432,386),(742,741),(760,760)],[(102,104),(122,133),(324,344),(526,557),(571,608),(600,644)])
