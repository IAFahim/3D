import bpy,pathlib
from mathutils import Vector
p=pathlib.Path(__file__).parent

def snap(o):
 return(o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)) if o.type=='MESH' else(o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection))
old={o.name:snap(o) for o in bpy.data.objects};added=[]
for floor,base,top,template,seat in [(1,3.351,3.521,'Table wood foot.004','Deep lounge seat.001'),(2,6.471,6.641,'Table wood foot.008','Deep lounge seat.002')]:
 src=bpy.data.objects[template];sofa=bpy.data.objects[seat];assert len(src.data.vertices)==8 and len(src.data.polygons)==6 and len(src.data.materials)==1 and src.data.materials[0].name=='timber';assert sofa.parent is None
 assert len(sofa.users_collection)==1
 uv=tuple(tuple(v.uv) for v in src.data.uv_layers.active.data);vs=[v.co.copy() for v in src.data.vertices];lo=[min(v[k] for v in vs) for k in range(3)];hi=[max(v[k] for v in vs) for k in range(3)];assert all(hi[k]>lo[k] for k in range(3))
 for i,(x,z) in enumerate([(x,z) for x in [-4.60,-3.76] for z in [2.53,4.60]],1):
  name=f'Upper lounge sofa foot L{floor} {i}';assert name not in bpy.data.objects
  mesh=src.data.copy();mesh.name=name;obj=bpy.data.objects.new(name,mesh);sofa.users_collection[0].objects.link(obj)
  newlo=[x-.0375,-z-.0375,base];newhi=[x+.0375,-z+.0375,top]
  for j,v in enumerate(mesh.vertices):
   v.co=Vector([newlo[k]+(vs[j][k]-lo[k])/(hi[k]-lo[k])*(newhi[k]-newlo[k]) for k in range(3)])
  mesh.update();assert tuple(tuple(v.uv) for v in mesh.uv_layers.active.data)==uv and tuple(mesh.materials)==tuple(src.data.materials)
  added.append(name);print('FOOT',name,newlo,newhi)
bpy.context.view_layer.update();assert len(bpy.data.objects)==len(old)+8 and all(snap(bpy.data.objects[n])==v for n,v in old.items())
for im in bpy.data.images:
 for f in im.packed_files:assert f.filepath.startswith('//'),(im.name,f.filepath)
bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for n in added:bpy.data.objects[n].select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects[added[0]]
bpy.ops.export_scene.gltf(filepath=str(p/'selected.glb'),export_format='GLB',use_selection=True,export_animations=False)
print('PASS',len(old),'existing source records exact; eight local support meshes')
