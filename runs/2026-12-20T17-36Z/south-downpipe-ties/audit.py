import bpy,hashlib
from mathutils import Vector
assert hashlib.sha256(open(bpy.data.filepath,'rb').read()).hexdigest()=='d582beec826be2896d8d8d437570b67ee00d01f2aedd8f960862a6534198b794'
for o in bpy.data.objects:
 if o.type!='MESH': continue
 p=[o.matrix_world @ Vector(v) for v in o.bound_box];lo=[min(v[i] for v in p) for i in range(3)];hi=[max(v[i] for v in p) for i in range(3)]
 if 'rainwater visual downpipe' in o.name or (lo[0]<15.0 and hi[0]>14.8 and -lo[1]>1.5 and -hi[1]<2.3 and lo[2]<5.5 and hi[2]>.7):
  print(o.name, [round(x,5) for x in lo],[round(x,5) for x in hi])
