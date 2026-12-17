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

# R2: register to a single grade and equal three-rise stair plan at 72 px/m.
# Only sample the original generated pixels, by the corresponding orthographic
# landmarks. No output depends on Blender geometry, any render, or painted masks.
def do(name, transform):
 p=Path(__file__).parent/f'{name}.png'
 v=np.asarray(Image.open(p))
 y,x=np.indices(v.shape[:2],dtype=np.float32)
 x,y=transform(x,y)
 h,w=v.shape[:2];i,j=np.floor(x).astype(int),np.floor(y).astype(int)
 u,t=(x-i)[...,None],(y-j)[...,None];i,j=i.clip(0,w-2),j.clip(0,h-2)
 z=(1-t)*((1-u)*v[j,i]+u*v[j,i+1])+t*((1-u)*v[j+1,i]+u*v[j+1,i+1])
 Image.fromarray(np.rint(z).astype(np.uint8)).save(p,optimize=True)
def mix(a,b,t):return a+(b-a)*t
def front(x,y):
 flank=np.clip(np.maximum(387-x,x-477),0,1)
 # Compress the border as the flanking plinth grade is lowered to 524.
 side=np.interp(y,[0,484,524,548,647],[0,484,516,548,647])
 # Orthographic nosings: the original center contains a spurious ledge at
 # y497. Skip that painted strip between the other unchanged source treads,
 # and register the remaining three nosings at y486, y499, y512.
 core=np.interp(y,[0,475,486,492,493,499,512,524,548,647],
     [0,475,483,490,499,505,515,524,548,647])
 return x,mix(core,side,flank)
def right(x,y):
 # Align the rear wall / rear eave and stair nosing x separately: they appear
 # in disjoint height bands in the generated side image.
 roof=np.interp(x,[0,228,432,634,675,863],[0,228,432,644,675,863])
 wall=np.interp(x,[0,185,340,468,582,612,643,863],[0,185,340,468,582,620,643,863])
 step=np.interp(x,[0,186,208,229,251,265,340,468,582,612,643,863],[0,185,215,235,247,265,340,468,582,620,643,863])
 x1=mix(roof,wall,np.clip((y-313)/28,0,1))
 x1=mix(x1,step,np.clip((y-460)/20,0,1))
 # A 0.525 floor and 0.175 risers yield nosings 511.4, 498.8 and 486.2.
 # At the landing, the highest stair joins the rest of the plinth flush.
 left=np.interp(y,[0,470,486.2,498.8,511.4,524,647],[0,470,494,503,514,524,647])
 slab=np.interp(y,[0,470,486.2,524,647],[0,470,487.8,524,647])
 body=mix(slab,left,np.clip((251-x)/.8,0,1))
 # The two planes of the generated gable use different vertical scales.
 # Register upper bands to symmetric paired eaves, without shifting windows.
 lift=np.interp(x,[0,228,275,300,360,432,460,500,580,634,863],
     [3,3,3,1,0,-1,-3,-4,-5,-5,-5])
 return x1,body+lift*np.clip((341-y)/14,0,1)
def top(x,y):
 # +Y is inland; roof edge -2.8 m at y525.6. The stair rises under the eave
 # at -2.8 m and does not add a third visible tread. Use only the lower
 # two original tread bands (generated breaks y539/555; no new painted pixels).
 x2=432+(x-432)*1.035
 roof=np.interp(y,[0,122,324,525,647],[0,119.8,324,523.7,647])
 stairs=np.interp(y,[0,525,526,547,568.5,647],[0,523.7,539.8,555.8,571,647])
 return np.where(y>=526,x2,x),np.where((y>=526)&(x>370)&(x<494),stairs,roof)
for face,fn in [('front',front),('right',right),('top',top)]:do(face,fn)
