"""Fictional Sylhet Bangla Baton study. Metric Z-up source; author Y inland. Licensed palette hashes pinned."""
from pathlib import Path
from math import cos,sin,tau
import json,random,os
from mesh import Mesh,BASE
from roof_coat import rib_count,zinc
X,YF,YB=4.30,-2.13,3.62
F,T,TURN=.48,.14,.07
ENTRY,HEAD,CORE=2.97,2.955,3.36
EX,EY,EH,RH=5.03,4.10,3.376,5.83
PLINTH_FRONT=-3.77
STAIR_FRONT=PLINTH_FRONT-.90
RIDGE=1.13
RUN_X=EX-RIDGE
WINDOWS=[
 ("front",(-3.36,-1.71,1.71,3.36)),("right",(-.65,2.28)),
 ("back",(-3.36,-1.71,0,1.71,3.36)),("left",(-.65,2.28))]
POSTS=[-4.385,-2.60,-.84,.84,2.60,4.385]
BEAM_Z=3.36
BEAM_T=3.49
RETURN_Z=3.055
INK={
 'riser':'6e6052','riser2':'786957','riser3':'81715d','stairNose':'b09d81','tread0':'8d7a64','tread1':'a18c72','tread2':'ae9a80','rain':'634d43','rainLip':'846a58','stone':'695c53','stone2':'7c6c60','landing':'9b8a73','mortar':'8e685c','brick0':'824b39','brick1':'9d5b43','brick2':'a36348','brick3':'a77056','brick4':'83594b',
 'lime':'eee5d0','limeShade':'d7ccb1','warm':'d8bfa0','pale':'e7d7b6','plaster':'d6c6ab','groundSeal':'3b342e',
 'frame':'4f3125','edge':'684435','timber':'5e3929','stile':'744b36','rail':'815740','panel':'7b5036','panel2':'8b5d44','dark':'503228','hinge':'646365','brass':'988468',
 'teal':'437f78','sunSL':'5a8e80','shadowSL':'3a746a','trim':'3f6862',
 'roof0':'71412f','roof1':'8b503a','roof2':'814533','roof3':'643a2b','ridge':'744730','flashing':'94654a','under':'624237','bracket':'795947',
}
FINISH=os.environ.get('SURMA_ROOF_FINISH','slate')
assert FINISH in {'oxide','slate'}
if FINISH=='slate':
 INK.update(dict(roof0='51565a',roof1='545b5f',roof2='5b6369',roof3='5e666d',
                 ridge='49555c',flashing='727d84',under='424950',
                 rain='474c4d',rainLip='657072'))

def paint(m):
 for k,v in INK.items():m.tint(k,v,k.startswith('roof') or k in ('ridge','under','hinge','brass','flashing','rain','rainLip'))
 # Oxidation stays within the supplied atlas; no procedural textures or extra maps.
 shades=((-11,-12,-11),(-6,-6,-5),(0,0,0),(5,5,6),(10,11,12)) if FINISH=='slate' else ((-17,-13,-9),(-9,-7,-4),(0,0,0),(9,5,3),(16,13,10))
 for i in range(4):
  rgb=tuple(bytes.fromhex(INK[f'roof{i}']))
  for j,ds in enumerate(shades):
   v=''.join(f'{max(0,min(255,c+d)):02x}' for c,d in zip(rgb,ds))
   m.tint(f'roof{i}w{j}',v,True)
def rh(x,y):
 return EH+(RH-EH)*min((EX-abs(x))/RUN_X,(EY-abs(y))/EY)

def base(m, lod):
 m.part('Raised masonry plinth, entry steps, continuous finished floor')
 b=m.box
 if lod<2:
  b(-4.63,4.63,PLINTH_FRONT,3.72,0,.381,'stone')
  b(-4.63,4.63,PLINTH_FRONT,3.72,.381,.45,'stone2')
  b(-4.63,4.63,PLINTH_FRONT,3.72,.45,.48,'landing')
 else:b(-4.63,4.63,PLINTH_FRONT,3.72,0,.48,'stone2')
 for k in range(3):
  yf=STAIR_FRONT+.30*k
  z=.16*(k+1)
  if lod<=1:
   m.prism([(-.73,yf,0),(.73,yf,0),(.73,yf+.30,0),(-.73,yf+.30,0)],(0,0,z-.021),'landing',{0:['riser','riser2','riser3'][k]})
   ym=yf+.028
   for lo,hi,ink in ((yf,ym,'stairNose'),(ym,yf+.30,f'tread{k}')):
    m.prism([(-.73,lo,z-.021),(.73,lo,z-.021),(.73,hi,z-.021),(-.73,hi,z-.021)],(0,0,.021),ink)
  else:m.prism([(-.73,yf,0),(.73,yf,0),(.73,yf+.30,0),(-.73,yf+.30,0)],(0,0,z),'landing',{0:'riser'})

