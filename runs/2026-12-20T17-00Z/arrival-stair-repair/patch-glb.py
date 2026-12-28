import pathlib,struct,json,copy,hashlib
p=pathlib.Path(__file__).parent

def load(f):
 b=f.read_bytes();n=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+n]),b[28+n:]
def arr(g,b,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];fmt={5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']];count={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];fmt='<'+fmt*count;st=v.get('byteStride',struct.calcsize(fmt));off=v.get('byteOffset',0)+a.get('byteOffset',0);return [struct.unpack_from(fmt,b,off+st*j) for j in range(a['count'])]

def tris(g,b,prim):
 v=arr(g,b,prim['attributes']['POSITION']);n=arr(g,b,prim['attributes']['NORMAL']);u=arr(g,b,prim['attributes']['TEXCOORD_0']);ix=[x[0] for x in arr(g,b,prim['indices'])]; return [[v[i]+n[i]+u[i] for i in ix[j:j+3]] for j in range(0,len(ix),3)]
def canon(t):
 a=[tuple(round(q,7) for q in v) for v in t];return min(tuple(a[i:]+a[:i]) for i in range(3))
assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='0c0dc660865ef761e4f6472b377c018ff4785043ee592ca951aef74ddc5dafcb'
g,raw=load(p/'original.glb');old=copy.deepcopy(g);b=bytearray(raw);s,sb=load(p/'selected.glb');changed=set();expected=set()
for i in [2,3,4]:
 n=g['nodes'][i];mi=n['mesh'];prim=g['meshes'][mi]['primitives'][0];aidx=prim['attributes']['POSITION'];a=g['accessors'][aidx];v=g['bufferViews'][a['bufferView']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',12)
 other=g['accessors'][g['meshes'][g['nodes'][i+1]['mesh']]['primitives'][0]['attributes']['POSITION']];lo=a['min'][2];hi=other['max'][2];assert abs(hi-lo-.02)<1e-6
 # ensure unique POSITION accessor and bufferView; no shared owners and no unrelated attributes.
 assert sum(x['bufferView']==a['bufferView'] for x in g['accessors'])==1
 assert sum(aidx in pp['attributes'].values() for mm in g['meshes'] for pp in mm['primitives'])==1
 count=0
 for j,xyz in enumerate(arr(g,raw,aidx)):
  if xyz[2]==lo:
   byte=off+j*st+8;struct.pack_into('<f',b,byte,hi);changed.update(range(byte,byte+4));count+=1
 assert count==12,(i,count)
 a['min'][2]=hi;expected.add(aidx)
 match=[ns for ns in s['nodes'] if ns['name']==n['name']];assert len(match)==1
 sp=s['meshes'][match[0]['mesh']]['primitives'][0];assert {k:w for k,w in n.items() if k!='mesh'}=={k:w for k,w in match[0].items() if k!='mesh'}
 assert sorted(map(canon,tris(g,b,prim)))==sorted(map(canon,tris(s,sb,sp))),(i,'selected source export mismatch')
 print('GLB TRIM',i,n['name'],lo,hi,'12 position z lanes; exact source triangles',len(tris(g,b,prim)))
assert len(changed)==144 and len(raw)==len(b)
assert all(raw[k]==b[k] for k in range(len(b)) if k not in changed)
for i in expected:old['accessors'][i]['min'][2]=g['accessors'][i]['min'][2]
assert old==g
j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4);out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(b))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(b),b'BIN\0')+bytes(b)
(p/'candidate.glb').write_bytes(out);print('GLB PASS exact 3 accessor min z changes, at most 144 intended position bytes; all other GLB metadata/buffer bytes unchanged',hashlib.sha256(out).hexdigest())
