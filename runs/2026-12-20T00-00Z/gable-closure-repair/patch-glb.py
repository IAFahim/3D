import json,struct,pathlib,hashlib,copy,math
p=pathlib.Path(__file__).parent
def load(f):
 b=f.read_bytes();l=struct.unpack_from('<I',b,12)[0];return json.loads(b[20:20+l]),b[28+l:]
def info(g,i):
 a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];f='<'+{5126:'f',5123:'H',5125:'I',5121:'B'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];off=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',struct.calcsize(f));return a,v,f,off,st
def arr(g,b,i):
 a,v,f,off,st=info(g,i);return [struct.unpack_from(f,b,off+j*st) for j in range(a['count'])]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
g,b=load(p/'original.glb');old=copy.deepcopy(g);buf=bytearray(b);s,sb=load(p/'selected-reopened.glb');assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='6f17ac0d740bd9ee120c01554b11a1e459fb61902e8f8e687c3d728c0eff8b30'
lower={193,195,199,201,227,229,233,235};targets=set(range(181,249))-lower
assert len(g['nodes'])==284 and len(s['nodes'])==60
# Actual source roof underside endpoints from exact mesh vertices.
E=json.load(open(p/'roof-evidence.json'))['actual_endpoints']
def roof(z):
 y=-z;(q,r)=(E[0],E[1]) if y<=E[1][0] else (E[1],E[2]);return q[1]+(r[1]-q[1])*(y-q[0])/(r[0]-q[0])
allowed=set();counts={k:0 for k in ['POSITION','NORMAL','TANGENT']};rows={k:0 for k in counts};max_embed_err=0.;max_tangent_dot=0.;allnames=[]
for i in sorted(targets):
 n=g['nodes'][i];assert n['mesh']==i;sn=next(x for x in s['nodes'] if x['name']==n['name'])
 assert {k:v for k,v in n.items() if k!='mesh'}=={k:v for k,v in sn.items() if k!='mesh'}
 pr=g['meshes'][i]['primitives'][0];sp=s['meshes'][sn['mesh']]['primitives'][0]
 assert set(pr['attributes'])==set(sp['attributes'])=={'POSITION','NORMAL','TEXCOORD_0','TEXCOORD_1','TANGENT'}
 assert arr(g,b,pr['indices'])==arr(s,sb,sp['indices'])
 for k in ['TEXCOORD_0','TEXCOORD_1']:assert arr(g,b,pr['attributes'][k])==arr(s,sb,sp['attributes'][k])
 # Confirm exact material descriptor/texture payloads; original sampler/material metadata retained.
 def resolve(g,b,mi):
  m=copy.deepcopy(g['materials'][mi]);tex=[]
  for desc in [m.get('emissiveTexture'),m.get('normalTexture'),m['pbrMetallicRoughness'].get('baseColorTexture')]:
   if not desc:continue
   k=desc.pop('index');t=g['textures'][k];im=g['images'][t['source']];v=g['bufferViews'][im['bufferView']];off=v.get('byteOffset',0);tex.append((hashlib.sha256(b[off:off+v['byteLength']]).hexdigest(),im['mimeType']))
  return m,tex
 assert resolve(g,b,pr['material'])==resolve(s,sb,sp['material'])
 P=arr(g,b,pr['attributes']['POSITION']);Q=arr(s,sb,sp['attributes']['POSITION']);top=max(v[1] for v in P)
 N=arr(g,b,pr['attributes']['NORMAL']);R=arr(s,sb,sp['attributes']['NORMAL']);T=arr(g,b,pr['attributes']['TANGENT']);U=arr(s,sb,sp['attributes']['TANGENT'])
 assert len(P)==len(Q)==24 and all(x[0]==y[0] and x[2]==y[2] for x,y in zip(P,Q))
 assert sum(x!=y for x,y in zip(P,Q))==12
 for x,y in zip(P,Q):
  if x[1]==top:
   assert y[1]>x[1];max_embed_err=max(max_embed_err,abs(y[1]-roof(y[2])-.001))
  else:assert x==y
 assert sum(x!=y for x,y in zip(N,R))==4 and all(x==(0.,1.,0.) for x,y in zip(N,R) if x!=y)
 assert all(x[3]==y[3] for x,y in zip(T,U))
 for nn,t in zip(R,U):max_tangent_dot=max(max_tangent_dot,abs(dot(nn,t[:3])))
 for k,AA,BB in [('POSITION',P,Q),('NORMAL',N,R),('TANGENT',T,U)]:
  idx=pr['attributes'][k];a,v,f,off,st=info(g,idx);assert a['componentType']==5126
  assert sum(x['bufferView']==a['bufferView'] for x in g['accessors'])==1 and sum(idx in q['attributes'].values() for m in g['meshes'] for q in m['primitives'])==1
  for j,(x,y) in enumerate(zip(AA,BB)):
   if x!=y:rows[k]+=1
   for c,(u,w) in enumerate(zip(x,y)):
    if u!=w:
     po=off+j*st+c*4;struct.pack_into('<f',buf,po,w);allowed.update(range(po,po+4));counts[k]+=1
  assert arr(g,buf,idx)==BB
  if k=='POSITION':
   a['max'][1]=max(x[1] for x in Q);old['accessors'][idx]['max'][1]=a['max'][1]
 allnames.append(n['name'])
assert g==old and len(buf)==len(b);assert max_embed_err<.000001 and max_tangent_dot<.0002,(max_embed_err,max_tangent_dot)
diff={k for k,(x,y) in enumerate(zip(b,buf)) if x!=y};assert diff<=allowed
print('PASS targets',len(allnames),'rows changed',rows,'float components changed',counts,'actual byte diffs',len(diff),'max roof-embed error m',max_embed_err,'max tangent normal dot',max_tangent_dot)
j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf)
(p/'candidate.glb').write_bytes(out);print('PASS exact selected source arrays including tangent, UVs/indices unchanged; all other GLB metadata and bytes exact',hashlib.sha256(out).hexdigest())