def open_dims(kind,u,side):
 if kind=='window':return (u-.51,u+.51,1.59,2.79)
 if kind=='vent':return (u-.48,u+.48,2.40,2.87)
 if kind=='door':return (-.63,.63,F,ENTRY)
 if kind=='transom':return (-.63,.63,3.00,3.345)
 assert False

class Wall:
 def __init__(self,m,side,lod):
  self.m,self.side,self.lod=m,side,lod
  self.long=side in ('front','back')
  self.bound=(-X,X) if self.long else (YF+T,YB-T)
  self.rng=random.Random(10820+[k for k,v in WINDOWS].index(side))
  self.brick=1.585
 def p(self, u,v,z):
  return {'front':(u,YF+v,z),'back':(u,YB-v,z),'right':(X-v,u,z),'left':(-X+v,u,z)}[self.side]
 def box(self, l,r,v0,v1,b,t,ink):
  if r-l<1e-5 or t-b<1e-5:return
  p=self.p
  self.m.prism([p(l,v0,b),p(r,v0,b),p(r,v1,b),p(l,v1,b)],(0,0,t-b),ink)
 def pane(self,l,r,v,b,t,ink):
  if r-l<1e-5 or t-b<1e-5:return
  p=self.p
  corners=[p(l,v,b),p(r,v,b),p(r,v,t),p(l,v,t)]
  self.m.face(corners[::-1] if self.side in ('left','back') else corners,ink)
 def roof_z(self,u,v):
  x,y,z=self.p(u,v,0)
  return rh(x,y)-.053
 def infill(self,l,r):
  p=self.p
  breakers=[l,r]
  for v in (0,T):
   if self.long:
    _,y,_=p(0,v,0)
    k=EX-(EY-abs(y))*RUN_X/EY;breakers.extend(x for x in (-k,k) if l<x<r)
   else:
    x,_,_=p(0,v,0)
    k=EY-(EX-abs(x))*EY/RUN_X;breakers.extend(y for y in (-k,k) if l<y<r)
  cuts=sorted(set(breakers))
  for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
   q=[p(a,0,CORE),p(b,0,CORE),p(b,T,CORE),p(a,T,CORE)]
   u=[(x,y,self.roof_z(b if j in (1,2) else a,T if j>=2 else 0)) for j,(x,y,z) in enumerate(q)]
   if self.side in ('left','back'):q=q[::-1];u=u[::-1]
   self.m.face([q[0],q[1],u[1],u[0]],'lime')
   self.m.face([q[2],q[3],u[3],u[2]],'plaster')
   # The reverse side is closed at the foundation of this filler.
   self.m.face(q[::-1],'timber')
   if i==0:self.m.face([q[3],q[0],u[0],u[3]],'plaster')
   if i==len(cuts)-2:self.m.face([q[1],q[2],u[2],u[1]],'plaster')
   for j in (1,2):self.m.face([u[0],u[j],u[j+1]],'plaster')
 def louver(self,l,r,b,t,kind,collider):
  m=self.m;p=self.p
  if collider:
   self.box(l,r,0,T,b,t,'teal')
   return
  openingkind=kind in ('door','transom')
  w=.066 if kind in ('door','window') else .050
  def surround(p,q,ink='frame'):
   # Frame lies in the wall cut, not across the glassless opening.
   out=-.041 if kind=='window' else -.029
   self.box(l,l+w,out,.10,b,t,ink)
   self.box(r-w,r,out,.10,b,t,ink)
   if kind!='door':self.box(l+w,r-w,out-.012,.10,b,b+w,ink)
   self.box(l+w,r-w,out,.10,t-w,t,ink)
  # The exact front door edges are formed by jamb plates outside the clear hole.
  if kind=='door':
   self.box(l-.044,l+.003,-.063,.08,b+.0008,t-.015,'edge')
   self.box(r-.003,r+.044,-.063,.08,b+.0008,t-.015,'edge')
   self.box(l+.003,r-.003,-.063,.08,t-.014,t,'edge')
   return
  surround(l,r,'teal' if kind in ('vent','transom') else 'trim')
  self.box(-.025+(l+r)/2,.025+(l+r)/2,-.047,.066,b+w,t-w,'trim')
  a,b1=b+w,t-w
  nm=([8,5,2][min(self.lod,2)] if kind=='window' else [4,3,2][min(self.lod,2)])
  for i in range(nm):
   z=a+(b1-a)*i/nm
   step=(b1-a)/nm
   for j,(left,right) in enumerate(((l+w,(l+r)/2-.025),((l+r)/2+.025,r-w))):
    anchors=[p(left,-.024,z+.023),p(right,-.024,z+.023),p(right,.061,z+step*.76),p(left,.061,z+step*.76)]
    ink=('teal','sunSL','shadowSL')[(i+j)%3]
    if self.lod==0:m.prism(anchors,(0,0,.016),ink,omit_sides=(1,3))
    else:m.face(anchors[::-1] if self.side in ('back','left') else anchors,ink)
 def normal(self):
  m=self.m;b=self.box
  l,r=self.bound
  row=dict(WINDOWS)[self.side]
  openings=[(*open_dims('vent' if self.side=='back' and u==0 else 'window',u,self.side),'vent' if self.side=='back' and u==0 else 'window') for u in row]
  if self.side=='front':openings.extend([(*open_dims('door',0,self.side),'door'),(*open_dims('transom',0,self.side),'transom')])
  m.part(self.side.title()+' lime-bamboo infill and shutters')
  if self.lod==3:
   openings=[w for w in openings if w[-1]=='door']
  if self.lod==2:
   self.box(l,r,0,T,F,self.brick,'mortar')
   self.box(l,r,0,T,self.brick,CORE,'lime')
   self.infill(l,r)
   self.pane(l,r,-.024,3.14,CORE,'timber')
   for a,c,z0,z1,k in openings:
    if k=='door':continue
    self.pane(a,c,-.027,z0,z1,'trim')
    mid=(a+c)/2
    for A,C in [(a+.048,mid-.020),(mid+.020,c-.048)]:
     self.pane(A,C,-.031,z0+.05,z1-.05,'teal')
     for i in (1,2,3):
      v=z0+.05+(z1-z0-.10)*i/4
      self.pane(A,C,-.036,v,v+.022,'sunSL')
   return
  intervals=sorted(set([l,r]+[x for a,c,z0,z1,k in openings for x in (a,c)]))
  heights=sorted(set([F,self.brick,CORE]+[z for x,y,z0,z1,k in openings for z in (z0,z1)]))
  active=lambda x,z: l<x<r and F<z<CORE and not any(a<x<c and z0<z<z1 for a,c,z0,z1,k in openings)
  cols=list(zip(intervals,intervals[1:]))
  p=self.p
  for a,c in cols:
   t=(a+c)/2
   span=[o for o in openings if o[0]<=a+1e-8 and o[1]>=c-1e-8]
   for z0,z1 in zip(heights,heights[1:]):
    z=(z0+z1)/2
    if not active(t,z):continue
    ink='mortar' if z1<=self.brick else 'lime'
    self.pane(a,c,0,z0,z1,ink)
    # The reverse panel uses the true interior outward normal.
    self.pane(c,a,T,z0,z1,'plaster')
    for j,(u,d) in enumerate(((a,-.00001),(c,.00001))):
     if active(u+d,z):continue
     q=[p(u,0,z0),p(u,T,z0),p(u,T,z1),p(u,0,z1)]
     if (j==0)!=(self.side in ('left','back')):q=q[::-1]
     self.m.face(q,'plaster')
    for j,(h,d) in enumerate(((z0,-.00001),(z1,.00001))):
     if active(t,h+d) or abs(h-F)<1e-8 or abs(h-CORE)<1e-8:continue
     q=[p(a,0,h),p(c,0,h),p(c,T,h),p(a,T,h)]
     if (j==0)!=(self.side in ('left','back')):q=q[::-1]
     self.m.face(q,'plaster')
   # Render the true half-height rough brick in warm low-frequency tones.
   if self.lod==0 and not any(o[-1]=='door' for o in span):
    j0=int((a+4.5)/.24)-2
    for j in range(7):
     z=F+(self.brick-F)*j/7
     start=-4.5+j0*.24-(j%2)*.12
     for q in range(45):
      x=start+.24*q
      xx=max(a,x+.004);yy=min(c,x+.234)
      if yy-xx>.01:self.pane(xx,yy,-.0025,z+.005,z+(self.brick-F)/7-.004,self.rng.choice(['brick0','brick1','brick2','brick2','brick3','brick4']))
      if x>c:break
  self.infill(l,r)
  if self.lod<=2:
   # Plain continuous perimeter ring beam; avoid covering the entry/transom.
   if self.side=='front':
    b(l,-.633,-.025,0,3.16,CORE,'timber')
    b(.633,r,-.025,0,3.16,CORE,'timber')
   else:b(l,r,-.025,0,3.16,CORE,'timber')
  if self.lod<=1:
   postcoords=([l+.071,-2.60,-.84,.84,2.60,r-.071] if self.long else [l+.071,-1.23,-.075,.68,1.71,2.85,r-.071])
   m.part(self.side.title()+' continuous seated exterior timber studs')
   for u in postcoords:
    assert l<=u-.044<u+.044<=r
    # Studs seat directly on the plinth and overlap the structural wall, never hover in front of it.
    b(u-.044,u+.044,-.030,.009,F,3.16,'timber')
   m.part(self.side.title()+' timber rails between studs')
   for a,c in zip([l]+[u+.0428 for u in postcoords],[u-.0428 for u in postcoords]+[r]):
    a,c=max(a,l+.0012),min(c,r-.0012)
    for railz,thick in [(self.brick-.037,.082),(2.807,.045)]:
     if self.side=='front' and a<.636 and c>-.636:continue
     if self.side=='back' and a<.49 and c>-.49 and railz>2.0:continue
     b(a,c,-.021,.004,railz,railz+thick,'edge')
   # Short frame meets the lintel rail without running over its opening.
   m.part(self.side.title()+' glassless shutter frames')

  for a,c,z0,z1,k in openings:
   self.louver(a,c,z0,z1,k,self.lod==3 and k!='door')

