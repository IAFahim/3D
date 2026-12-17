"""Test exact GLB triangle visibility and physical mounting in revision 3."""
import hashlib,json,math,struct
import numpy as np
from audit import shape,axis_hits,BASE
from build import BEAM_T,EX,EY,F,RUN_X,YF,RETURN_Z,STAIR_FRONT,POSTS,rh,paint
from mesh import Mesh,MAPS

def shutter_faces():
 t,n,g,lab,r=shape('LOD1')
 expected={'Front':(92,[0,0,1]),'Right':(40,[1,0,0]),
           'Back':(92,[0,0,-1]),'Left':(40,[-1,0,0])}
 rows=[]
 for face,(count,axis) in expected.items():
  m=(lab==face+' glassless shutter frames')&(abs(n[:,1])>1.e-3)&(abs(n[:,1])<.999)
  towards=n[m]@axis
  assert m.sum()==count and np.min(n[m,1])>.43 and np.min(towards)>.39,(face,m.sum(),n[m,1],towards)
  rows.append(dict(facade=face,triangles=int(m.sum()),weakestOutwardDot=float(towards.min()),
                   weakestUpDot=float(n[m,1].min())))
 return dict(inputSHA256=r['sha256'],oneSided=true_one_sided(),facades=rows)

def read(name):
 f=(BASE/'model'/f'{name}.glb').read_bytes();j=struct.unpack_from('<I',f,12)[0]
 d=json.loads(f[20:20+j]);b=memoryview(f)[28+j:]
 def a(i):
  x=d['accessors'][i];v=d['bufferViews'][x['bufferView']]
  n={'SCALAR':1,'VEC3':3,'VEC2':2,'VEC4':4}[x['type']]
  return np.frombuffer(b,{5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[x['componentType']],
    count=x['count']*n,offset=v.get('byteOffset',0)+x.get('byteOffset',0)).reshape((-1,n))
 return d,a,hashlib.sha256(f).hexdigest()

def true_one_sided():
 d,_,_=read('LOD1')
 v=d['materials'][0].get('doubleSided',False)
 assert not v
 return not v

def palette(prim,a,key,ix):
 p=Mesh();paint(p)
 u,v,c=p.paint[key]
 color=a(prim['attributes']['COLOR_0'])[ix[:,0]]
 uv=a(prim['attributes']['TEXCOORD_0'])[ix[:,0]]
 return (color==(*c,255)).all(1)&(uv==((u+.5)/128,(v+.5)/128)).all(1)

def door_hardware():
 d,a,h=read('interactive')
 report=[]
 anim=d['animations'][0]
 for side,sign in (('Entry left leaf',-1),('Entry right leaf',1)):
  ch=next(c for c in anim['channels'] if d['nodes'][c['target']['node']]['name']==side+' hinge')
  hnode=d['nodes'][ch['target']['node']];leaf=d['nodes'][hnode['children'][0]]
  p=np.array(hnode['translation'])
  assert leaf['name']==side and (np.array(leaf['translation'])==-p).all()
  s=anim['samplers'][ch['sampler']]
  q=a(s['output'])
  angle=2*math.atan2(q[1,1],q[1,3])
  assert np.all(a(s['input']).ravel()==[0.,1.,2.]) and s['interpolation']=='LINEAR'
  assert np.allclose(q[[0,2]],[[0,0,0,1],[0,0,0,1]]) and abs(math.degrees(angle)+sign*90)<1.e-5
  prim=d['meshes'][leaf['mesh']]['primitives'][0]
  assert 'JOINTS_0' not in prim['attributes'] and 'targets' not in prim
  ix=a(prim['indices']).reshape(-1,3)
  t=a(prim['attributes']['POSITION'])[ix].astype(float)
  near=(abs(t[:,:,0])<.15).all(1)&(t[:,:,1]>1.39).all(1)&(t[:,:,1]<1.48).all(1)
  # Solid actual glTF triangles grouped by atlas coordinates + tint, not authoring boxes.
  mid=2.115
  timber=t[palette(prim,a,'timber',ix)]
  stile=t[(abs(t[:,:,0])<.15).all(1)&palette(prim,a,'stile',ix)]
  rows=[]
  for front in (True,False):
   band=(t[:,:,2]>mid).all(1) if front else (t[:,:,2]<mid).all(1)
   pads=t[near&band&palette(prim,a,'brass',ix)]
   grip=t[near&band&palette(prim,a,'dark',ix)]
   wood=stile if front else timber
   assert len(wood)==len(pads)==len(grip)==12,(side,front,len(wood),len(pads),len(grip))
   sliced=(wood,pads,grip)
   witness=np.array([sign*.071,1.437,0.])
   low=[math.inf,math.inf]
   for k in range(181):
    ang=angle*k/180;c,sz=math.cos(ang),math.sin(ang)
    rot=np.array([[c,0,sz],[0,1,0],[-sz,0,c]])
    world=lambda v:(v-p)@rot.T+p
    anchor=world(witness)
    # The 3D probe itself follows the actual common hinge, with its ray along
    # the moving local depth axis. Use the transformed planes of the GLB triangles.
    dist=[axis_hits((world(g)-anchor)@rot,[0.,0.,0.],2) for g in sliced]
    assert all(len(i)==2 for i in dist),(side,front,k,dist)
    for j in range(2):
     m=min(dist[j][1],dist[j+1][1])-max(dist[j][0],dist[j+1][0])
     assert m>=([.0029,.0049][j]),(side,front,k,dist)
     low[j]=min(low[j],float(m))
   rows.append(dict(side='exterior' if front else 'interior',halfDegreeAngles=181,
                   mortiseOverlapM=round(low[0],6),gripOverlapM=round(low[1],6)))
  report.append(dict(leaf=side,inputSHA256=h,probes=rows))
 return report

def roof_and_return(name):
 t,n,g,lab,r=shape(name)
 raf=g['Veranda rafters meet the continuous roof slope']; roof=g['Four-way corrugated hipped roof']
 beam=g['Full-length veranda posts, bearing beam and raised ties'];tie=g['Raised rafter ties on veranda face beam']
 ret=g['Bearing veranda return posts and low end headers']
 rows=[]
 def view(group,x,y):return axis_hits(group,[x,0.,-y],1)
 for x in (POSTS[0],POSTS[-1]):
  k=-EY+(EX-abs(x))*EY/RUN_X
  values=[]
  for sideshift in (-.025,0.,.025):
   u=x+sideshift
   theta=-EY+(EX-abs(u))*EY/RUN_X
   for y in sorted([-4.023,-3.78,-3.47,theta-.032,theta-.003,theta+.003,theta+.045,-3.06,-2.61,-2.153]):
    levels=view(raf,u,y);ro=view(roof,u,y)
    assert len(levels)==len(ro)==2,(name,u,y,levels,ro)
    assert abs((levels[1]-ro[0])-.007)<2.e-6 and ro[1]-levels[1]>.044,(name,u,y,levels,ro)
    assert abs(levels[1]-levels[0]-.069)<2.e-6,(name,u,y,levels)
    values.append(float(levels[1]-ro[0]))
  a=view(beam,x,-3.47);b=view(tie,x,-3.47);c=view(raf,x,-3.47)
  assert len(b)==2 and abs(a.max()-b[0])<1.e-6 and c.min()-a.max()>.14 and b.max()-c.min()>.012,(name,x,a,b,c)
  s=1 if x>0 else -1
  a1=axis_hits(ret,[4.29*s,3.10,0.],2)
  f1=axis_hits(g['Front lime-bamboo infill and shutters'],[4.29*s,3.10,0.],2)
  side='Right' if s>0 else 'Left'
  s1=axis_hits(g[side+' lime-bamboo infill and shutters'],[4.29*s,3.10,0.],2)
  b1=np.unique(np.r_[f1,s1]);b1=b1[b1>1.90]
  lap=min(a1.max(),b1.max())-max(a1.min(),b1.min())
  assert len(a1)==len(b1)==2 and lap>.060,(name,x,a1,b1,lap)
  a3=axis_hits(ret,[4.40*s,3.42,0.],2)
  b3=axis_hits(beam,[4.40*s,3.42,0.],2)
  nose=min(a3.max(),b3.max())-max(a3.min(),b3.min())
  assert len(a3)==len(b3)==2 and nose>.008,(name,x,a3,b3,nose)
  a2=view(ret,x,-3.195)
  assert abs(a2.min()-F)<1.e-6 and np.any(abs(a2-RETURN_Z)<1.e-6)
  assert np.any(abs(a2-(RETURN_Z+.024))<1.e-6)
  rows.append(dict(xM=x,hipKinkInlandM=k,roofContactWitnesses=len(values),
              smallestUnderlayLapM=min(values),faceBeamToRafterClearanceM=float(c.min()-a.max()),
              tieIntoRafterM=float(b.max()-c.min()),wallHeaderLapM=float(lap),frontBeamHeaderLapM=float(nose),
              sideHeadroomM=RETURN_Z-F,returnPostIntoHeaderM=.024))
 return dict(inputSHA256=r['sha256'],endSupports=rows)

def stair_visibility():
 t,n,g,lab,r=shape('LOD0')
 stairs=g['Raised masonry plinth, entry steps, continuous finished floor']
 rows=[]
 for k in range(3):
  edges=STAIR_FRONT+.30*k
  expected=.16*(k+1)
  sees=[]
  for x in (-.70,-.35,0.,.35,.70):
   for offset in (.015,.075,.155,.225,.285):
    point=[x,0.,-(edges+offset)]
    steps=axis_hits(stairs,point,1)
    roof=axis_hits(t,point,1)
    assert abs(float(steps.max())-expected)<1.e-6,(k,x,offset,steps)
    sees.append(float(roof.max())<=expected+.00001)
  rows.append(dict(riser=k+1,riseM=.16,treadM=.30,
        raysWithUnobstructedVerticalView=int(sum(sees)),totalRays=len(sees)))
 assert rows[0]['raysWithUnobstructedVerticalView']==25
 assert 1<=rows[1]['raysWithUnobstructedVerticalView']<25
 assert rows[2]['raysWithUnobstructedVerticalView']==0
 return dict(inputSHA256=r['sha256'],note='The upper tread is present but lies under the front roof and gutter.',treads=rows)

def main():
 root=BASE.parents[1]
 palettes={k:hashlib.sha256((root/f'ImphenziaPixPal_{k}.png').read_bytes()).hexdigest() for k in MAPS}
 assert palettes==MAPS
 out=dict(paletteHashes=palettes,singleSidedShutters=shutter_faces(),allPosesEntryHardware=door_hardware(),
          roofSeatsAndReturn={n:roof_and_return(n) for n in ('LOD0','LOD1')},treadVisibility=stair_visibility(),inspectionOnly=True)
 p=BASE/'benchmark'/'round-3-geometry.json';p.parent.mkdir(exist_ok=True)
 p.write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))

if __name__=='__main__':main()

