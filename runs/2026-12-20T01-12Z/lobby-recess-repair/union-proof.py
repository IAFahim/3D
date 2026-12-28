import json,struct,math,collections
from pathlib import Path
q=json.load(open('grid.json'));X,Y,Z=[q[k] for k in ['X','Y','Z']];cells={tuple(c) for c in q['cells']};full={(i,j,k) for i in range(3) for j in range(2) for k in range(2)};landing={(1,0,1)};assert cells&landing==set() and cells|landing==full
# Independently derive exact boundary face sets from occupancy, as (axis, plane index, other cell indices).
def faces(cells):
 out=set()
 for v in cells:
  for axis in range(3):
   for sign in (-1,1):
    n=list(v);n[axis]+=sign
    if tuple(n) not in cells:
     out.add((axis,v[axis]+int(sign>0),tuple(v[i] for i in range(3) if i!=axis),sign))
 return out
F=faces(cells);S=faces(landing);L=faces(full);internal={f for f in F if (f[0],f[1],f[2],-f[3]) in S}
assert len(F)==34 and len(internal)==4
union=(F|S)-internal-{(f[0],f[1],f[2],-f[3]) for f in internal};assert union==L
# Verify exported triangles exactly cover each expected grid boundary quadrilateral.
def load(f):
 b=Path(f).read_bytes();l=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+l]),b[28+l:]
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
g,b=load('candidate.glb');n=next(n for n in g['nodes'] if n['extras']['guidePart']==283);p=g['meshes'][n['mesh']]['primitives'][0];P=arr(g,b,p['attributes']['POSITION']);N=arr(g,b,p['attributes']['NORMAL']);I=[v[0] for v in arr(g,b,p['indices'])]
# convert glTF back to Blender raw axis mapping
P=[(x,-z,y) for x,y,z in P];N=[(x,-z,y) for x,y,z in N];coords=[X,Y,Z];observed=collections.defaultdict(list)
for j in range(0,len(I),3):
 tri=[tuple(coords[i].index(v[i]) for i in range(3)) for v in [P[k] for k in I[j:j+3]]];normal=N[I[j]];axis=next(i for i,v in enumerate(normal) if abs(v)==1);sign=int(normal[axis]);assert all(v[axis]==tri[0][axis] for v in tri)
 rest=[i for i in range(3) if i!=axis];mins=tuple(min(v[i] for v in tri) for i in rest);assert all(max(v[i] for v in tri)==mins[k]+1 for k,i in enumerate(rest))
 f=(axis,tri[0][axis],mins,sign);observed[f].append(tuple(tri))
assert set(observed)==F
for f,tris in observed.items():
 assert len(tris)==2 and len({v for t in tris for v in t})==4 and len(set(tris[0])&set(tris[1]))==2
 # Shared diagonal: opposite corners in both varying axes, never perimeter edge.
 edge=list(set(tris[0])&set(tris[1]));assert sum(a!=b for a,b in zip(*edge))==2
print('PASS exact grid partition 11+1=12 cells; 4 matching opposed internal boundary faces removed algebraically, combined exterior',len(L),'grid faces unchanged; all actual 68 candidate triangles map exactly to expected 34 quads, all paired diagonals verified')