def cylinder(m,x,y,z,r,h,ink,n=8,bore=0.):
 loop=lambda radius,z1:[(x+radius*cos(tau*i/n),y+radius*sin(tau*i/n),z1) for i in range(n)]
 lo=loop(r,z)
 if bore==0.:
  m.prism(lo,(0,0,h),ink);return
 hi=loop(r,z+h);inner=loop(bore,z);top=loop(bore,z+h)
 for i in range(n):
  j=(i+1)%n
  m.face([lo[i],lo[j],hi[j],hi[i]],ink)
  m.face([inner[j],inner[i],top[i],top[j]],ink)
  m.face([top[i],hi[i],hi[j],top[j]],ink)
  m.face([inner[j],lo[j],lo[i],inner[i]],ink)

def entry(m,lod,state=False):
 piv=[]
 for sign,name in ((-1,'Entry left leaf'),(1,'Entry right leaf')):
  m.part(name)
  a,c=sorted((sign*.0075,sign*.619))
  rear=YF+.039;front=YF-.010
  m.box(a,c,front,rear,F+.009,HEAD-.001,'timber')
  if lod==0:
   for x0,x1 in [(a,a+.072),(c-.072,c)]:
    m.box(x0,x1,front-.013,front,F+.02,HEAD-.006,'stile')
   for z0,z1 in [(F+.017,F+.13),(1.39,1.49),(HEAD-.113,HEAD-.007)]:
    m.box(a+.072,c-.072,front-.011,front,z0,z1,'rail')
   for z0,z1 in [(F+.131,1.385),(1.496,HEAD-.118)]:
    for j in range(4):
     L=a+.076+j*(c-a-.156)/4
     m.face([(L,front-.001,z0),(L+(c-a-.156)/4-.004,front-.001,z0),(L+(c-a-.156)/4-.004,front-.001,z1),(L,front-.001,z1)],'panel' if j%2 else 'panel2')
   # Each 3 mm-deep mortise seats its mounting plate into solid leaf timber;
   # the handle body overlaps the plate by a second 5 mm independently.
   center=sign*.075
   pad=[[front-.025,front-.010],[rear-.003,rear+.014]]
   grip=[[front-.042,front-.020],[rear+.009,rear+.029]]
   for (y0,y1),(g0,g1) in zip(pad,grip):
    m.box(center-.023,center+.023,y0,y1,1.40,1.47,'brass')
    m.box(center-.010,center+.010,g0,g1,1.415,1.460,'dark')
   for z in (.75,1.72,2.65):
    cylinder(m,sign*.616,rear+.012,z+.012,.0078,.020,'hinge',bore=.0045)
    u,v=sorted((sign*.592,sign*.617))
    m.box(u,v,rear-.002,rear+.007,z+.013,z+.031,'hinge')
  if lod!=3:piv.append(dict(name=name,pivot=[sign*.616,F,-(rear+.012)],degreesOpenY=-sign*90))
 if lod==0:
  m.part('Fixed entry hinge cheeks')
  for s in (-1,1):
   for z in (.75,1.72,2.65):
    for zs in (z,z+.034):
     cylinder(m,s*.616,YF+.051,zs,.0078,.01,'hinge',bore=.0045)
     x0,x1=sorted((s*.621,s*.640))
     m.box(x0,x1,YF+.049,YF+.058,zs+.001,zs+.009,'hinge')
    cylinder(m,s*.616,YF+.051,z-.004,.0032,.051,'brass')
    cylinder(m,s*.616,YF+.051,z-.005,.0047,.002,'brass')
    cylinder(m,s*.616,YF+.051,z+.046,.0047,.002,'brass')
 return piv

