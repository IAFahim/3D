import bpy,pathlib
from mathutils import Vector
p=pathlib.Path(__file__).parent

def geom(o):
 return (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(p.vertices) for p in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)) if o.type=='MESH' else (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection))
old={o.name:geom(o) for o in bpy.data.objects};affected=[]
for i in range(1,4):
 o=bpy.data.objects[f'Arrival stair · tread {i}']; hi=bpy.data.objects[f'Arrival stair · tread {i+1}']
 assert o.matrix_world.is_identity and hi.matrix_world.is_identity and len(o.data.vertices)==8 and len(o.data.polygons)==6 and o.data.users==1
 # Blender -Y is exported +Z. The concealed inward face is the largest Y of the lower tread.
 y=max(float(v.co.y) for v in o.data.vertices); target=min(float(v.co.y) for v in hi.data.vertices)
 assert abs(y-target-.02)<1e-6,(i,y,target)
 n=0
 for v in o.data.vertices:
  if abs(float(v.co.y)-y)<1e-7:v.co.y=target;n+=1
 assert n==4
 o.data.update();affected.append(o.name);print('TRIM',o.name,y,target,n)
assert len(bpy.data.objects)==len(old) and all(geom(bpy.data.objects[n])==v for n,v in old.items() if n not in affected)
for name in affected:
 a=old[name];b=geom(bpy.data.objects[name]);assert a[:3]==b[:3] and a[4:]==b[4:]
 assert sum(x!=y for x,y in zip(a[3],b[3]))==4
 for x,y in zip(a[3],b[3]):assert x[0]==y[0] and x[2]==y[2]
for im in bpy.data.images:
 for q in im.packed_files:
  assert q.filepath.startswith('//'),(im.name,q.filepath)
bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for n in affected:bpy.data.objects[n].select_set(True)
bpy.context.view_layer.objects.active=bpy.data.objects[affected[0]]
bpy.ops.export_scene.gltf(filepath=str(p/'selected.glb'),export_format='GLB',use_selection=True,export_animations=False)
print('SOURCE PASS',len(old),'objects, 12 local vertices moved only')
