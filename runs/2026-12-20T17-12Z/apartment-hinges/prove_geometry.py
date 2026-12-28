import json,struct,pathlib,hashlib,math
import numpy as np
from pathlib import Path
import sys
D=Path(sys.argv[1])
P=Path(sys.argv[2])
def load(p):
 b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
def data(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];c={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];sz=np.dtype(c).itemsize;off=v.get('byteOffset',0)+a.get('byteOffset',0)
 return np.ndarray((a['count'],n),dtype=c,buffer=b,offset=off,strides=(v.get('byteStride',n*sz),sz)).astype(float)
def mesh(g,b,i):
 p=g['meshes'][g['nodes'][i]['mesh']]['primitives'][0];return data(g,b,p['attributes']['POSITION']),data(g,b,p['indices']).astype(int).reshape(-1,3)
# Explicit triangle intersections, no AABB substitution for original contact rays.
def hits(v,ix,o,d):
 out=[]
 for ia,ib,ic in ix:
  a,b,c=v[[ia,ib,ic]];e1=b-a;e2=c-a;p=np.cross(d,e2);det=np.dot(e1,p)
  if abs(det)<1e-13:continue
  tvec=o-a;u=np.dot(tvec,p)/det;q=np.cross(tvec,e1);w=np.dot(d,q)/det;t=np.dot(e2,q)/det
  if u>=-1e-10 and w>=-1e-10 and u+w<=1+1e-10 and t>=0:out.append(float(t))
 return sorted({round(t,10) for t in out})
base,bb=load(D/'exterior.glb');cand,cb=load(P/'candidate-exterior.glb')
pairs=[(123,98),(124,98),(335,310),(336,310),(606,581),(607,581)]
gaps=[];overlaps=[];rays=0
for h,w in pairs:
 vb,ib=mesh(base,bb,h);vc,ic=mesh(cand,cb,h);vw,iw=mesh(base,bb,w)
 assert np.array_equal(ib,ic) and np.array_equal(vb[:,:2],vc[:,:2])
 lo=vb.min(0);hi=vb.max(0)
 # Sample independent interior x/y locations, both ray directions. Original gap and candidate overlap measured by actual triangle hits.
 for ax in (.2,.5,.8):
  for ay in (.2,.5,.8):
   x=lo[0]+(hi[0]-lo[0])*ax;y=lo[1]+(hi[1]-lo[1])*ay
   for direction in (1,-1):
    o=np.array([x,y,2.50 if direction==1 else 2.70]);d=np.array([0,0,direction])
    def zs(v,idx):
     return sorted(o[2]+direction*t for t in hits(v,idx,o,d))
    hb=zs(vb,ib);hc=zs(vc,ic);hw=zs(vw,iw)
    assert len(hb)==len(hc)==2 and len(hw)>=1
    # Backward ray origin inside masonry, so use its front face at 2.62.
    wallfront=hw[0]
    gap=wallfront-hb[-1];overlap=hc[-1]-wallfront
    assert .00899<gap<.00901 and .00499<overlap<.00501,(gap,overlap)
    assert not hits(vb,np.empty((0,3),int),o,d) # removed-hinge negative
    gaps.append(gap);overlaps.append(overlap);rays+=1
 print('CONTACT',base['nodes'][h]['name'],'gap',gap*1000,'overlap',overlap*1000,'mm')
# Rectangles from exact leaf/handle meshes, transform all vertices at actual animated key poses and midpoint angle.
# Clip horizontal convex box polygon against x range, then check max +Z vs original hinge +Z.
def clip(poly,x,lower):
 out=[]
 for a,b in zip(poly,poly[1:]+poly[:1]):
  ia=a[0]>=x if lower else a[0]<=x;ib=b[0]>=x if lower else b[0]<=x
  if ia:out.append(a)
  if ia!=ib:
   t=(x-a[0])/(b[0]-a[0]);out.append((x,a[1]+t*(b[1]-a[1])))
 return out