def room_hardware(m,s,h,hs,latch,move):
 def part(a,b,q0,q1,z0,z1,ink):
  x0,x1=sorted((s*a,s*b));y0,y1=sorted((h+hs*q0,h+hs*q1))
  m.box(x0,x1,y0,y1,z0,z1,ink)
 for z in (.818,2.134):
  if move:
   cylinder(m,s*1.029,h,z+.026,.0084,.021,'hinge',6,bore=.0042)
   part(1.020,1.027,.002,.052,z+.027,z+.045,'hinge')
  else:
   cylinder(m,s*1.029,h,z,.0084,.024,'hinge',6,bore=.0042)
   part(1.024,1.037,-.040,-.002,z+.002,z+.021,'hinge')
   cylinder(m,s*1.029,h,z-.001,.00375,.050,'dark',6)
   cylinder(m,s*1.029,h,z+.047,.0055,.0018,'hinge',6)
 if move:
  for a,b,u,v in ((.969,.983,.943,.974),(1.019,1.033,1.028,1.059)):
   part(a,b,latch-.074,latch-.028,1.383,1.483,'hinge')
   part(u,v,latch-.067,latch-.041,1.423,1.449,'dark')
   c,d=(u+.002,u+.015) if a<1. else (v-.015,v-.002)
   part(c,d,latch-.133,latch-.058,1.427,1.446,'dark')
  part(.989,1.014,latch-.032,latch-.008,1.421,1.452,'hinge')
 else:
  part(.985,1.020,latch-.002,latch+.004,1.396,1.419,'hinge')
  part(.985,1.020,latch-.002,latch+.004,1.455,1.478,'hinge')
  part(.984,.992,latch-.002,latch+.004,1.419,1.455,'dark')
  part(1.017,1.022,latch-.002,latch+.004,1.419,1.455,'dark')

