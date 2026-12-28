import bpy, json, sys, hashlib
from pathlib import Path
from mathutils import Vector
base=Path(bpy.data.filepath)
assert hashlib.sha256(base.read_bytes()).hexdigest()=='b5868ca75361a0e1ef3ad94a94785213e78d69c55009d62d26ff9573b5bdcd4d'
target=2.625
names={f'Apartment {l} rain-lane door · {hinge} hinge' for l in (1,2,3) for hinge in ('low','high')}
def geom(o):
 return (tuple(tuple(r) for r in o.matrix_world), tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(p.vertices) for p in o.data.polygons),tuple(m.name for m in o.data.materials), tuple(tuple(t.uv) for u in o.data.uv_layers for t in u.data),tuple(c.name for c in o.users_collection))
before={o.name:geom(o) for o in bpy.data.objects if o.type=='MESH'}
collections={o.name:tuple(c.name for c in o.users_collection) for o in bpy.data.objects}
for name in sorted(names):
 o=bpy.data.objects[name]; assert o.type=='MESH' and len(o.data.vertices)==8 and o.data.users==1
 assert [m.name for m in o.data.materials]==['steel']
 m=o.matrix_world.copy(); inv=m.inverted(); points=[m@v.co for v in o.data.vertices]
 # Blender (x,y,z) to glTF (x,z,-y)
 assert abs(min(p.y for p in points)+2.6110000610351562)<1e-6
 assert abs(max(p.y for p in points)+2.559000015258789)<1e-6
 changed=0
 for v in o.data.vertices:
  world=m@v.co
  if abs(world.y+2.6110000610351562)<1e-6:
   world.y=-target; v.co=inv@world; changed+=1
 assert changed==4
 o.data.update()
 after=[m@v.co for v in o.data.vertices]
 assert abs(min(p.y for p in after)+target)<1e-6
 assert abs(max(p.y for p in after)+2.559000015258789)<1e-6
 print('UPDATED',name,'4 vertices')
after={o.name:geom(o) for o in bpy.data.objects if o.type=='MESH'}
assert before.keys()==after.keys()
for name,old in before.items():
 if name not in names: assert after[name]==old,name
 else:
  new=after[name];assert new[0]==old[0] and new[2:]==old[2:]
  assert sum(a!=b for a,b in zip(old[1],new[1]))==4
assert collections=={o.name:tuple(c.name for c in o.users_collection) for o in bpy.data.objects}
print('Protected exact meshes',len(before)-6, 'objects',len(collections))
out=Path(sys.argv[sys.argv.index('--')+1])
bpy.ops.wm.save_as_mainfile(filepath=str(out),relative_remap=False)
# Separate selected export used only to match all six target mesh tuples.
bpy.ops.object.select_all(action='DESELECT')
for name in names:bpy.data.objects[name].select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out.parent/'source-hinges.glb'),export_format='GLB',use_selection=True,export_animations=False,export_texcoords=True,export_normals=True,export_materials='EXPORT')