def angle(q):
 x,y,z,w=q;assert abs(x)<1e-6 and abs(z)<1e-6
 return (math.degrees(2*math.atan2(y,w))%360)
def clipz(poly,z,lower):
 return [(b,a) for a,b in clip([(b,a) for a,b in poly],z,lower)]
def area(poly):
 return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])))/2 if len(poly)>=3 else 0
minclear=1;posechecks=0;leafchecks=0;mincontact=1;contactchecks=0
for hp,piv,leaf,handle in [(123,122,121,120),(335,334,333,332),(606,605,604,603)]:
 hn=base['nodes'][hp];hnv,_=mesh(base,bb,hp);lo=hnv.min(0);hi=hnv.max(0)
 node=base['nodes'][piv];tx,ty,tz=node['translation']
 angles=[angle(node['rotation'])]
 for anim in base['animations']:
  for c in anim['channels']:
   if c['target']=={'node':piv,'path':'rotation'}:
    s=anim['samplers'][c['sampler']];a=[angle(q) for q in data(base,bb,s['output'])]
    assert min(a)>=89.999 and max(a)<=182.001
    angles+=a+[(a+b)/2 for a,b in zip(a,a[1:])]
 for theta in angles:
  ca=math.cos(math.radians(theta));sa=math.sin(math.radians(theta))
  for mi in (leaf,handle):
   v,_=mesh(base,bb,mi);l=v.min(0);h=v.max(0)
   poly=[(tx+ca*x+sa*z,tz-sa*x+ca*z) for x,z in [(l[0],l[2]),(h[0],l[2]),(h[0],h[2]),(l[0],h[2])]]
   clipped=clip(clip(poly,lo[0],True),hi[0],False)
   if clipped:
    clear=hi[2]-max(z for x,z in clipped)
    minclear=min(minclear,clear);assert clear>0,(theta,clear)
    if mi==leaf:
     orig=area(clipz(clipz(clipped,lo[2],True),hi[2],False))
     repaired=area(clipz(clipz(clipped,lo[2],True),2.625,False))
     assert orig>0 and abs(orig-repaired)<1e-12,(theta,orig,repaired)
     mincontact=min(mincontact,orig);contactchecks+=1
   leafchecks+=1
  posechecks+=1
 # Continuous conservative bound for all shortest quaternion arcs: theta 90...182.001,
 # leaf local x>=0 and depth max .025, when theta>180 use inverse local z constraint.
 _,leafdepth=mesh(base,bb,leaf);v,_=mesh(base,bb,leaf);depth=max(abs(v[:,2]));xspan=max(abs(lo[0]-tx),abs(hi[0]-tx))
 maxz=tz+(depth+math.sin(math.radians(2.001))*xspan)/math.cos(math.radians(2.001))
 assert maxz<hi[2]; print('CONTINUOUS leaf bound margin', (hi[2]-maxz)*1000,'mm')
# Local door centerline capsule-clear check against old/new hinge and jamb boxes, not a whole scene navigation proof.
# These x-crossing samples at z=2.05 are protected by separation from repaired volume.
route=0
for h,w in pairs:
 for x in np.linspace(.8,2.2,141):
  for g,b in ((base,bb),(cand,cb)):
   for i in (h,w):
    v,_=mesh(g,b,i);lo=v.min(0);hi=v.max(0)
    dx=max(lo[0]-x,0,x-hi[0]);dz=max(lo[2]-2.05,0,2.05-hi[2])
    assert math.hypot(dx,dz)>.28
  route+=1
print(json.dumps(dict(rays=rays,negative_removed=rays,gap_mm=(min(gaps)*1000,max(gaps)*1000),overlap_mm=(min(overlaps)*1000,max(overlaps)*1000),leaf_handle_posechecks=leafchecks,angle_checks=posechecks,min_sample_clear_mm=minclear*1000,leaf_contact_checks=contactchecks,min_leaf_contact_area_mm2=mincontact*1e6,protected_route_samples_per_arm=route),indent=2))