def inside(m,lod):
 # Four rooms on either side of continuous central hall, doors recess into the rooms.
 b=m.box
 p=[]
 wall=.14
 for s in (-1,1):
  a,c=sorted((s*.93,s*1.07))
  m.part(('West' if s==-1 else 'East')+' hall partition')
  if lod!=3:
   for lo,hi in [(YF+T,-1.33),(-.41,1.04),(1.96,YB-T)]:
    b(a,c,lo,hi,F,3.27,'plaster')
   for lo,hi in [(-1.33,-.41),(1.04,1.96)]:
    b(a,c,lo,hi,2.53,3.27,'limeShade')
    b(a,c,lo,lo+.014,F,2.53,'edge')
    b(a,c,hi-.014,hi,F,2.53,'edge')
   b(a,c,YF+T,YB-T,3.27,3.33,'timber')
  else:
   # Same door holes in the collision proxy.
   for lo,hi in [(YF+T,-1.316),(-.424,1.054),(1.946,YB-T)]:
    b(a,c,lo,hi,F,3.33,'plaster')
   for lo,hi in [(-1.316,-.424),(1.054,1.946)]:
    b(a,c,lo,hi,2.53,3.33,'limeShade')
  a,c=sorted((s*1.07,s*(X-T)))
  m.part(('West' if s==-1 else 'East')+' cross room timber partition')
  b(a,c,.47,.61,F,3.33,'plaster')
  for i,(lo,hi) in enumerate([(-1.316,-.424),(1.054,1.946)]):
   name=('West' if s==-1 else 'East')+f' room {i+1} leaf'
   m.part(name)
   a,c=sorted((s*.978,s*1.023))
   b(a,c,lo+.011,hi-.009,F+.009,2.518,'panel')
   h=lo+.012 if i==0 else hi-.012
   p.append(dict(name=name,pivot=[s*1.029,F,-h],degreesOpenY=(-s if i==0 else s)*90))
   if lod!=0:continue
   # Keep the full moving leaf separate from its fixed jamb hardware.
   for xx in (a-.006,c):
    for y0,y1 in ((lo+.020,lo+.092),(hi-.096,hi-.018)):
     b(xx,xx+.006,y0,y1,F+.030,2.490,'stile')
    for z0,z1 in ((F+.030,F+.117),(1.389,1.474),(2.397,2.490)):
     b(xx,xx+.006,lo+.092,hi-.096,z0,z1,'rail')
   hs=1 if i==0 else -1
   latch=abs((hi if i==0 else lo)-h)
   room_hardware(m,s,h,hs,latch,True)
   m.part(name.replace(' leaf',' fixed jamb hardware'))
   room_hardware(m,s,h,hs,latch,False)
 return p

