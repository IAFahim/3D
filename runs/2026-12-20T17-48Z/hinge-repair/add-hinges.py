import bpy,sys,os,math
from mathutils import Vector
root=sys.argv[sys.argv.index("--")+1]
col=bpy.data.collections["01 Concourse, curb, and boarding structure"]
source=bpy.data.objects["Counter head support 1 left"]; assert source.type=="MESH" and len(source.data.vertices)==8
lo=[min(v.co[i] for v in source.data.vertices) for i in range(3)];hi=[max(v.co[i] for v in source.data.vertices) for i in range(3)]
navy=source.data.materials[0]; uv=tuple(source.data.uv_layers.active.data[0].uv)
assert navy.name=="navy" and uv==(.56640625,.25390625)
new=[]
for leaf,x in enumerate((16.8,19.01),1):
 for level,h in (("lower",.45),("upper",1.95)):
  name=f"Restroom {leaf} {level} hinge bracket"
  mesh=source.data.copy();mesh.name=name
  bounds=[(x-.018,x+.018),(-.087,-.060),(h-.04,h+.04)]
  for v in mesh.vertices:v.co=Vector([bounds[k][0]+(v.co[k]-lo[k])/(hi[k]-lo[k])*(bounds[k][1]-bounds[k][0]) for k in range(3)])
  mesh.update();obj=bpy.data.objects.new(name,mesh);col.objects.link(obj);new.append(obj)
  name=f"Restroom {leaf} {level} hinge pin"
  # 16-sided closed cylinder; mesh coordinates already in Blender world space with +Z axis.
  vertices=[(x+.015*math.cos(2*math.pi*i/16),-.096+.015*math.sin(2*math.pi*i/16),h+z) for z in (-.04,.04) for i in range(16)]
  faces=[tuple(reversed(range(16))),tuple(range(16,32))]+[(i,(i+1)%16,16+(i+1)%16,16+i) for i in range(16)]
  mesh=bpy.data.meshes.new(name);mesh.from_pydata(vertices,[],faces);mesh.update();mesh.materials.append(navy)
  layer=mesh.uv_layers.new(name=source.data.uv_layers.active.name)
  for loop in layer.data:loop.uv=uv
  obj=bpy.data.objects.new(name,mesh);col.objects.link(obj);new.append(obj)
assert len(new)==8
for o in new:assert [m.name for m in o.data.materials]==["navy"]
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,"candidate.blend"),compress=True)
for o in bpy.context.selected_objects:o.select_set(False)
for o in new:o.select_set(True)
bpy.context.view_layer.objects.active=new[0]
bpy.ops.export_scene.gltf(filepath=os.path.join(root,"supports.glb"),export_format="GLB",use_selection=True,export_animations=False)
