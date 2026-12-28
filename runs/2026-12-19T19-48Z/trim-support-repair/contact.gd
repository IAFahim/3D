extends SceneTree
var mode=""
var world:World3D
var floors:Array[StaticBody3D]=[]
var rails:Array[StaticBody3D]=[]
var posts:Array[StaticBody3D]=[]
func _initialize():call_deferred("run")
func fail(s):print("FAIL ",mode," ",s);quit(2)
func gather(n:Node,ms:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:ms.append(n)
 for c in n.get_children():gather(c,ms)
func ray(x:float,z:float,mask:int,rev:bool=false,ex:Array[RID]=[]):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,.3 if rev else 1.6,z),Vector3(x,1.6 if rev else .3,z),mask,ex))
func run():
 mode=OS.get_cmdline_user_args()[0];var candidate=mode=="candidate"
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file("res://"+mode+".glb",state)!=OK:fail("GLTF load");return
 var model=doc.generate_scene(state);root.add_child(model);world=root.get_world_3d()
 var ms:Array[MeshInstance3D]=[];gather(model,ms)
 if ms.size()!=(483 if candidate else 474):fail("owner count "+str(ms.size()));return
 var floor_names=["level 0 west matched ring slab","level 0 east matched ring slab","level 0 south matched ring slab"];var rail_names=["reading court safety edge 13_32_12_0","reading court safety edge 20_7_12","reading court safety edge 13_65_11_55"]
 floors.resize(3);rails.resize(3);posts.resize(9)
 for m in ms:
  var n=String(m.name);if n.begins_with("reading court") or n.begins_with("level 0"):print("OWNER ",n)
  var b=StaticBody3D.new();b.name="Native_"+n;m.add_child(b);var layer=1
  for i in range(3):
   if n.begins_with(floor_names[i]):floors[i]=b;layer=layer|8
   if n.begins_with(rail_names[i]):rails[i]=b;layer=layer|4
  for k in range(9):
   var name="Reading court "+(["west","east","front"][k/3])+" trim support %02d"%(k%3+1)
   if n.begins_with(name):posts[k]=b;layer=2
  b.collision_layer=layer;var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 for i in range(3):
  if floors[i]==null or rails[i]==null:fail("missing named floor/rail "+str(i));return
 var pts=[Vector2(13.42,-12.25),Vector2(13.42,-14.51),Vector2(13.42,-16.77),Vector2(20.80,-12.25),Vector2(20.80,-14.51),Vector2(20.80,-16.77),Vector2(14,-11.65),Vector2(17.1,-11.65),Vector2(20.2,-11.65)]
 await physics_frame;await physics_frame
 var hits=0;var omits=0;var minembed=1.0
 for k in range(9):
  if candidate and posts[k]==null:fail("post missing "+str(k));return
  var p=pts[k];var group=int(k/3)
  for d in [Vector2.ZERO,Vector2(.035,0),Vector2(-.035,0),Vector2(0,.035),Vector2(0,-.035)]:
   var q=p+d;var f=ray(q.x,q.y,8);var r=ray(q.x,q.y,4,true)
   if f.is_empty() or r.is_empty() or f.collider!=floors[group] or r.collider!=rails[group] or absf(f.position.y-.45)>.0001 or absf(r.position.y-.97)>.0001:fail("base support "+str([k,q,f,r]));return
   var hi=ray(q.x,q.y,2);var lo=ray(q.x,q.y,2,true)
   if candidate:
    if hi.is_empty() or lo.is_empty() or hi.collider!=posts[k] or lo.collider!=posts[k]:fail("post hit "+str(k));return
    var embed=minf(f.position.y-lo.position.y,hi.position.y-r.position.y);minembed=minf(minembed,embed)
    if absf(embed-.002)>.0001:fail("embed "+str(embed));return
    var ex:Array[RID]=[posts[k].get_rid()];if not ray(q.x,q.y,2,false,ex).is_empty() or not ray(q.x,q.y,2,true,ex).is_empty():fail("omit");return
    hits+=1;omits+=1
   elif not hi.is_empty() or not lo.is_empty():fail("original unexpectedly attached");return
  var off=p+Vector2(.25,0) if group==2 else p+Vector2(0,.25)
  if not ray(off.x,off.y,2).is_empty():fail("off-post control");return
 var shape=CapsuleShape3D.new();shape.radius=.23;shape.height=1.79
 var fullmask=PackedByteArray();var railmask=PackedByteArray()
 for p in pts:
  for i in range(-8,9):
   for j in range(-8,9):
    var x=p.x+i*.05;var z=p.y+j*.05;var query=PhysicsShapeQueryParameters3D.new()
    query.shape=shape;query.transform=Transform3D(Basis.IDENTITY,Vector3(x,1.35,z));query.margin=.0001;query.collision_mask=1
    var f0=not world.direct_space_state.intersect_shape(query,1).is_empty()
    query.collision_mask=3
    var f1=not world.direct_space_state.intersect_shape(query,1).is_empty()
    query.collision_mask=4
    var r0=not world.direct_space_state.intersect_shape(query,1).is_empty()
    query.collision_mask=6
    var r1=not world.direct_space_state.intersect_shape(query,1).is_empty()
    if f0!=f1 or r0!=r1:fail("new standing footprint "+str([x,z,f0,f1,r0,r1]));return
    fullmask.append(1 if f0 else 0);railmask.append(1 if r0 else 0)
 print("PASS ",mode," 9 posts candidate=",candidate," contacts=",hits," omissions=",omits," off=9 min_embed=",minembed if candidate else 0," full_mask_count=",fullmask.size()," full_blocked=",fullmask.count(1)," full_sha=",fullmask.hex_encode().sha256_text()," rail_blocked=",railmask.count(1)," rail_sha=",railmask.hex_encode().sha256_text());quit(0)