def seat_rafter(m,x):
 w=.0325
 p,q=x-w,x+w
 y0,y1=-4.045,YF
 k=lambda u:-EY+(EX-abs(u))*EY/RUN_X
 cuts=[(y0,y0)]
 split=[y0<k(u)<y1 for u in (p,q)]
 assert split[0]==split[1]
 if all(split):cuts.append((k(p),k(q)))
 cuts.append((y1,y1))
 for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
  xy=[(p,a[0]),(q,a[1]),(q,b[1]),(p,b[0])]
  top=[(u,v,rh(u,v)-.046) for u,v in xy]
  bot=[(u,v,z-.069) for u,v,z in top]
  m.face(top,'bracket')
  m.face(bot[::-1],'bracket')
  for j in (0,1,2,3):
   # A miter has joined wall surfaces and no hidden cap at the joint.
   if (j==0 and i!=0) or (j==2 and i!=len(cuts)-2):continue
   n=(j+1)%4
   m.face([bot[j],bot[n],top[n],top[j]],'bracket')

def veranda(m,lod):
 m.part('Full-length veranda posts, bearing beam and raised ties')
 b=m.box
 for x in POSTS:
  outer=abs(x)==POSTS[-1]
  s=.056 if outer else .071
  g0,g1=-3.47-s,-3.47+s
  b(x-.071,x+.071,g0,g1,F,BEAM_Z,'timber')
  if lod==0:
   b(x-.090,x-.071,g0-.008,g1+.008,F,.655,'edge')
   b(x+.071,x+.090,g0-.008,g1+.008,F,.655,'edge')
   b(x-.071,x+.071,g0-.008,g0,F,.655,'edge')
   b(x-.071,x+.071,g1,g1+.008,F,.655,'edge')
  if lod==0:
   for sign in (-1,1):
    if (x==POSTS[0] and sign<0) or (x==POSTS[-1] and sign>0):continue
    m.beam((x+sign*.064,-3.47,BEAM_Z-.32),(x+sign*.35,-3.47,BEAM_Z+.009),.066,.07,'bracket')
 b(-4.52,4.52,-3.57,-3.37,BEAM_Z,BEAM_T,'edge')
 m.part('Raised rafter ties on veranda face beam')
 for x in POSTS:
  h=rh(x,-3.47)-(.098 if lod<=1 else .060)
  b(x-.051,x+.051,-3.52,-3.42,BEAM_T,h,'timber')
 m.part('Bearing veranda return posts and low end headers')
 for x in (POSTS[0],POSTS[-1]):
  b(x-.063,x+.063,-3.242,-3.148,F,RETURN_Z+.024,'timber')
  sign=1 if x>0 else -1
  a,c=sorted((sign*(X-.022),sign*(abs(x)+.070)))
  b(a,c,-3.379,YF+.064,RETURN_Z,BEAM_T-.005,'edge')
 if lod<=1:
  m.part('Veranda rafters meet the continuous roof slope')
  for x in POSTS:seat_rafter(m,x)

