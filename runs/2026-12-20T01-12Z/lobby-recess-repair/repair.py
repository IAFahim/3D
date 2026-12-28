import bpy,pathlib,hashlib,json,sys,collections
p=pathlib.Path(__file__).parent
target='283 street lobby support'; landing='288 front full landing 0'
def snap(o):
 data=[o.type,tuple(tuple(r) for r in o.matrix_world),tuple(c.name for c in o.users_collection),dict(o.items()),o.parent.name if o.parent else None]
 if o.type=='MESH':data += [tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple(q.material_index for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)]
 return data
def fingerprint():
 return {'objects':{o.name:snap(o) for o in bpy.data.objects},'materials':{m.name:(tuple((n.name,n.type) for n in m.node_tree.nodes),tuple((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links)) if m.use_nodes else () for m in bpy.data.materials},'images':{i.name:(i.filepath,tuple(i.size),[hashlib.sha256(f.packed_file.data).hexdigest() for f in i.packed_files]) for i in bpy.data.images},'actions':{a.name:tuple(a.frame_range) for a in bpy.data.actions}}
o=bpy.data.objects[target];s=bpy.data.objects[landing]
if '--reopen' in sys.argv:
 (p/'reopened-fingerprint.json').write_text(json.dumps(fingerprint(),sort_keys=True))
else:
 old=fingerprint();(p/'original-fingerprint.json').write_text(json.dumps(old,sort_keys=True))
 assert o.matrix_world.is_identity and s.matrix_world.is_identity and len(o.data.vertices)==8 and len(s.data.vertices)==8 and len(o.data.polygons)==6 and o.data.users==1
 def bounds(m):
  return [([min(v.co[k] for v in m.vertices),max(v.co[k] for v in m.vertices)]) for k in range(3)]
 L=bounds(o.data);S=bounds(s.data);assert L[1][0]==S[1][0] and L[2][1]==S[2][1] and L[0][0]<S[0][0]<S[0][1]<L[0][1] and L[1][0]<S[1][1]<L[1][1] and L[2][0]<S[2][0]<S[2][1]
 X=[L[0][0],*S[0],L[0][1]];Y=[L[1][0],S[1][1],L[1][1]];Z=[L[2][0],S[2][0],L[2][1]]
 # Blender coordinates, notch is x cell1 / y cell0 / z cell1. Exact grid union minus landing interior.
 occupied={(i,j,k) for i in range(3) for j in range(2) for k in range(2)}-{(1,0,1)}
 # Outward oriented quads (index coordinates). Weld all coincident grid corners. All shared internal faces omitted.
 vmap={};verts=[];faces=[]
 def vid(t):
  if t not in vmap:vmap[t]=len(verts);verts.append((X[t[0]],Y[t[1]],Z[t[2]]))
  return vmap[t]
 dirs=[((-1,0,0),[(0,0,0),(0,0,1),(0,1,1),(0,1,0)]),((1,0,0),[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]),((0,-1,0),[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]),((0,1,0),[(0,1,0),(0,1,1),(1,1,1),(1,1,0)]),((0,0,-1),[(0,0,0),(0,1,0),(1,1,0),(1,0,0)]),((0,0,1),[(0,0,1),(1,0,1),(1,1,1),(0,1,1)])]
 for i,j,k in sorted(occupied):
  for (dx,dy,dz),corners in dirs:
   if (i+dx,j+dy,k+dz) not in occupied:faces.append([vid((i+x,j+y,k+z)) for x,y,z in corners])
 uv=o.data.uv_layers.active;assert uv and len({tuple(v.uv) for v in uv.data})==1;swatch=tuple(uv.data[0].uv);uvname=uv.name;materials=list(o.data.materials);assert len(materials)==1;mat=materials[0]
 # Modify the one existing mesh datablock, preserve name/custom props and object/collection identities.
 o.data.clear_geometry();o.data.from_pydata(verts,[],faces);o.data.update()
 assert not o.data.validate(verbose=True)
 if not o.data.materials:o.data.materials.append(mat)
 assert list(o.data.materials)==materials
 uv=o.data.uv_layers.get(uvname) or o.data.uv_layers.new(name=uvname)
 for l in uv.data:l.uv=swatch
 for q in o.data.polygons:q.material_index=0
 o.data.update();bpy.context.view_layer.update()
 edges=collections.defaultdict(list)
 for f in faces:
  for a,b in zip(f,f[1:]+f[:1]):edges[tuple(sorted((a,b)))].append((a,b))
 assert all(len(e)==2 and e[0]==e[1][::-1] for e in edges.values())
 volume=0.
 import mathutils
 for f in faces:
  a=mathutils.Vector(verts[f[0]])
  for j in range(1,len(f)-1):volume+=a.dot(mathutils.Vector(verts[f[j]]).cross(mathutils.Vector(verts[f[j+1]])))/6
 expected=(L[0][1]-L[0][0])*(L[1][1]-L[1][0])*(L[2][1]-L[2][0])-(S[0][1]-S[0][0])*(S[1][1]-S[1][0])*(S[2][1]-S[2][0])
 assert abs(volume-expected)<.00001,(volume,expected)
 new=fingerprint();assert all(new[k]==old[k] for k in old if k!='objects')
 assert all(new['objects'][k]==v for k,v in old['objects'].items() if k!=target)
 assert new['objects'][target][:5]==old['objects'][target][:5]
 (p/'candidate-fingerprint.json').write_text(json.dumps(new,sort_keys=True))
 print('PASS manifold',len(verts),'vertices',len(faces),'faces',len(edges),'two-opposed edges',volume,'expected',expected,'protected objects',len(old['objects'])-1,flush=True)
 (p/'grid.json').write_text(json.dumps({'X':X,'Y':Y,'Z':Z,'cells':sorted(occupied),'verts':verts,'faces':faces,'volume':volume,'expected_volume':expected},indent=2))
 bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.gltf(filepath=str(p/('selected-reopened.glb' if '--reopen' in sys.argv else 'selected.glb')),export_format='GLB',use_selection=True,export_animations=False,export_extras=True)
