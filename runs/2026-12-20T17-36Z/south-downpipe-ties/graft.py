import json,struct,pathlib,hashlib,copy
p=pathlib.Path(__file__).parent

def load(f):
 s=f.read_bytes();n=struct.unpack_from('<I',s,12)[0];return json.loads(s[20:20+n]),s[28+n:]
assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='50a88d15c3e057a83a2c70af68515edd877d8f9545cd46a8c5b5a47a3c26b541'
g,b=load(p/'original.glb');old=copy.deepcopy(g);buf=bytearray(b);s,sb=load(p/'selected-reopened.glb');assert len(g['nodes'])==716 and len(s['nodes'])==3 and [m['name'] for m in s['materials']]==['rooflight'] and g['materials'][14]['name']=='rooflight';mv={};ma={}
assert len(b)==544636 and hashlib.sha256(b).hexdigest()=='3c81806317b3f2bf644c085b61ed6ac511586ab0eda0c373696c31ed86e94069'
def material(g,b,i):
 def normalized(v):
  if isinstance(v,dict):
   if 'index' in v and all(k in ('index','texCoord','scale','strength','extensions') for k in v):
    t=g['textures'][v['index']];im=g['images'][t['source']];bv=g['bufferViews'][im['bufferView']];off=bv.get('byteOffset',0);image=b[off:off+bv['byteLength']];assert len(image)==bv['byteLength']
    return {**{k:normalized(z) for k,z in v.items() if k!='index'},'texture':{'imageSha256':hashlib.sha256(image).hexdigest(),'mimeType':im['mimeType'],'sampler':g['samplers'][t['sampler']]}}
   return {k:normalized(z) for k,z in v.items()}
  if isinstance(v,list):return [normalized(z) for z in v]
  return v
 return normalized(g['materials'][i])
assert material(g,b,14)==material(s,sb,0)
def attach(i):
 if i in ma:return ma[i]
 a=copy.deepcopy(s['accessors'][i]);v=a['bufferView']
 if v not in mv:
  n=copy.deepcopy(s['bufferViews'][v]);offset=n.get('byteOffset',0);bytes_=sb[offset:offset+n['byteLength']];assert len(bytes_)==n['byteLength'];buf.extend(b'\0'*((-len(buf))%4));n['byteOffset']=len(buf);n['buffer']=0;buf.extend(bytes_);mv[v]=len(g['bufferViews']);g['bufferViews'].append(n)
 a['bufferView']=mv[v];ma[i]=len(g['accessors']);g['accessors'].append(a);return ma[i]
for node in s['nodes']:
 mesh=copy.deepcopy(s['meshes'][node['mesh']]);assert len(mesh['primitives'])==1 and node['name'] in [f'South downpipe visual wall tie {i}' for i in range(1,4)];prim=mesh['primitives'][0];assert prim['material']==0
 prim['material']=14;prim['attributes']={k:attach(v) for k,v in prim['attributes'].items()};prim['indices']=attach(prim['indices']);n=copy.deepcopy(node);n['mesh']=len(g['meshes']);g['meshes'].append(mesh);g['scenes'][0]['nodes'].append(len(g['nodes']));g['nodes'].append(n)
for k in ['nodes','meshes','bufferViews','accessors']:assert g[k][:len(old[k])]==old[k]
assert g['scenes'][0]['nodes'][:716]==old['scenes'][0]['nodes'];assert bytes(buf[:len(b)])==b
for k in g:
 if k not in ['nodes','meshes','bufferViews','accessors','scenes','buffers']:assert g[k]==old[k]
assert len(g['nodes'])==719 and len(g['meshes'])==719
buf.extend(b'\0'*((-len(buf))%4));g['buffers'][0]['byteLength']=len(buf);j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf);(p/'candidate.glb').write_bytes(out)
print('PASS original 716 mesh owners, source BIN prefix, all material/texture data preserved; three exact reopened export visual ties',hashlib.sha256(out).hexdigest())