def rainwater(m,lod):
 if lod==3:return
 m.part('Open front eave gutter and two outward spill spouts')
 if lod==2:
  def edge(x):
   z=3.278-abs(x)*.026/4.80
   return [(x,-4.218,z),(x,-4.078,z),(x,-4.078,z+.098),(x,-4.218,z+.073)]
  for x0,x1 in ((-4.80,0.),(0.,4.80)):
   a,b=edge(x0),edge(x1)
   for k in range(4):
    j=(k+1)%4
    m.face([a[k],a[j],b[j],b[k]],'rainLip' if k==2 else 'rain')
   if x0<0:m.face(a[::-1],'rain')
   if x1>0:m.face(b,'rain')
  return
 y0,y1=-4.213,-4.057
 def section(x,z):
  return [[(x,y0,z),(x,y1,z),(x,y1,z-.009),(x,y0,z-.009)],
          [(x,y0,z),(x,y0+.008,z),(x,y0-.006,z+.066),(x,y0-.014,z+.066)],
          [(x,y1-.008,z),(x,y1,z),(x,y1+.033,z+.121),(x,y1+.025,z+.121)]]
 for s in (-1,1):
  # One continuous open collector slopes by 0.54% toward each end.
  for j,fig in enumerate(section(0.,3.278)):m.prism(fig,(s*4.80,0,-.026),'rain' if j!=1 else 'rainLip',omit_sides=())
  for j,fig in enumerate(section(s*4.80,3.252)):m.prism(fig,(s*.189,-.061,-.051),'rain' if j!=1 else 'rainLip',omit_sides=())
 if lod==0:
  m.part('Under-eaves gutter support straps')
  for x in (-4.52,-3.0,-1.5,0.,1.5,3.,4.52):
   z=3.278-abs(x)*.026/4.80
   m.beam((x,-4.03,z+.117),(x,-4.186,z+.003),.025,.014,'rain')

