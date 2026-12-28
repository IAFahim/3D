import pathlib,struct,json,copy
P=pathlib.Path(__file__).parent
def read(n):
 b=(P/n).read_bytes();m,v,sz,jsz,jtag=struct.unpack_from('<4sIIII',b)
 assert (m,v,sz,jtag)==(b'glTF',2,len(b),0x4e4f534a)
 j=json.loads(b[20:20+jsz]);bsz,btag=struct.unpack_from('<II',b,20+jsz);assert btag==0x004e4942 and len(b)==28+jsz+bsz
 return j,b[28+jsz:]
base,b=read('base.glb');sel,s=read('selected.glb')
assert len(base['nodes'])==483 and len(sel['nodes'])==len(sel['meshes'])==22 and len(b)==base['buffers'][0]['byteLength']
new=copy.deepcopy(base);out=bytearray(b)
for snode in sel['nodes']:
 assert 'mesh' in snode and snode['name'].startswith('Link 1 lower guard ') and 'children' not in snode
 mesh=copy.deepcopy(sel['meshes'][snode['mesh']]);assert len(mesh['primitives'])==1
 prim=mesh['primitives'][0];assert sel['materials'][prim['material']]['name']==base['materials'][3]['name']=='trim';prim['material']=3
 mapping={}
 for ai in [*prim['attributes'].values(),prim['indices']]:
  if ai in mapping:continue
  a=copy.deepcopy(sel['accessors'][ai]);v=copy.deepcopy(sel['bufferViews'][a['bufferView']]);off=v.get('byteOffset',0);raw=s[off:off+v['byteLength']]
  assert len(raw)==v['byteLength'] and v['buffer']==0
  out.extend(bytes(-len(out)%4));v['byteOffset']=len(out);out.extend(raw)
  a['bufferView']=len(new['bufferViews']);new['bufferViews'].append(v);mapping[ai]=len(new['accessors']);new['accessors'].append(a)
 prim['attributes']={k:mapping[v] for k,v in prim['attributes'].items()};prim['indices']=mapping[prim['indices']]
 assert new['accessors'][prim['indices']]['count']==36
 node=copy.deepcopy(snode);node['mesh']=len(new['meshes']);new['meshes'].append(mesh);new['scenes'][0]['nodes'].append(len(new['nodes']));new['nodes'].append(node)
out.extend(bytes(-len(out)%4));new['buffers'][0]['byteLength']=len(out)
js=json.dumps(new,ensure_ascii=False,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
(P/'candidate.glb').write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(js)+len(out),len(js),0x4e4f534a)+js+struct.pack('<II',len(out),0x004e4942)+out)
j2,b2=read('candidate.glb');assert b2[:len(b)]==b
for k in ['nodes','meshes','accessors','bufferViews']:j2[k]=j2[k][:len(base[k])]
j2['scenes'][0]['nodes']=j2['scenes'][0]['nodes'][:len(base['scenes'][0]['nodes'])];j2['buffers'][0]['byteLength']=len(b)
assert j2==base
print('GLB PASS exact old JSON 483 owners and BIN prefix bytes',len(b),'appended',len(out)-len(b),'22 closed12-triangle posts')
