"""Independent physical witnesses on the exact visual GLB and collision proxy."""
import json,math
import numpy as np
from audit import shape,axis_hits,BASE
from build import YF, F, HEAD, X, YB, STAIR_FRONT, PLINTH_FRONT

RIG=json.loads((BASE/'cameras.json').read_text())
def open_leaf(a,item,d):
 t=math.radians(item['degreesOpenY'])*d;c,s=math.cos(t),math.sin(t)
 p=np.array(item['pivot']);q=a-p
 b=q.copy(); b[:,:,0]=c*q[:,:,0]+s*q[:,:,2];b[:,:,2]=-s*q[:,:,0]+c*q[:,:,2]
 return b+p
def motion(name):
 t,n,g,lab,r=shape(name)
 out=[];opened=g.copy()
 for item in RIG['doors']:
  key=item['name'];a=g[key];p=np.array(item['pivot'])
  opened[key]=at90=open_leaf(a,item,1.)
  xy=np.array([open_leaf(a,item,k/180)[:,:,[0,2]] for k in range(181)])
  approach=key.startswith('Entry ')
  if approach:
   # Both mirrored leaves must remain in their own half of the clear door aperture.
   half=-1 if 'left' in key else 1
   x=half*xy[:,:,:,0]
   a0=float(x.min())
   def proximity(zL,zU,xLimit):
    z=xy[:,:,:,1];within=(z>=zL)&(z<=zU)
    parts=[x[within]]
    nx=np.roll(x,1,axis=2);nz=np.roll(z,1,axis=2)
    for plane in (zL,zU):
     ix=((z<plane)&(nz>=plane))|((z>=plane)&(nz<plane))
     parts.append((x[ix]+(nx-x)[ix]*(plane-z[ix])/(nz-z)[ix]))
    return xLimit-float(np.concatenate(parts).max())
   a1=min(proximity(-YF-.08,-YF+.063,.627),proximity(-YF-.14,-YF-.08,.63))
   assert a0>.001 and a1>.0002,(key,a0,a1)
   assert at90[:,:,2].min()<-YF-.64 and at90[:,:,2].max()<-YF+.04,(key,at90[:,:,2].min())
   assert a[:,:,1].max()<HEAD+.001
   report=dict(meetingClearanceM=a0,trimClearanceM=a1)
  else:
   lo,hi=(-1.316,-.424) if ' 1 ' in key else (1.054,1.946)
   # Room door sweeps stay strictly within their thickness-matched rough opening.
   sep=min(float((-xy[:,:,:,1]).min()-lo),float(hi-(-xy[:,:,:,1]).max()))
   h=float(-p[2]);hs=1 if ' 1 ' in key else -1
   bore=np.max(np.linalg.norm(a[:,:,[0,2]]-p[[0,2]],axis=2),axis=1)
   active=bore>.065
   # The concentric hinge intentionally closes the jamb gap in its mounted height bands only.
   s=-1 if 'West' in key else 1
   x=s*xy[:,active,:,0];z=-xy[:,active,:,1]
   nx=np.roll(x,1,axis=2);nz=np.roll(z,1,axis=2)
   ywalk=[z[(x>=.93)&(x<=1.07)]]
   for cut in (.93,1.07):
    ix=((x<cut)&(nx>=cut))|((x>=cut)&(nx<cut))
    ywalk.append(z[ix]+(nz-z)[ix]*(cut-x[ix])/(nx-x)[ix])
   z=np.concatenate(ywalk)
   body=min(float(z.min()-lo),float(hi-z.max()))
   assert body>.001,(key,body,sep)
   assert (s*at90[:,:,0]).max()>1.83
   report=dict(hingeSideTotalClearanceM=sep,leafAndLatchClearanceM=body,pinRangeS=[h,hs])
  assert a[:,:,1].min()>.48
  out.append(dict(component=key,maxRadiusM=float(np.max(np.linalg.norm(a[:,:,[0,2]]-p[[0,2]],axis=2))),**report))
 op=np.concatenate(list(opened.values()))
 # Exact step surfaces and full-res vertical clearance along central route.
 floor=[]
 for z in (-STAIR_FRONT-.14,-STAIR_FRONT-.44,-STAIR_FRONT-.74,-PLINTH_FRONT-.07,3.05,2.4,1.88,1.4,.45,-.6,-2.15,-3.20):
  got=axis_hits(op,[.129,0,z],1)
  top=float(min((v for v in got if v>.480001),default=100.)-.48);levels=[v for v in got if v<=.480001]
  v=float(max(levels));e=.16 if z>-STAIR_FRONT-.30 else .32 if z>-STAIR_FRONT-.60 else .48
  assert abs(v-e)<.00001 and top>=2.04-.002,(name,z,v,e,top)
  floor.append(dict(forwardM=z,surfaceM=v,headroomM=(None if top>90. else top)))
 hits=[]
 for x in (-.515,-.27,.01,.283,.515):
  for y in (.57,1.15,1.41,1.77,2.51):
   closed=axis_hits(t,[x,y,0],2);openedhits=axis_hits(op,[x,y,0],2)
   assert np.any((closed>-YF-.06)&(closed<-YF+.075)),(name,x,y,closed)
   assert not np.any((openedhits>-.1)&(openedhits<-YF+.36)),(name,x,y,openedhits)
   hits.append([x,y])
 streets=[]
 for y in (-.94,1.49):
  for z in (.61,1.39,2.38):
   closed=axis_hits(t,[0,z,-y],0);openhit=axis_hits(op,[0,z,-y],0)
   assert sum((abs(closed)>.93)&(abs(closed)<1.10))>=4,(name,y,z,closed)
   assert not np.any((abs(openhit)>.70)&(abs(openhit)<2.55)),(name,y,z,openhit)
   streets.append([y,z])
 return dict(inputSHA256=r['sha256'],leafMotion0_to90degStepHalf=out,centralFloorAndHeadroom=floor,
             closedVsOpenEntryRays=len(hits),openRoomDoorRays=len(streets))

