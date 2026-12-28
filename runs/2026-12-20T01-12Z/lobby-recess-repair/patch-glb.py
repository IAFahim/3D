import json,struct,pathlib,hashlib,copy,collections,math
p=pathlib.Path(__file__).parent
def load(f):
 b=f.read_bytes();l=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+l]),b[28+l:]
g,b=load(p/'original.glb');old=copy.deepcopy(g);buf=bytearray(b);s,sb=load(p/'selected-reopened.glb');assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='0755747b5519583c6514b454731627d9d8ec0ebc608c692a7b35317216fcfe55'
n=next(n for n in g['nodes'] if n['extras']['guidePart']==283);sn=s['nodes'][0]
assert {k:v for k,v in n.items() if k!='mesh'}=={k:v for k,v in sn.items() if k!='mesh'}
mi=n['mesh'];oldp=g['meshes'][mi]['primitives'][0];sp=copy.deepcopy(s['meshes'][sn['mesh']]['primitives'][0]);assert len(g['nodes'])==609 and sum(x.get('mesh')==mi for x in g['nodes'])==1
def tex(g,b,i):
 t=g['textures'][i];im=g['images'][t['source']];v=g['bufferViews'][im['bufferView']];off=v.get('byteOffset',0);return hashlib.sha256(b[off:off+v['byteLength']]).hexdigest(),im['mimeType']
om=copy.deepcopy(g['materials'][oldp['material']]);sm=copy.deepcopy(s['materials'][sp['material']]);it=om['pbrMetallicRoughness']['baseColorTexture'].pop('index');ist=sm['pbrMetallicRoughness']['baseColorTexture'].pop('index');assert om==sm and tex(g,b,it)==tex(s,sb,ist)
mv={};ma={}
def attach(i):
 if i in ma:return ma[i]
 a=copy.deepcopy(s['accessors'][i]);vi=a['bufferView']
 if vi not in mv:
  v=copy.deepcopy(s['bufferViews'][vi]);off=v.get('byteOffset',0);chunk=sb[off:off+v['byteLength']];assert len(chunk)==v['byteLength'];buf.extend(b'\0'*((-len(buf))%4));v['byteOffset']=len(buf);v['buffer']=0;buf.extend(chunk);mv[vi]=len(g['bufferViews']);g['bufferViews'].append(v)
 a['bufferView']=mv[vi];ma[i]=len(g['accessors']);g['accessors'].append(a);return ma[i]
sp['material']=oldp['material'];sp['attributes']={k:attach(v) for k,v in sp['attributes'].items()};sp['indices']=attach(sp['indices'])
g['meshes'][mi]['primitives']=[sp];assert g['meshes'][mi]['name']==old['meshes'][mi]['name']
for k in g:
 if k not in ['meshes','accessors','bufferViews','buffers']:assert g[k]==old[k]
assert all(g['meshes'][i]==m for i,m in enumerate(old['meshes']) if i!=mi)
assert g['accessors'][:len(old['accessors'])]==old['accessors'] and g['bufferViews'][:len(old['bufferViews'])]==old['bufferViews'] and bytes(buf[:len(b)])==b
buf.extend(b'\0'*((-len(buf))%4));g['buffers'][0]['byteLength']=len(buf)
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
source=s['meshes'][sn['mesh']]['primitives'][0]
for k,i in sp['attributes'].items():assert arr(g,buf,i)==arr(s,sb,source['attributes'][k])
assert arr(g,buf,sp['indices'])==arr(s,sb,source['indices'])
xyz=arr(g,buf,sp['attributes']['POSITION']);idx=[v[0] for v in arr(g,buf,sp['indices'])];norm=arr(g,buf,sp['attributes']['NORMAL']);uv=arr(g,buf,sp['attributes']['TEXCOORD_0']);assert len(set(uv))==1
edges=collections.defaultdict(list);vol=0.
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
for j in range(0,len(idx),3):
 q=idx[j:j+3];tri=[xyz[k] for k in q];a,c,d=tri;cr=cross(sub(c,a),sub(d,a));assert dot(cr,norm[q[0]])>0 and all(norm[k]==norm[q[0]] for k in q)
 for x,y in zip(tri,tri[1:]+tri[:1]):edges[tuple(sorted((x,y)))].append((x,y))
 vol+=dot(a,cross(c,d))/6
assert all(len(v)==2 and v[0]==v[1][::-1] for v in edges.values())
grid=json.load(open(p/'grid.json'));assert abs(vol-grid['expected_volume'])<1e-10
print('PASS exact actual GLB triangles',len(idx)//3,'welded manifold edges',len(edges),'volume',vol,'expected',grid['expected_volume'])
j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf)
(p/'candidate.glb').write_bytes(out);print('PASS all other608 owners unchanged; original BIN prefix',len(b),'new',len(buf),'SHA',hashlib.sha256(out).hexdigest())