def shell_roof(m,lod):
 m.part('Four-way corrugated hipped roof')
 coated=set()
 for q in range(4):
  lon=q%2==0
  width=EX if lon else EY
  run=EY if lon else RUN_X
  skin=[]
  depth=lambda u:min(run,(width-abs(u))*run/(RUN_X if lon else EY))
  def p(u,d,lift=0.):
   x,y=[(u,-EY+d),(EX-d,u),(-u,EY-d),(-EX+d,-u)][q]
   return (x,y,EH+(RH-EH)/run*d+lift)
  kk=[-RIDGE,RIDGE] if lon else [0.]
  n=rib_count(width,q) if lod==0 else 1
  mids=[(-width+(i+.5)*2*width/n) for i in range(n)] if lod==0 else []
  cuts=sorted(set([-width+2*width*i/n for i in range(n+1)]+mids+kk))
  def raised(x):
   if lod==0:
    a=((x+width)*n/(width*2))%1
    return (.010 if q%2 else .013)*(1-abs(2*a-1))
   return 0.
  under=[p(-width,0,-.053),p(width,0,-.053)]
  under.extend((p(RIDGE,run,-.053),p(-RIDGE,run,-.053)) if lon else (p(0,run,-.053),))
  if lod==0:m.face(under[::-1],'under')
  for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
   A,B=depth(a),depth(b)
   if b-a<1e-6:continue
   roof=[p(a,0,raised(a)),p(b,0,raised(b))]
   if B>1e-7:roof.append(p(b,B,raised(b)))
   if A>1e-7:roof.append(p(a,A,raised(a)))
   fi=((i%2) if lod==0 else 0)+(0 if q<2 else 2)
   if lod==0:
    # Several corrugations share a weather patch along the sheet, not one
    # artificially uniform stripe over every metre; all pieces remain planar and joined.
    k=int(((a+b)*.5+width)*n/(width*2))//3
    rng=random.Random(1001+73*q+1123*k)
    mid=rng.uniform(.31,.70)
    # Only occasional rust/zinc patches split geometry. Other sheet groups
    # keep continuous stripes while varying the palette with their neighbors.
    bounds=(0.,mid,1.) if rng.random()<.27 else (0.,1.)
    tone=rng.choices(range(5),weights=(2,4,6,4,1),k=len(bounds)-1)
    for j,(u,v) in enumerate(zip(bounds,bounds[1:])):
     corners=[p(a,A*u,raised(a)),p(b,B*u,raised(b))]
     if B>1.e-7:corners.append(p(b,B*v,raised(b)))
     if A>1.e-7:corners.append(p(a,A*v,raised(a)))
     start=len(m.indices)
     m.face(corners,f'roof{fi}w{tone[j]}')
     skin.extend(m.indices[start:])
   else:
    start=len(m.indices)
    m.face(roof,'roof'+str(fi))
    if lod==1:skin.extend(m.indices[start:])
   lower=[p(a,0,-.053),p(b,0,-.053)]+([p(b,B,-.053)] if B>1e-7 else [])+([p(a,A,-.053)] if A>1e-7 else [])
   if lod!=0:m.face(lower[::-1],'under')
   if lod==0:
    if i==0:
     m.face([p(-width,0,-.053),p(width,0,-.053),p(width,0),p(-width,0)],'ridge')
    if max(raised(a),raised(b))>1.e-6:
     e=[p(a,0),p(b,0),roof[1],roof[0]]
     if raised(a)<1.e-6:e.pop()
     if raised(b)<1.e-6:e.pop(2)
     m.face(e,'ridge')
   else:m.face([lower[0],lower[1],roof[1],roof[0]],'ridge')
  if lod<=1:
   zone=zinc(m,skin,q,lod,width,EH,RH)
   assert not (coated & zone)
   coated |= zone
 if lod<=1:
  m.part('Standing hip caps and ridge flashing')
  # Thin flashing physically overlaps both slopes at the hipped joints.
  for s in (-1,1):
   for q in (-1,1):
    a=(s*(EX-.028),q*(EY-.028),EH+.013)
    b=(s*RIDGE,0,RH+.016)
    m.beam(a,b,.095,.042,'flashing')
  m.beam((-RIDGE+.001,0,RH+.016),(RIDGE-.001,0,RH+.016),.112,.037,'flashing')

def make(lod):
 m=Mesh();paint(m)
 base(m,lod)
 for side in ('front','right','back','left'):Wall(m,side,lod).normal()
 d=entry(m,lod);i=inside(m,lod) if lod in (0,3) else []
 veranda(m,lod);shell_roof(m,lod);rainwater(m,lod)
 m.write(f'LOD{lod}' if lod<3 else 'collision')
 return d+i

def main():
 ds=make(0)
 for level in (1,2,3):make(level)
 rig=dict(units='metres; Blender X right Y inward Z up; GLB X,Z,-Y',
   illumination=dict(sky=[.58,.59,.58],lights=[
   dict(directionToLight=[-5,-4,8],angle=30,energy=1.93,color=[1,.93,.81]),
   dict(directionToLight=[3,2,7],angle=40,energy=.70,color=[.82,.91,1]),
   dict(directionToLight=[1,-8,3],angle=55,energy=1.02,color=[1,.94,.83])]),orthographic={},
   orbit=dict(target=[0,0,2.68],span=15.,size=[476,352],frames=48,elevation=23),
   impostor=dict(target=[0,0,2.68],span=15.,size=[224,224],frames=16,elevation=15,highElevation=55),roofFinish=FINISH,
   doors=ds)
 for name,eye,target in [('front',[0,-22,2.8],[0,0,2.8]),('right',[22,0,2.8],[0,0,2.8]),('top',[0,0,22],[0,0,0])]:
  rig['orthographic'][name]=dict(eye=eye,target=target,span=12.6,size=[840,840])
 (BASE/'cameras.json').write_text(json.dumps(rig,indent=2)+'\n')
if __name__=='__main__':main()
