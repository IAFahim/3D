import bpy,pathlib,hashlib
P=pathlib.Path(__file__).parent
name="Right central gable timber batten"
def val(x):
 try:return list(x)
 except TypeError:return x
def snap(f):
 bpy.ops.wm.open_mainfile(filepath=str(P/f))
 objs={}
 for o in bpy.data.objects:
  arr=[o.type,tuple(tuple(r) for r in o.matrix_world),tuple(c.name for c in o.users_collection),o.parent.name if o.parent else None,{k:(v.to_list() if hasattr(v,"to_list") else v) for k,v in o.items()}]
  if o.type=='MESH':
   arr.extend([tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(p.vertices) for p in o.data.polygons),tuple(p.material_index for p in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)])
  objs[o.name]=arr
 mats={}
 for m in bpy.data.materials:
  mats[m.name]=([(n.name,n.type,getattr(getattr(n,'image',None),'name',None),[(i.name,val(i.default_value)) for i in n.inputs if hasattr(i,'default_value')]) for n in m.node_tree.nodes],[(l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links])
 ims={i.name:(i.filepath,tuple((p.filepath,hashlib.sha256(p.packed_file.data).hexdigest()) for p in i.packed_files)) for i in bpy.data.images}
 actions=[a.name for a in bpy.data.actions]
 return objs,mats,ims,actions
a=snap('base.blend');b=snap('candidate.blend')
new=b[0].pop(name)
for i,(x,y) in enumerate(zip(a,b)):
 if x!=y:
  print('DIFF',i)
  if isinstance(x,dict):
   for k in x:
    if x[k]!=y[k]:print(k,[(j,str(v)[:250],str(w)[:250]) for j,(v,w) in enumerate(zip(x[k],y[k])) if v!=w][:8])
assert a==b
print('REOPEN exact',len(a[0]),'objects',len(a[1]),'materials',len(a[2]),'packed images',len(a[3]),'actions')
assert all(path.startswith('//') and all(p[0]==path for p in packed) for path,packed in a[2].values())
o=bpy.data.objects[name];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=str(P/'selected-reopened.glb'),export_format='GLB',use_selection=True,export_animations=False)
