import bpy,pathlib,hashlib,json,sys
p=pathlib.Path(__file__).parent
names=[f'{i} front shade fin 1/{i-342}' for i in [342,343,344]]
def snap(o):
 data=[o.type,tuple(tuple(r) for r in o.matrix_world),tuple(c.name for c in o.users_collection),dict(o.items()),o.parent.name if o.parent else None]
 if o.type=='MESH':data += [tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(q.material_index for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)]
 return data
old={o.name:snap(o) for o in bpy.data.objects}
if '--reopen' not in sys.argv: assert hashlib.sha256(pathlib.Path(bpy.data.filepath).read_bytes()).hexdigest()=='94af5e5f58c985001ecafac23a3b22832aaa969242af2368693d68e2669ae7dd'
def fingerprint():
 return {'objects':{o.name:snap(o) for o in bpy.data.objects},'materials':{m.name:(tuple((n.name,n.type) for n in m.node_tree.nodes),tuple((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links)) if m.use_nodes else () for m in bpy.data.materials},'images':{i.name:(i.filepath,tuple(i.size),[hashlib.sha256(f.packed_file.data).hexdigest() for f in i.packed_files]) for i in bpy.data.images},'actions':{a.name:tuple(a.frame_range) for a in bpy.data.actions}}
if '--reopen' in sys.argv:
 (p/'reopened-fingerprint.json').write_text(json.dumps(fingerprint(),sort_keys=True))
else:
 (p/'original-fingerprint.json').write_text(json.dumps(fingerprint(),sort_keys=True))
 for name in names:
  o=bpy.data.objects[name];assert o.matrix_world.is_identity and len(o.data.vertices)==8 and len(o.data.polygons)==6 and o.data.users==1
  changed=[v.index for v in o.data.vertices if abs(v.co.z-3.46)<1e-6];assert changed==[0,1,4,5]
  for i in changed:o.data.vertices[i].co.z=3.239
  o.data.update();before=old[name];after=snap(o);assert before[:5]==after[:5] and before[6:]==after[6:]
  assert sum(x!=y for x,y in zip(before[5],after[5]))==4
  print('FIN',name,changed,flush=True)
 assert all(snap(bpy.data.objects[n])==v for n,v in old.items() if n not in names)
 (p/'candidate-fingerprint.json').write_text(json.dumps(fingerprint(),sort_keys=True))
 bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for name in names:bpy.data.objects[name].select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects[names[0]]
bpy.ops.export_scene.gltf(filepath=str(p/('selected-reopened.glb' if '--reopen' in sys.argv else 'selected.glb')),export_format='GLB',use_selection=True,export_animations=False,export_extras=True)
