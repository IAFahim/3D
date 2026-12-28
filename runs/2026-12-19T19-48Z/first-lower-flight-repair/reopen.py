import bpy,pathlib,hashlib
P=pathlib.Path(__file__).parent
def snap(path):
 bpy.ops.wm.open_mainfile(filepath=str(path));out={}
 for o in bpy.data.objects:
  row=[o.type,[list(x) for x in o.matrix_world],sorted(c.name for c in o.users_collection),o.parent.name if o.parent else None,sorted((k,repr(o[k])) for k in o.keys())]
  if o.type=='MESH':row.extend([[list(v.co) for v in o.data.vertices],[(list(p.vertices),p.material_index,p.use_smooth) for p in o.data.polygons],[m.name for m in o.data.materials],[(l.name,[list(v.uv) for v in l.data]) for l in o.data.uv_layers]])
  out[o.name]=row
 tex={im.name:(im.filepath,tuple(im.size),[(q.filepath,hashlib.sha256(q.packed_file.data).hexdigest()) for q in im.packed_files]) for im in bpy.data.images}
 mats={m.name:(m.use_nodes,sorted([(n.name,n.bl_idname,getattr(getattr(n,'image',None),'name',None)) for n in m.node_tree.nodes]) if m.node_tree else [],sorted((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links) if m.node_tree else []) for m in bpy.data.materials}
 return out,tex,mats
a,ta,ma=snap(P/'base.blend');b,tb,mb=snap(P/'candidate.blend')
assert len(a)==483 and len(b)==505 and set(a)<set(b) and all(a[n]==b[n] for n in a),[n for n in a if a[n]!=b[n]]
assert ta==tb and ma==mb
new=set(b)-set(a);assert all(n.startswith('Link 1 lower guard ') for n in new)
print('REOPEN PASS 483 objects 8 material graphs and 1 inherited image exact; 22 new supports')
bpy.ops.object.select_all(action='DESELECT')
for n in new:bpy.data.objects[n].select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects[sorted(new)[0]]
bpy.ops.export_scene.gltf(filepath=str(P/'selected-reopened.glb'),export_format='GLB',use_selection=True,export_animations=False)
assert (P/'selected.glb').read_bytes()==(P/'selected-reopened.glb').read_bytes()
print('REOPEN SELECTED EXPORT BYTE EXACT')
