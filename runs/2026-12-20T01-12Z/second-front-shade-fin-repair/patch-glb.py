import json,struct,pathlib,hashlib,copy
p=pathlib.Path(__file__).parent
def load(f):
 b=f.read_bytes(); n=struct.unpack_from('<I',b,12)[0]; return json.loads(b[20:20+n]),b[28+n:]
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
def tris(g,b,p):
 xyz=arr(g,b,p['attributes']['POSITION']);norm=arr(g,b,p['attributes']['NORMAL']);uv=arr(g,b,p['attributes']['TEXCOORD_0']); ix=[x[0] for x in arr(g,b,p['indices'])];z=[xyz[i]+norm[i]+uv[i] for i in ix];return sorted(min(tuple(z[j+k:j+3]+z[j:j+k]) for k in range(3)) for j in range(0,len(z),3))
g,raw=load(p/'original.glb');old=copy.deepcopy(g);buf=bytearray(raw);s,sb=load(p/'selected-reopened.glb');allowed=set()
assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='370e566458bde39474d7698cf5d21f27fa8ab92a50c2f4b78d77afcb7447a3fa'
for i in [342,343,344]:
 n=next(n for n in g['nodes'] if n['extras']['guidePart']==i);pr=g['meshes'][n['mesh']]['primitives'][0];idx=pr['attributes']['POSITION'];a=g['accessors'][idx];v=g['bufferViews'][a['bufferView']]
 assert sum(x['bufferView']==a['bufferView'] for x in g['accessors'])==1 and sum(idx in q['attributes'].values() for m in g['meshes'] for q in m['primitives'])==1
 lo=a['min'][1];assert abs(lo-3.46)<1e-6;target=struct.unpack('<f',struct.pack('<f',3.239))[0];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',12)
 hits=0
 for j,q in enumerate(arr(g,raw,idx)):
  if q[1]==lo:
   pos=off+j*st+4;struct.pack_into('<f',buf,pos,target);allowed.update(range(pos,pos+4));hits+=1
 assert hits==12; a['min'][1]=target;old['accessors'][idx]['min'][1]=target
 sn=next(n2 for n2 in s['nodes'] if n2['name']==n['name']);sp=s['meshes'][sn['mesh']]['primitives'][0]
 assert {k:v for k,v in n.items() if k!='mesh'}=={k:v for k,v in sn.items() if k!='mesh'}
 assert tris(g,buf,pr)==tris(s,sb,sp),(i,'raw triangles differ')
 print(i,n['name'],hits,'positions changed; exact raw oriented pos/normal/UV triangles')
assert g==old and len(buf)==len(raw) and len(allowed)==144
diff={k for k,(x,y) in enumerate(zip(raw,buf)) if x!=y};assert diff<=allowed and len(diff)==108
assert hashlib.sha256(raw).hexdigest()=='b4c0be802a0e662cb36771613d46cae2826161f49aee295876eb58dae9478f0e'
assert hashlib.sha256(buf).hexdigest()=='8ec38358f6f553026346a810fcd0bc5714f93d3f0e139977eab53acb29b8277d'
j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf)
(p/'candidate.glb').write_bytes(out);print('PASS changed BIN bytes',len(diff),'only intended position lanes and three accessor bounds; SHA',hashlib.sha256(out).hexdigest())
