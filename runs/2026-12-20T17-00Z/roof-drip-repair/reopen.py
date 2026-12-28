import bpy,pathlib,hashlib,json,struct
p=pathlib.Path(__file__).parent
def snapshot(path):
 bpy.ops.wm.open_mainfile(filepath=str(path))
 out={}
 for o in bpy.data.objects:
  row=[o.type,[list(r) for r in o.matrix_world],sorted(c.name for c in o.users_collection),o.parent.name if o.parent else None]
  if o.type=='MESH':row.extend([[list(v.co) for v in o.data.vertices],[list(q.vertices) for q in o.data.polygons],[m.name for m in o.data.materials],[[l.name,[list(v.uv) for v in l.data]] for l in o.data.uv_layers]])
  out[o.name]=row
 tex={im.name:([im.size[0],im.size[1]],[(q.filepath,hashlib.sha256(q.packed_file.data).hexdigest()) for q in im.packed_files]) for im in bpy.data.images}
 return out,tex
a,ta=snapshot(p/'base.blend');b,tb=snapshot(p/'candidate.blend')
assert a.keys()==b.keys() and ta==tb
moves={'North two-room sleeping range · drip-edge rail':(1,.02,76,2,-.02),'East grandparents wing · drip-edge rail':(0,.02,130,0,.02),'West detached kitchen · drip-edge rail':(0,-.02,184,0,-.02)}
for name,x in a.items():
 y=b[name]
 if name not in moves:assert x==y,name
 else:
  axis,d,*_=moves[name];assert x[0]==y[0] and x[2:]==y[2:]
  for i in range(4):
   for j in range(4):
    assert abs(y[1][i][j]-x[1][i][j]-(d if i==axis and j==3 else 0))<1e-6
print('REOPEN exact',len(a)-3,'untouched objects, 3 transforms, all mesh/material/UV data and',len(ta),'images exact')
def glb(path):
 z=path.read_bytes();n=struct.unpack_from('<I',z,12)[0];return json.loads(z[20:20+n]),z[20+n:]
j,c=glb(p/'base.glb');k,d=glb(p/'candidate.glb');assert c==d
for name,(_,_,idx,ax,dx) in moves.items():
 assert k['nodes'][idx]['name']==name and abs(k['nodes'][idx]['translation'][ax]-j['nodes'][idx]['translation'][ax]-dx)<1e-6
 k['nodes'][idx]['translation'][ax]=j['nodes'][idx]['translation'][ax]
assert j==k
print('GLB exact',len(j['nodes'])-3,'untouched node entries, entire BIN identical',len(c))
