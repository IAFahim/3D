import bpy,hashlib,json,pathlib,sys
d=pathlib.Path(__file__).parent;arm=sys.argv[sys.argv.index('--')+1]
skip={f'Arrival stair · tread {i}' for i in range(1,4)}
def obj(o):
 z=[o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),list(o.keys())]
 if o.type=='MESH':z.extend([tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)])
 return z
protected={o.name:obj(o) for o in bpy.data.objects if o.name not in skip}
images={i.name:(i.filepath,tuple(i.size),[hashlib.sha256(p.packed_file.data).hexdigest() for p in i.packed_files]) for i in bpy.data.images}
if arm=='candidate':assert all(p.filepath.startswith('//') for im in bpy.data.images for p in im.packed_files)
material={m.name:(tuple((n.name,n.type) for n in m.node_tree.nodes),tuple((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links)) if m.use_nodes else () for m in bpy.data.materials}
actions={a.name:tuple(a.frame_range) for a in bpy.data.actions}
(d/(arm+'-protected.json')).write_text(json.dumps({'objects':protected,'images':images,'materials':material,'actions':actions},sort_keys=True))
if arm=='candidate':
 assert all(len(bpy.data.objects[n].data.vertices)==8 and len(bpy.data.objects[n].data.polygons)==6 for n in skip)
 bpy.ops.object.select_all(action='DESELECT')
 for n in skip:bpy.data.objects[n].select_set(True)
 bpy.context.view_layer.objects.active=bpy.data.objects[sorted(skip)[0]]
 bpy.ops.export_scene.gltf(filepath=str(d/'selected-reopened.glb'),export_format='GLB',use_selection=True,export_animations=False)
print('REOPEN',arm,len(protected),len(material),len(images),len(actions))
