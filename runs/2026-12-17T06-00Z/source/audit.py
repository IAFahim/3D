"""Read exact GLB and audit geometry, texture, routes, and ply direction."""
import json,struct,hashlib,sys
from pathlib import Path
import numpy as np
from PIL import Image
BASE=Path(__file__).resolve().parents[1]
def shape(name):
 p=BASE/'model'/f'{name}.glb';s=p.read_bytes()
 sig,ver,sz,j,js=struct.unpack('<4sIII4s',s[:20]);assert sig==b'glTF' and ver==2 and sz==len(s) and js==b'JSON'
 d=json.loads(s[20:20+j]);b=memoryview(s)[28+j:]
 def view(i):
  v=d['bufferViews'][i];a=v['byteOffset'];return b[a:a+v['byteLength']]
 def attr(i):
  q=d['accessors'][i];v=view(q['bufferView'])
  return np.frombuffer(v,dtype={5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[q['componentType']]).reshape(q['count'],-1)
 assert len(d['nodes'])==len(d['meshes'])==len(d['meshes'][0]['primitives'])==1
 prim=d['meshes'][0]['primitives'][0];a={k:attr(i) for k,i in prim['attributes'].items()}
 ix=attr(prim['indices']).reshape(-1,3);assert ix.max()<len(a['POSITION'])
 t=a['POSITION'][ix].astype(float);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ar=np.linalg.norm(n,axis=1)
 assert np.isfinite(ar).all() and min(ar)>1e-11
 n/=ar[:,None]
 assert (np.einsum('ni,ni->n',n,a['NORMAL'][ix[:,0]])>.999999).all()
 groups=d['meshes'][0]['extras']['startIndexByComponent']+[('end',ix.size)]
 g={a0:t[c//3:z//3] for ((a0,c),(_,z)) in zip(groups,groups[1:])}
 lab=np.concatenate([np.repeat(k,len(v)) for k,v in g.items()])
 if name!='collision':
  uv=a['TEXCOORD_0'];assert ((uv>0)&(uv<1)&(uv*128%1==.5)).all()
  names=('BaseColor','Emission')
  for i,key in enumerate(names):
   assert (BASE.parents[1]/f'ImphenziaPixPal_{key}.png').read_bytes()==view(d['images'][i]['bufferView'])
 return t,n,g,lab,dict(sha256=hashlib.sha256(s).hexdigest(),triangles=len(t),vertices=len(a['POSITION']),bounds=np.array([t.min((0,1)),t.max((0,1))]).tolist(),glbBytes=len(s),groups=len(g),materialSlots=len(d.get('materials',[])))
def scan(t,n):
 """Plane and positive-overlap tests without normal hash bin edge artifacts."""
 mn=t.min(axis=1);mx=t.max(axis=1)
 pairs=[]
 for k in range(0,len(t),80):
  ix=np.arange(k,min(k+80,len(t)))
  c=np.arange(len(t))[None,:]>ix[:,None]
  for a in [2,0,1]:
   c&=mn[ix,a,None]<=mx[:,a]+1e-8
   c&=mx[ix,a,None]>=mn[:,a]-1e-8
  ii,j=np.where(c);i=ix[ii]
  c=np.einsum('ni,ni->n',n[i],n[j])>1-1e-11
  i,j=i[c],j[c]
  c=np.max(abs(np.einsum('nvi,ni->nv',t[j]-t[i,0,None],n[i])),axis=1)<2.1e-7
  i,j=i[c],j[c]
  if not len(i):continue
  m=np.ones(len(i),bool)
  for a,b in [(i,j),(j,i)]:
   for u in range(3):
    v=t[a,(u+1)%3]-t[a,u];axis=np.cross(n[a],v)
    axis/=np.linalg.norm(axis,axis=1)[:,None]
    side=np.einsum('nvi,ni->nv',t[b]-t[a,u,None],axis)
    m&=side.max(1)>1e-8
  pairs.extend(zip(i[m],j[m]))
 return [(int(a),int(b)) for a,b in pairs]

def axis_hits(t,o,ax):
 k=[j for j in range(3) if j!=ax]
 u,v=(t[:,:,k]-np.array(o)[None,None,k]).transpose(2,0,1)
 w=np.roll(u,1,axis=1)*np.roll(v,-1,axis=1)-np.roll(v,1,axis=1)*np.roll(u,-1,axis=1)
 det=w.sum(1);keep=abs(det)>1e-12
 w=w[keep]/det[keep,None];dist=np.sum(w*t[keep,:,ax],1)
 return np.unique(np.round(dist[(w>=-1e-8).all(1)],6))

def main():
 result={}
 for name in ('LOD0','LOD1','LOD2','collision'):
  t,n,g,lab,r=shape(name)
  ov=scan(t,n);r['coplanarSameFacingPairs']=len(ov)
  print(name,r)
  shown=set()
  for i,j in ov:
   pair=tuple(sorted((lab[i],lab[j])))
   if pair not in shown:
    print(pair, (i,j), [[round(x,6) for x in row] for row in t[i]], [[round(x,6) for x in row] for row in t[j]]);shown.add(pair)
  result[name]=r
 if '--report' in sys.argv:
  dst=BASE/'benchmark'/'geometry.json';dst.parent.mkdir(exist_ok=True)
  dst.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
