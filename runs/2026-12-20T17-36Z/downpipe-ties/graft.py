import json,struct,pathlib,hashlib,copy
p=pathlib.Path(__file__).parent

def load(f):
 s=f.read_bytes();n=struct.unpack_from('<I',s,12)[0];return json.loads(s[20:20+n]),s[28+n:]
assert hashlib.sha256((p/'original.glb').read_bytes()).hexdigest()=='302c6ddd43c1f4746c9c0db3f2b5c746fa347adc6f9317f0aa0cf3c95e6a5e36'
g,b=load(p/'original.glb');old=copy.deepcopy(g);buf=bytearray(b);s,sb=load(p/'selected.glb');assert len(g['nodes'])==712 and len(s['nodes'])==3 and [m['name'] for m in s['materials']]==['rooflight'] and g['materials'][14]['name']=='rooflight';mv={};ma={}
def attach(i):
 if i in ma:return ma[i]
 a=copy.deepcopy(s['accessors'][i]);v=a['bufferView']
 if v not in mv:
  n=copy.deepcopy(s['bufferViews'][v]);offset=n.get('byteOffset',0);bytes_=sb[offset:offset+n['byteLength']];assert len(bytes_)==n['byteLength'];buf.extend(b'\0'*((-len(buf))%4));n['byteOffset']=len(buf);n['buffer']=0;buf.extend(bytes_);mv[v]=len(g['bufferViews']);g['bufferViews'].append(n)
 a['bufferView']=mv[v];ma[i]=len(g['accessors']);g['accessors'].append(a);return ma[i]
for node in s['nodes']:
 mesh=copy.deepcopy(s['meshes'][node['mesh']]);assert len(mesh['primitives'])==1 and 'North downpipe visual wall tie' in node['name'];prim=mesh['primitives'][0];assert prim['material']==0
 prim['material']=14;prim['attributes']={k:attach(v) for k,v in prim['attributes'].items()};prim['indices']=attach(prim['indices']);n=copy.deepcopy(node);n['mesh']=len(g['meshes']);g['meshes'].append(mesh);g['scenes'][0]['nodes'].append(len(g['nodes']));g['nodes'].append(n)
for k in ['nodes','meshes','bufferViews','accessors']:assert g[k][:len(old[k])]==old[k]
assert g['scenes'][0]['nodes'][:712]==old['scenes'][0]['nodes'];assert bytes(buf[:len(b)])==b
for k in g:
 if k not in ['nodes','meshes','bufferViews','accessors','scenes','buffers']:assert g[k]==old[k]
assert len(g['nodes'])==715 and len(g['meshes'])==715
buf.extend(b'\0'*((-len(buf))%4));g['buffers'][0]['byteLength']=len(buf);j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4)
out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(buf))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(buf),b'BIN\0')+bytes(buf);(p/'candidate.glb').write_bytes(out)
print('PASS original 712 mesh owners, source BIN prefix, all material/texture data preserved; three exact export visual tie meshes',hashlib.sha256(out).hexdigest())
