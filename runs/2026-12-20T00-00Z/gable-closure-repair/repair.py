import bpy,pathlib,hashlib,json,sys,math
p=pathlib.Path(__file__).parent
lower={'B222','B224','B228','B230','B256','B258','B262','B264'}
targets={f'B{i}' for i in range(210,278)}-lower
def prop(x):
 if hasattr(x,'to_list'):return x.to_list()
 if hasattr(x,'items'):return {k:prop(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [prop(v) for v in x]
 return x
def snap(o):
 data=[o.type,tuple(tuple(r) for r in o.matrix_world),tuple(c.name for c in o.users_collection),prop(dict(o.items())),o.parent.name if o.parent else None]
 if o.type=='MESH':data += [tuple(tuple(v.co) for v in o.data.vertices),tuple(tuple(q.vertices) for q in o.data.polygons),tuple((q.material_index,q.use_smooth) for q in o.data.polygons),tuple(m.name for m in o.data.materials),tuple((l.name,tuple(tuple(v.uv) for v in l.data)) for l in o.data.uv_layers)]
 return data
def fingerprint():
 return {'objects':{o.name:snap(o) for o in bpy.data.objects},'materials':{m.name:(tuple((n.name,n.type) for n in m.node_tree.nodes),tuple((l.from_node.name,l.from_socket.name,l.to_node.name,l.to_socket.name) for l in m.node_tree.links)) if m.use_nodes else () for m in bpy.data.materials},'images':{i.name:(i.filepath,tuple(i.size),[hashlib.sha256(f.packed_file.data).hexdigest() for f in i.packed_files]) for i in bpy.data.images},'actions':{a.name:tuple(a.frame_range) for a in bpy.data.actions}}
objects={o.name.split(' ')[0]:o for o in bpy.data.objects if o.type=='MESH' and o.get('guideID') in targets}
assert len(objects)==60 and set(objects)==targets
if '--reopen' in sys.argv:
 (p/'reopened-fingerprint.json').write_text(json.dumps(fingerprint(),sort_keys=True))
else:
 old=fingerprint();(p/'original-fingerprint.json').write_text(json.dumps(old,sort_keys=True))
 roof_s=bpy.data.objects['S08 south low-pitch corrugated roof'];roof_n=bpy.data.objects['S09 north low-pitch corrugated roof']
 assert roof_s.matrix_world.is_identity and roof_n.matrix_world.is_identity
 # x-independent roof underside: use actual source coordinates (not rounded design constants).
 a,b=roof_s.data.vertices[0].co,roof_s.data.vertices[3].co
 c,d=roof_n.data.vertices[0].co,roof_n.data.vertices[3].co
 assert b.y==c.y and b.z==c.z
 def roof(y):
  q,r=(a,b) if y<=b.y else (c,d)
  return q.z+(r.z-q.z)*(y-q.y)/(r.y-q.y)
 print('ACTUAL roof underside',(a.y,a.z),(b.y,b.z),(d.y,d.z),flush=True)
 evidence=[]
 for id,o in sorted(objects.items()):
  assert o.matrix_world.is_identity and len(o.data.vertices)==8 and len(o.data.polygons)==6 and o.data.users==1 and not any(q.use_smooth for q in o.data.polygons)
  top=max(v.co.z for v in o.data.vertices);bottom=min(v.co.z for v in o.data.vertices)
  ids=[v.index for v in o.data.vertices if v.co.z==top];assert ids==[4,5,6,7]
  before=snap(o)
  changes=[]
  for i in ids:
   v=o.data.vertices[i];new=roof(v.co.y)+.001;assert new>top and new<roof(v.co.y)+.002
   oldz=v.co.z;v.co.z=new;changes.append((i,oldz,float(v.co.z),float(v.co.y)))
  o.data.update();after=snap(o);assert before[:5]==after[:5] and before[6:]==after[6:]
  assert all(before[5][i]==after[5][i] for i in range(4)) and all(before[5][i][:2]==after[5][i][:2] for i in ids)
  evidence.append({'name':o.name,'id':id,'bottom':bottom,'changes':changes})
 bpy.context.view_layer.update();new=fingerprint()
 assert all(old[k]==new[k] for k in old if k!='objects')
 assert all(new['objects'][k]==v for k,v in old['objects'].items() if k not in {o.name for o in objects.values()})
 for k in new['objects']:
  if k in {o.name for o in objects.values()}:
   assert old['objects'][k][:5]==new['objects'][k][:5] and old['objects'][k][6:]==new['objects'][k][6:]
 (p/'candidate-fingerprint.json').write_text(json.dumps(new,sort_keys=True));(p/'roof-evidence.json').write_text(json.dumps({'actual_endpoints':[(a.y,a.z),(b.y,b.z),(d.y,d.z)],'boards':evidence},indent=2))
 print('PASS 60 targets, 240 upper verts only, protected',len(old['objects'])-60,'source objects',flush=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(p/'candidate.blend'),compress=True,relative_remap=False)
bpy.ops.object.select_all(action='DESELECT')
for o in objects.values():o.select_set(True)
bpy.context.view_layer.objects.active=objects['B210']
bpy.ops.export_scene.gltf(filepath=str(p/('selected-reopened.glb' if '--reopen' in sys.argv else 'selected.glb')),export_format='GLB',use_selection=True,export_animations=False,export_extras=True,export_tangents=True)
