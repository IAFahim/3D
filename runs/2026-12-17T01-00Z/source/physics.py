"""Independent physical witnesses on the exact visual GLB and collision proxy."""
import json,math
import numpy as np
from audit import shape,axis_hits,BASE
from build import YF, F, HEAD, X, YB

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
   assert sep>.004,(key,sep)
   s=-1 if 'West' in key else 1
   assert (s*at90[:,:,0]).max()>1.83
   report=dict(hingeAndStrikeClearanceM=sep)
  assert a[:,:,1].min()>.48
  out.append(dict(component=key,maxRadiusM=float(np.max(np.linalg.norm(a[:,:,[0,2]]-p[[0,2]],axis=2))),**report))
 op=np.concatenate(list(opened.values()))
 # Exact step surfaces and full-res vertical clearance along central route.
 floor=[]
 for z in (4.38,4.08,3.78,3.55,3.05,2.4,1.88,1.4,.45,-.6,-2.15,-3.20):
  got=axis_hits(op,[.129,0,z],1)
  top=float(min((v for v in got if v>.480001),default=100.)-.48);levels=[v for v in got if v<=.480001]
  v=float(max(levels));e=.16 if z>4.22 else .32 if z>3.92 else .48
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
  subset=g[facade+' lime-bamboo infill and shutters']
  for w in centers:
   gaps=0
   solid=0
   for z in np.linspace((1.82 if facade=='Front' else 1.53),(2.88 if facade=='Front' else 2.66),49):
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

out=dict(visual=motion('LOD0'),collision=motion('collision'),ventilation=vents(),rainDrainage=drainage(),
    caveats='This is a game asset use/proportion check, not building code, historic measured survey, or cyclone resistance certification.')
dst=BASE/'benchmark'/'physical.json';dst.parent.mkdir(exist_ok=True);dst.write_text(json.dumps(out,indent=2)+'\n')
print('PHYSICAL PASS',[(k,len(out[k]['leafMotion0_to90degStepHalf'])) for k in ('visual','collision')],len(out['ventilation']),len(out['rainDrainage']),flush=True)
