import json,struct,math,collections
def load(f):
 b=open(f,'rb').read();l=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+l]),b[28+l:]
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
a,b=load('original.glb');g,c=load('candidate.glb');lo={193,195,199,201,227,229,233,235};vol=0.;oldvol=0.
for i in range(181,249):
 if i in lo:continue
 for tag,G,B in [('old',a,b),('new',g,c)]:
  p=G['meshes'][G['nodes'][i]['mesh']]['primitives'][0];P=arr(G,B,p['attributes']['POSITION']);N=arr(G,B,p['attributes']['NORMAL']);I=[x[0] for x in arr(G,B,p['indices'])];E=collections.defaultdict(list);v=0.
  assert len(set(P))==8 and len(I)==36
  for j in range(0,len(I),3):
   ix=I[j:j+3];tri=[P[k] for k in ix];A,C,D=tri;cr=cross(sub(C,A),sub(D,A));assert dot(cr,N[ix[0]])>0
   for x,y in zip(tri,tri[1:]+tri[:1]):E[tuple(sorted((x,y)))].append((x,y))
   v+=dot(A,cross(C,D))/6
  assert len(E)==18 and all(len(x)==2 and x[0]==x[1][::-1] for x in E.values()) and v>0
  if tag=='old':oldvol+=v
  else:vol+=v
print('PASS all60 original and candidate actual welded 8 vertices/12 tris/18 two-opposed edges each; positive outward volume old',oldvol,'new',vol,'delta',vol-oldvol)
