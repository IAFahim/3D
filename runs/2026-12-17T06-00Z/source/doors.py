"""Create immediately openable visual and collision GLBs from the immutable instancing meshes.
A hinge node rotates about the supplied metric pivot; the referenced triangle range is the
same as the source, and all three embedded textures (visual only) remain untouched.
"""
import math,struct,json,hashlib
from pathlib import Path
import numpy as np
from audit import BASE

def actuate(src_name,dst_name):
 source=BASE/'model'/src_name
 data=source.read_bytes(); j=struct.unpack_from('<I',data,12)[0]
 d=json.loads(data[20:20+j]);raw=bytearray(data[28+j:])
 mesh=d['meshes'][0];prim=mesh['primitives'][0]
 ii=d['accessors'][prim['indices']];iv=d['bufferViews'][ii['bufferView']]
 component=ii['componentType'];code='<u2' if component==5123 else '<u4'
 indices=np.frombuffer(raw,dtype=code,count=ii['count'],offset=iv.get('byteOffset',0)+ii.get('byteOffset',0)).copy()
 names=mesh['extras']['startIndexByComponent']+[('end',len(indices))]
 seq={a:(c,e) for ((a,c),(_,e)) in zip(names,names[1:])}
 settings=json.loads((BASE/'cameras.json').read_text())
 doors=settings['doors']
 choose={x['name'] for x in doors}
 def add(a,ctype,ty,limits=False,target=None):
  if a.ndim==1:a=a[:,None]
  pos=(len(raw)+3)//4*4;b=a.tobytes()
  raw.extend(bytes(pos-len(raw)));raw.extend(b)
  v=dict(buffer=0,byteOffset=pos,byteLength=len(b))
  if target:v['target']=target
  ref=len(d['bufferViews']);d['bufferViews'].append(v)
  acc=dict(bufferView=ref,componentType=ctype,count=len(a),type=ty)
  if limits:acc.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  ref=len(d['accessors']);d['accessors'].append(acc)
  return ref
 fixed=np.concatenate([indices[c:e] for a,(c,e) in seq.items() if a not in choose])
 d['meshes']=[dict(name='Static shell',primitives=[dict(prim,indices=add(fixed,component,'SCALAR',target=34963))])]
 d['nodes']=[dict(name='Static shell',mesh=0)]
 # Dense quaternion keys preserve the constant-speed hinge for engines
 # that read glTF LINEAR with SLERP or normalized linear interpolation.
 rate=settings['entryTiming']['gltfKeysPerSecond']
 time=np.linspace(0,2,rate*2+1)
 clip_in=add(time.astype('<f4'),5126,'SCALAR',True)
 channels=[];samplers=[];roots=[0];n=len(fixed)
 for item in doors:
  a=item['name'];c,e=seq[a];n+=e-c
  k=len(d['meshes']);d['meshes'].append(dict(name=a,primitives=[dict(prim,indices=add(indices[c:e],component,'SCALAR',target=34963))]))
  p=item['pivot'];r=len(d['nodes']);roots.append(r)
  d['nodes'].append(dict(name=a+' hinge',translation=p,children=[r+1],extras={'degreesOpenY':item['degreesOpenY']}))
  d['nodes'].append(dict(name=a,translation=[-x for x in p],mesh=k))
  theta=np.radians(item['degreesOpenY'])*.5*np.minimum(time,2.-time)
  q=np.column_stack([np.zeros_like(time),np.sin(theta),np.zeros_like(time),np.cos(theta)]).astype('<f4')
  samplers.append(dict(input=clip_in,output=add(q,5126,'VEC4'),interpolation='LINEAR'))
  channels.append(dict(sampler=len(samplers)-1,target=dict(node=r,path='rotation')))
 assert n==len(indices)
 d['animations']=[dict(name='Open entry leaves and close',channels=channels,samplers=samplers)]
 d['scenes']=[dict(nodes=roots)];raw.extend(bytes((-len(raw))%4));d['buffers']=[dict(byteLength=len(raw))]
 b=json.dumps(d,separators=(',',':')).encode();b+=b' '*((-len(b))%4)
 out=struct.pack('<4sII',b'glTF',2,28+len(b)+len(raw))+struct.pack('<I4s',len(b),b'JSON')+b+struct.pack('<I4s',len(raw),b'BIN\x00')+raw
 (BASE/'model'/dst_name).write_bytes(out)
 print(dst_name,len(out),len(doors),'hinges',len(indices)//3,'unchanged triangles',hashlib.sha256(out).hexdigest())
if __name__=='__main__':
 actuate('LOD0.glb','interactive.glb')
 actuate('collision.glb','interactive-collision.glb')
