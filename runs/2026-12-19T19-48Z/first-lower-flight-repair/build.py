import bpy,pathlib
from collections import Counter
P=pathlib.Path(__file__).parent
src=bpy.data.objects["ramp handrail leg 11.9 -5.9"];assert src.data.materials[0].name=="trim" and tuple(src.data.uv_layers.active.data[0].uv)==(.33203125,.43359375)
def snap(o):
 return (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(p.vertices) for p in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)) if o.type=='MESH' else (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection))
old={o.name:snap(o) for o in bpy.data.objects};assert len(old)==483
new=[]
for k in range(11):
 tread=bpy.data.objects[f"link 1 lower tread {k+1:02d}"]
 top=max((tread.matrix_world@v.co).z for v in tread.data.vertices)
 ymid=sum((min((tread.matrix_world@v.co).y for v in tread.data.vertices),max((tread.matrix_world@v.co).y for v in tread.data.vertices)))/2
 for kind,a,b in [("west",4.403,4.412),("east",5.728,5.812)]:
  name=f"Link 1 lower guard {kind} foot bridge {k+1:02d}";c,d=ymid-.05,ymid+.05;z0,z1=top-.012,top+.002

  vs=[(a,c,z0),(b,c,z0),(b,d,z0),(a,d,z0),(a,c,z1),(b,c,z1),(b,d,z1),(a,d,z1)]
  faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
  mesh=bpy.data.meshes.new(name+" mesh");mesh.from_pydata(vs,[],faces);mesh.update()
  assert len(mesh.vertices)==8 and len(mesh.polygons)==6 and mesh.polygons[0].normal.z<-.99 and mesh.polygons[1].normal.z>.99
  edges=Counter(tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1]));assert len(edges)==12 and set(edges.values())=={2}
  mesh.materials.append(src.data.materials[0]);uv=mesh.uv_layers.new(name=src.data.uv_layers.active.name)
  for l in uv.data:l.uv=src.data.uv_layers.active.data[0].uv
  o=bpy.data.objects.new(name,mesh);src.users_collection[0].objects.link(o);new.append(o)
bpy.context.view_layer.update()
assert len(bpy.data.objects)==505 and all(snap(bpy.data.objects[n])==v for n,v in old.items())
bpy.ops.wm.save_as_mainfile(filepath=str(P/"candidate.blend"),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for o in new:o.select_set(True)
bpy.context.view_layer.objects.active=new[0]
bpy.ops.export_scene.gltf(filepath=str(P/"selected.glb"),export_format='GLB',use_selection=True,export_animations=False)
print('SOURCE PASS 483 existing objects, 22 new closed 8-vertex support fixtures, trim UV exact')
