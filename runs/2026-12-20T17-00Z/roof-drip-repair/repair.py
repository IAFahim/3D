import bpy,pathlib,struct,json
p=pathlib.Path(__file__).parent
def snap(o):
 return (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection),tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)) if o.type=='MESH' else (o.type,tuple(tuple(v) for v in o.matrix_world),tuple(c.name for c in o.users_collection))
old={o.name:snap(o) for o in bpy.data.objects}
moves={'North two-room sleeping range · drip-edge rail':(1,.02,76,2,-.02),'East grandparents wing · drip-edge rail':(0,.02,130,0,.02),'West detached kitchen · drip-edge rail':(0,-.02,184,0,-.02)}
for name,(axis,d,*_) in moves.items():
 o=bpy.data.objects[name];assert o.parent is None and len(o.data.vertices)==8 and o.type=='MESH'
 o.location[axis]+=d
bpy.context.view_layer.update()
for name,prior in old.items():
 now=snap(bpy.data.objects[name])
 if name not in moves:assert now==prior,name
 else:
  a,d,*_=moves[name];assert now[:1]==prior[:1] and now[2:]==prior[2:]
  for row in range(4):
   for col in range(4):
    assert abs(now[1][row][col]-prior[1][row][col]-(d if row==a and col==3 else 0))<1e-6,(name,row,col)
for im in bpy.data.images:
 for q in im.packed_files:assert q.filepath.startswith('//')
bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
print('SOURCE PASS',len(old),'objects; only 3 parentless rail transforms')
b=(p/'base.glb').read_bytes()
magic,ver,sz,jsz,ty=struct.unpack_from('<4sIIII',b);assert magic==b'glTF' and ver==2 and sz==len(b) and ty==0x4e4f534a
j=json.loads(b[20:20+jsz]);f32=lambda x:struct.unpack('<f',struct.pack('<f',x))[0]
for name,(axis,d,n,c,dx) in moves.items():
 node=j['nodes'][n];assert node['name']==name,(name,node['name'])
 oldvalue=node['translation'][c];node['translation'][c]=f32(oldvalue+dx)
 print(name,n,oldvalue,node['translation'][c])
js=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
tail=b[20+jsz:];out=struct.pack('<4sIIII',magic,ver,20+len(js)+len(tail),len(js),ty)+js+tail
(p/'candidate.glb').write_bytes(out)
print('GLB PASS original BIN exact',len(tail))
