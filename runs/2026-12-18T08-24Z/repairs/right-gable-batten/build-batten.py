import bpy, pathlib, math
from collections import Counter
P=pathlib.Path(__file__).parent
name="Right central gable timber batten"
src=bpy.data.objects["Front wooden framing posts"]
assert len(src.users_collection)==1 and len(src.data.materials)==1
uvs=set(tuple(l.uv) for l in src.data.uv_layers.active.data)
assert len(uvs)==1
uv=next(iter(uvs))
# Blender (X, Y=-GLB Z, Z=GLB Y); pentagon cross section
y0,yc,y1=1.310,1.350,1.390
bottom=.820
def top(y):return 2.996-(.810/1.580)*abs(y-yc)
section=[(y0,bottom),(y1,bottom),(y1,top(y1)),(yc,top(yc)),(y0,top(y0))]
verts=[(x,y,z) for x in (3.581,3.616) for y,z in section]
faces=[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,(i+1)%5+5,i+5) for i in range(5)]
mesh=bpy.data.meshes.new(name+" · mesh")
mesh.from_pydata(verts,[],faces);mesh.update()
assert len(mesh.vertices)==10 and len(mesh.polygons)==7
# Every undirected edge belongs to exactly two oppositely directed loops.
edges=Counter(tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1]))
assert set(edges.values())=={2}
assert mesh.polygons[0].normal.x < -.99 and mesh.polygons[1].normal.x > .99
mesh.materials.append(src.data.materials[0]); layer=mesh.uv_layers.new(name=src.data.uv_layers.active.name)
for loop in layer.data:loop.uv=uv
ob=bpy.data.objects.new(name,mesh);src.users_collection[0].objects.link(ob)
bpy.context.view_layer.update()
# Save before selection/export modifications, retaining inherited relative paths exactly.
bpy.ops.wm.save_as_mainfile(filepath=str(P/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
bpy.ops.export_scene.gltf(filepath=str(P/'selected.glb'),export_format='GLB',use_selection=True,export_animations=False)
print('BUILT',name,len(mesh.vertices),len(mesh.polygons),uv,src.data.materials[0].name)
