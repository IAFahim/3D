import json,struct,pathlib,hashlib,copy,collections
from pathlib import Path
import sys
D=Path(sys.argv[1])
P=Path(sys.argv[2])
def load(p):
 b=p.read_bytes();magic,version,size=struct.unpack_from('<4sII',b)
 assert magic==b'glTF' and version==2 and size==len(b)
 n,typ=struct.unpack_from('<I4s',b,12);assert typ==b'JSON'
 g=json.loads(b[20:20+n]);m,typ=struct.unpack_from('<I4s',b,20+n);assert typ==b'BIN\0' and m==len(b)-28-n
 return b,g,bytearray(b[28+n:])
def data(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];c={5126:'f',5125:'I',5123:'H',5121:'B'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];s=struct.calcsize('<'+c*n);off=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',s)
 return [struct.unpack_from('<'+c*n,b,off+stride*j) for j in range(a['count'])],off,stride
b,g,bin=load(D/'exterior.glb');assert hashlib.sha256(b).hexdigest()=='6c6af5b8cf31d991f9d08e5175b9bd9b715f50389e1d0ea93796de1ff3ca899f'
_,sg,sbin=load(P/'source-hinges.glb')
original=copy.deepcopy(g);oldbin=bytes(bin);target=struct.unpack('<f',struct.pack('<f',2.625))[0]
owners=[123,124,335,336,606,607]
nodesbyname={v['name']:v for v in sg['nodes']};changedbytes=set();changedacc=set()
# Position accessor must be exclusive to its intended mesh, as must actual bytes changed.
refs=collections.Counter(a for m in g['meshes'] for p in m['primitives'] for a in list(p['attributes'].values())+[p['indices']])
for i in owners:
 node=g['nodes'][i];assert node['name'] in nodesbyname and not any(k in node for k in ('matrix','translation','rotation','scale'))
 m=g['meshes'][node['mesh']]; assert len(m['primitives'])==1;p=m['primitives'][0];a=p['attributes']['POSITION'];assert refs[a]==1 and a not in changedacc
 pos,off,stride=data(g,bin,a)
 assert len(pos)==24 and sorted(set(q[2] for q in pos))==[2.559000015258789,2.6110000610351562]
 # Source export used independently; map expected coordinates, normals/UV and triangle indices strictly.
 sn=nodesbyname[node['name']]; assert not any(k in sn for k in ('matrix','translation','rotation','scale'));sp=sg['meshes'][sn['mesh']]['primitives'][0]
 spos,*_=data(sg,sbin,sp['attributes']['POSITION'])
 cand=[(q[0],q[1],target if q[2]>2.6 else q[2]) for q in pos]
 # Export ordering can differ across isolated selection; compare full tuples and oriented triangle tuple multisets.
 attrs=('NORMAL','TEXCOORD_0')
 other=[data(g,bin,p['attributes'][k])[0] for k in attrs]
 sother=[data(sg,sbin,sp['attributes'][k])[0] for k in attrs]
 tuples=list(zip(cand,*other));stuples=list(zip(spos,*sother))
 assert collections.Counter(tuples)==collections.Counter(stuples),f'vertex mismatch {node["name"]}'
 inds=[z[0] for z in data(g,bin,p['indices'])[0]];sinds=[z[0] for z in data(sg,sbin,sp['indices'])[0]]
 def tris(ts,ix):
  ret=[]
  for i in range(0,len(ix),3):
   v=tuple(ts[j] for j in ix[i:i+3]);ret.append(min(v,v[1:]+v[:1],v[2:]+v[:2]))
  return collections.Counter(ret)
 assert tris(tuples,inds)==tris(stuples,sinds),f'triangle mismatch {node["name"]}'
 count=0
 for j,(old,new) in enumerate(zip(pos,cand)):
  if old!=new:
   at=off+stride*j+8;struct.pack_into('<f',bin,at,target);changedbytes.update(range(at,at+4));count+=1
 assert count==12
 g['accessors'][a]['max'][2]=target;changedacc.add(a)
 print('GLB exact exported tuples+triangles',node['name'],len(tuples),count,'position entries')
# Every old position except intended z bytes must be identical; metadata exactly 6 accessor max-Z updates.
assert all(old==new or i in changedbytes for i,(old,new) in enumerate(zip(oldbin,bin)))
assert len(oldbin)==len(bin) and len(changedbytes)==6*12*4
for k in g:
 if k!='accessors':assert g[k]==original[k],k
for i,(a,old) in enumerate(zip(g['accessors'],original['accessors'])):
 if i in changedacc:
  old['max'][2]=target
 assert a==old
js=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();js+=b' '*((-len(js))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(js)+8+len(bin))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(bin),b'BIN\0')+bin
(P/'candidate-exterior.glb').write_bytes(out)
print('Protected nodes',len(g['nodes']),'meshes',len(g['meshes']),'other owners',len(g['meshes'])-6,'bin bytes',len(bin),'sha',hashlib.sha256(out).hexdigest())
