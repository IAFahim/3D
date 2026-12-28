import bpy,pathlib
from collections import Counter
P=pathlib.Path(__file__).parent
src=bpy.data.objects["ramp handrail leg 11.9 -5.9"];assert src.data.materials[0].name=="trim" and tuple(src.data.uv_layers.active.data[0].uv)==(.33203125,.43359375)
def snap(o):
 return (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(p.vertices) for p in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)) if o.type=='MESH' else (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection))
old={o.name:snap(o) for o in bpy.data.objects};assert len(old)==474
positions=[("west",13.42,y) for y in [12.25,14.51,16.77]]+[("east",20.80,y) for y in [12.25,14.51,16.77]]+[("front",x,11.65) for x in [14,17.1,20.2]]
new=[]
for i,(kind,x,y) in enumerate(positions):
 name=f"Reading court {kind} trim support {i%3+1:02d}";a,b=x-.06,x+.06;c,d=y-.06,y+.06;z0,z1=.448,.972
 vs=[(a,c,z0),(b,c,z0),(b,d,z0),(a,d,z0),(a,c,z1),(b,c,z1),(b,d,z1),(a,d,z1)]
 faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
 mesh=bpy.data.meshes.new(name+" mesh");mesh.from_pydata(vs,[],faces);mesh.update()
 assert len(mesh.vertices)==8 and len(mesh.polygons)==6 and mesh.polygons[0].normal.z<-.99 and mesh.polygons[1].normal.z>.99
 edges=Counter(tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1]));assert len(edges)==12 and set(edges.values())=={2}
 mesh.materials.append(src.data.materials[0]);uv=mesh.uv_layers.new(name=src.data.uv_layers.active.name)
 for l in uv.data:l.uv=src.data.uv_layers.active.data[0].uv
 o=bpy.data.objects.new(name,mesh);src.users_collection[0].objects.link(o);new.append(o)
bpy.context.view_layer.update()
assert len(bpy.data.objects)==483 and all(snap(bpy.data.objects[n])==v for n,v in old.items())
bpy.ops.wm.save_as_mainfile(filepath=str(P/"candidate.blend"),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for o in new:o.select_set(True)
bpy.context.view_layer.objects.active=new[0]
bpy.ops.export_scene.gltf(filepath=str(P/"selected.glb"),export_format='GLB',use_selection=True,export_animations=False)
print('SOURCE PASS 474 existing objects, 9 new closed 8-vertex support fixtures, trim UV exact')
