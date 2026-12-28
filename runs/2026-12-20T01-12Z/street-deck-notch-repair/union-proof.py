import json,struct,itertools,collections,math
from pathlib import Path
def glb(f):
 d=Path(f).read_bytes();n=struct.unpack_from('<I',d,12)[0];return json.loads(d[20:20+n]),d[28+n:]
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
def prim(g,b,i):
 n=next(n for n in g['nodes'] if n['extras']['guidePart']==i);p=g['meshes'][n['mesh']]['primitives'][0];return arr(g,b,p['attributes']['POSITION']),[v[0] for v in arr(g,b,p['indices'])],arr(g,b,p['attributes']['NORMAL'])
def bounds(p):
 return [(min(v[i] for v in p),max(v[i] for v in p)) for i in range(3)]
a,x=glb('original.glb');b,y=glb('candidate.glb');D=bounds(prim(a,x,0)[0]);L=bounds(prim(a,x,283)[0]);S=bounds(prim(a,x,288)[0])
axes=[sorted(set(D[i]+L[i]+S[i])) for i in range(3)]
allcells=set(itertools.product(*(range(len(c)-1) for c in axes)))
def inside(c,box):
 return all(axes[i][c[i]]>=box[i][0] and axes[i][c[i]+1]<=box[i][1] for i in range(3))
deck={c for c in allcells if inside(c,D)};full_lobby={c for c in allcells if inside(c,L)};step={c for c in allcells if inside(c,S)};lobby=full_lobby-step
newdeck=deck-lobby
assert not deck&step and not lobby&step and newdeck|lobby|step==deck|lobby|step
# Confirm the actual candidate uses exactly the three retained cells on a minimal local grid.
G=[[D[0][0],L[0][0],D[0][1]],list(D[1]),[D[2][0],L[2][1],D[2][1]]]
local={(0,0,0),(0,0,1),(1,0,1)}
def faces(cells):
 out=set()
 for c in cells:
  for i in range(3):
   for sg in (-1,1):
    k=list(c);k[i]+=sg
    if tuple(k) not in cells:out.add((i,c[i]+int(sg>0),tuple(c[j] for j in range(3) if j!=i),sg))
 return out
F=faces(local);P,I,N=prim(b,y,0);obs=collections.defaultdict(list)
for k in range(0,len(I),3):
 q=[tuple(G[i].index(P[j][i]) for i in range(3)) for j in I[k:k+3]];normal=N[I[k]];axis=next(i for i,x in enumerate(normal) if abs(x)==1);sg=int(normal[axis]);assert all(v[axis]==q[0][axis] for v in q);rest=[i for i in range(3) if i!=axis];mi=tuple(min(v[i] for v in q) for i in rest);assert all(max(v[i] for v in q)==mi[j]+1 for j,i in enumerate(rest));obs[(axis,q[0][axis],mi,sg)].append(q)
assert set(obs)==F
for f,t in obs.items():
 assert len(t)==2 and len({v for q in t for v in q})==4 and len(set(t[0])&set(t[1]))==2
 edge=list(set(t[0])&set(t[1]));assert sum(a!=b for a,b in zip(*edge))==2
assert len(F)==14
print('PASS exact actual 28 triangles correspond to 14 expected grid faces; exact exterior union unchanged',len(faces(deck|lobby|step)),'boundary cells; original deck/lobby overlap',len(deck&lobby),'cells')
