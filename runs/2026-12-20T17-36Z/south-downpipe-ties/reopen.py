import bpy,pathlib,sys,hashlib,json
d=pathlib.Path(__file__).parent;arm=sys.argv[sys.argv.index('--')+1]
def obj(o):
 z=[o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection)]
 if o.type=='MESH':z.extend([tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)])
 return z
objects={o.name:obj(o) for o in bpy.data.objects};assert len(objects)==(801 if arm=='candidate' else 798);images={i.name:(i.filepath,tuple(i.size),[hashlib.sha256(p.packed_file.data).hexdigest() for p in i.packed_files]) for i in bpy.data.images}
if arm=='candidate':assert all(p.filepath.startswith('//') for im in bpy.data.images for p in im.packed_files)
materials={m.name:(tuple((n.name,n.type) for n in m.node_tree.nodes),tuple((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links)) if m.use_nodes else () for m in bpy.data.materials}
actions={a.name:tuple(a.frame_range) for a in bpy.data.actions}
(d/(arm+'-fingerprint.json')).write_text(json.dumps({'objects':objects,'images':images,'materials':materials,'actions':actions},sort_keys=True))
print('REOPEN',arm,len(objects),len(materials),len(actions),len(images))
if arm=='candidate':
 bpy.ops.object.select_all(action='DESELECT')
 names=[f'South downpipe visual wall tie {i}' for i in range(1,4)];assert all(n in objects for n in names)
 for n in names:bpy.data.objects[n].select_set(True)
 bpy.context.view_layer.objects.active=bpy.data.objects[sorted(names)[0]]
 bpy.ops.export_scene.gltf(filepath=str(d/'selected-reopened.glb'),export_format='GLB',use_selection=True,export_animations=False)