def vents():
 t,n,g,lab,r=shape('LOD0')
 report=[]
 for facade,centers,ax,facade_dist in [('Front',[-3.36,-1.71,1.71,3.36],2,1.92),
                              ('Right',[-.65,2.28],0,4.5),('Back',[-3.49,-1.73,1.73,3.49],2,-3.5),('Left',[-.65,2.28],0,-4.5)]:
  subset=np.concatenate([g[facade+part] for part in (' lime-bamboo infill and shutters',' continuous seated exterior timber studs',' timber rails between studs',' glassless shutter frames')])
  for w in centers:
   gaps=0
   solid=0
   for z in np.linspace(1.66,2.72,49):
    hit=axis_hits(subset,(w+.21,z,0) if ax==2 else (0,z,-(w+.21)),ax)
    if len(hit):solid+=1
    else:gaps+=1
   assert gaps>=1 and solid>=10,(facade,w,gaps,solid)
   report.append(dict(facade=facade,center=w,samples=49,openRays=gaps,blockedRays=solid))
 return report

def drainage():
 t,n,g,lab,r=shape('LOD0')
 roof=g['Four-way corrugated hipped roof']
 rows=[]
 for x,z,dx,dz in [(0,0,0,1),(0,0,0,-1),(1.05,0,1,0),(-1.05,0,-1,0)]:
  loc=[axis_hits(roof,[x+dx*d,0,z+dz*d],1).max() for d in (.4,1.2,2.,2.8,3.6)]
  assert np.all(np.diff(loc)<-.36),loc
  rows.append(dict(direction=[dx,dz],sampleHeightsM=loc))
 return rows


def seating(lod):
 t,n,g,lab,r=shape(lod)
 D=[('Front',2,1,-YF),('Back',2,-1,YB),('Right',0,1,X),('Left',0,-1,X)]
 witness=[]
 for k,ax,sgn,plane in D:
  tim=g[k+' continuous seated exterior timber studs']
  wall=g[k+' lime-bamboo infill and shutters']
  assert abs(tim[:,:,1].min()-F)<1.e-6
  d=sgn*tim[:,:,ax]
  assert abs(d.min()-(plane-.009))<1.e-6 and abs(d.max()-(plane+.030))<1.e-6
  along=0 if ax==2 else 2
  centers=np.unique(np.round(tim[:,:,along].reshape(-1),6))
  for c in centers.reshape(-1,2).mean(1):
   for h in (F+.07,1.18,2.28,3.10):
    p=[0.,h,0.];p[along]=c
    v=sgn*axis_hits(wall,p,ax)
    assert len(v) and np.max(v)>=plane-1.e-6,(lod,k,c,h,v)
   p=[0.,0.,0.];p[along]=c;p[ax]=sgn*(plane+.019)
   got=axis_hits(g['Raised masonry plinth, entry steps, continuous finished floor'],p,1)
   assert np.any(np.abs(got-F)<1.e-6),(lod,k,c,got)
   witness.append(dict(facade=k,axisOffsetM=round(float(c),6),wallSeatM=round(plane-float(d.min()),6),plinthTopM=F))
 return witness

def entry_rain_diversion():
 t,n,g,lab,r=shape('LOD0')
 trough=g['Open front eave gutter and two outward spill spouts']
 step=g['Raised masonry plinth, entry steps, continuous finished floor']
 def level(x,z):
  hits=axis_hits(trough,[x,0,z],1)
  pool=hits[(hits>3.19)&(hits<3.289)]
  assert len(pool),[x,z,hits]
  return float(pool.max())
 span=[float(x) for x in np.linspace(-.87,.87,17)]
 entry=[level(x,4.10) for x in span]
 assert min(entry)>3.25 and max(entry)<3.281
 tails=[]
 for s in (-1,1):
  lateral=np.array([level(s*x,4.1) for x in (.13,1.05,2.05,3.10,4.20,4.76)])
  yout=4.100+.061*(4.97-4.80)/.189
  lip=level(s*4.97,yout)
  assert np.all(np.diff(lateral)<0) and lateral[-1]-lip>.04
  assert abs(s*4.97)>.73+.4 and not len(axis_hits(step,[s*4.97,0,yout],1))
  tails.append(dict(side=s,outletX=4.989*s,outletGLBZ=round(yout,4),collectorHeightsM=lateral.tolist(),lastOutletHeightM=lip))
 return dict(dropWitnesses=len(entry),protectedSpanM=[span[0],span[-1]],directRoofDripGLBZ=4.10,outlets=tails)

out=dict(visual=motion('LOD0'),collision=motion('collision'),ventilation=vents(),rainDrainage=drainage(),studSeats={i:seating(i) for i in ('LOD0','LOD1')},frontStepRainDiversion=entry_rain_diversion(),
    caveats='This is a game asset use/proportion check, not building code, historic measured survey, or cyclone resistance certification.')
dst=BASE/'benchmark'/'physical.json';dst.parent.mkdir(exist_ok=True);dst.write_text(json.dumps(out,indent=2)+'\n')
print('PHYSICAL PASS',[(k,len(out[k]['leafMotion0_to90degStepHalf'])) for k in ('visual','collision')],len(out['ventilation']),len(out['rainDrainage']),flush=True)
