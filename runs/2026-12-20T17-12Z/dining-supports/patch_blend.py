import bpy,hashlib,json,pathlib
from mathutils import Vector,Matrix
p=pathlib.Path(__file__).parent
# Fingerprint original objects in memory, including topology, materials and UVs; preserve all original file data.
def snapshot(o):
 if o.type!='MESH':return(o.type,tuple(tuple(v) for v in o.matrix_world))
 return(o.type,tuple(tuple(v) for v in o.matrix_world),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers),tuple(c.name for c in o.users_collection))
old={o.name:snapshot(o) for o in bpy.data.objects};coll=bpy.data.collections['2 · Optional apartments · details and rooms'];assert len(coll.objects)==75
for level,n in enumerate(['Dining bench','Dining bench.001','Dining bench.002']):
 seat=bpy.data.objects[n];assert seat.type=='MESH' and len(seat.data.materials)==1 and seat.data.materials[0].name=='timber';points=[seat.matrix_world@v.co for v in seat.data.vertices];lo=[min(v[i] for v in points) for i in range(3)];hi=[max(v[i] for v in points) for i in range(3)];assert all(abs(lo[i]-[-4.70,-1.74,.63+3.12*level][i])<1e-5 and abs(hi[i]-[-3.55,-.68,.74+3.12*level][i])<1e-5 for i in range(3))
 for side,x in enumerate([-4.50,-3.75],1):
  name=f'Dining bench trestle L{level+1}-{side}';assert name not in bpy.data.objects;mesh=seat.data.copy();mesh.name=name;new=bpy.data.objects.new(name,mesh);coll.objects.link(new);new.matrix_world=Matrix.Identity(4);targetlo=[x-.05,-1.56,.231+3.12*level];targethi=[x+.05,-.86,.631+3.12*level];
  for v,point in zip(mesh.vertices,points):v.co=Vector([targetlo[i]+(point[i]-lo[i])/(hi[i]-lo[i])*(targethi[i]-targetlo[i]) for i in range(3)])
  mesh.update();assert len(mesh.materials)==1 and mesh.materials[0].name=='timber';assert all(tuple(v.uv)==(0.16015625,0.28515625) for v in mesh.uv_layers.active.data)
assert all(snapshot(bpy.data.objects[n])==s for n,s in old.items());assert len(bpy.data.objects)==len(old)+6 and len(coll.objects)==81
bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True);print('BLEND PASS original objects preserved',len(old),'six new timber supports')
