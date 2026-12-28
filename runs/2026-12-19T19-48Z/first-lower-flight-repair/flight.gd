extends SceneTree
var mode=""
var world:World3D
var actor:CharacterBody3D
var moves=0
var support_count=0
var max_gap=0.0
var floors:Array[StaticBody3D]=[]
var rails:Array[StaticBody3D]=[]
var posts:Array[StaticBody3D]=[]
func _initialize():call_deferred("run")
func fail(s):print("FAIL ",mode," ",s);quit(2)
func gather(n:Node,ms:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:ms.append(n)
 for c in n.get_children():gather(c,ms)
func ray(x:float,z:float,y0:float,y1:float,mask:int,ex:Array[RID]=[]):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y0,z),Vector3(x,y1,z),mask,ex))
func support()->bool:
 var p=actor.position;var foot=p.y-.895
 var h=ray(p.x,p.z,foot+.03,foot-.04,1,[actor.get_rid()])
 if h.is_empty() or not actor.is_on_floor() or String(h.collider.name)!="Native_level 0 south matched ring slab" or absf(foot-h.position.y)>.003:fail("approach floor "+str(h)+" at "+str(p));return false
 support_count+=1;max_gap=maxf(max_gap,absf(foot-h.position.y));return true
func walk(t:Vector2)->bool:
 while Vector2(actor.position.x,actor.position.z).distance_to(t)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=t-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120,-.24,v.y*120);actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(i)
   if String(hit.get_collider().name)=="Native_level 0 south matched ring slab" and hit.get_normal().y>.99:continue
   fail("unexpected approach collision "+str(hit.get_collider().name));return false
  var adv=Vector2(actor.position.x,actor.position.z)-p
  if adv.length()>.0105 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("approach progression");return false
  if not support():return false
 return true
func run():
 mode=OS.get_cmdline_user_args()[0];var candidate=mode=="candidate"
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file("res://"+mode+".glb",state)!=OK:fail("GLTF load");return
 var model=doc.generate_scene(state);root.add_child(model);world=root.get_world_3d()
 var ms:Array[MeshInstance3D]=[];gather(model,ms)
 if ms.size()!=(505 if candidate else 483):fail("owner count "+str(ms.size()));return
 floors.resize(11);rails.resize(22);posts.resize(22)
 for m in ms:
  var name=String(m.name);var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);var layer=1
  var a=m.global_transform*m.get_aabb();var mid=a.get_center()
  if name.begins_with("link 1 lower tread "):
   var k=roundi((-mid.z-11.75)/.3)
   if k<0 or k>10 or floors[k]!=null:fail("tread identity "+name);return
   floors[k]=b;layer=layer|8;print("TREAD ",k," ",name)
  if name.begins_with("link 1 lower guard "):
   var k=roundi((-mid.z-11.75)/.3)*2+(0 if mid.x<5.07 else 1)
   if k<0 or k>21 or rails[k]!=null:fail("guard identity "+name);return
   rails[k]=b;layer=layer|4;print("GUARD ",k," ",name)
  if name.begins_with("Link 1 lower guard "):
   var k=roundi((-mid.z-11.75)/.3)*2+(0 if mid.x<5.07 else 1)
   if k<0 or k>21 or posts[k]!=null:fail("bridge identity "+name);return
   posts[k]=b;layer=2;print("BRIDGE ",k," ",name)
  b.collision_layer=layer;var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 await physics_frame;await physics_frame
 var contact=0;var omits=0;var remote=0;var minembed=1.0
 var mask=PackedByteArray();var shape=CapsuleShape3D.new();shape.radius=.23;shape.height=1.79
 for k in range(11):
  if not floors[k]:fail("missing tread");return
  var z=-11.75-.3*k
  var y=.45+1.93/11.0*(k+1)
  for side in range(2):
   var idx=k*2+side
   if not rails[idx] or candidate and not posts[idx]:fail("missing guard or bridge");return
   var gx=4.404 if side==0 else 5.811;var tx=4.411 if side==0 else 5.729
   for dz in [-.035,0.0,.035]:
    var zz=z+dz
    var floor=ray(tx,zz,y+.05,y-.04,8);var guard=ray(gx,zz,y-.04,y+.05,4)
    if floor.is_empty() or guard.is_empty() or floor.collider!=floors[k] or guard.collider!=rails[idx] or absf(floor.position.y-y)>.0001 or absf(guard.position.y-y)>.0001:fail("host contact "+str([k,side,floor,guard]));return
    var btop=ray(gx,zz,y+.05,y-.04,2);var blow=ray(tx,zz,y-.04,y+.05,2)
    if candidate:
     if btop.is_empty() or blow.is_empty() or btop.collider!=posts[idx] or blow.collider!=posts[idx]:fail("bridge contact "+str([idx,zz,btop,blow]));return
     var embed=minf(btop.position.y-guard.position.y,floor.position.y-blow.position.y);minembed=minf(minembed,embed)
     if embed<.0018 or absf(btop.position.y-y-.002)>.0001 or absf(blow.position.y-y+.012)>.0001:fail("embed "+str(embed));return
     var ex:Array[RID]=[posts[idx].get_rid()]
     if not ray(gx,zz,y+.05,y-.04,2,ex).is_empty() or not ray(tx,zz,y-.04,y+.05,2,ex).is_empty():fail("omit");return
     contact+=1;omits+=1
    elif not btop.is_empty() or not blow.is_empty():fail("original bridge unexpectedly present");return
  for dz in [-.035,0.0,.035]:
   var f=ray(5.07,z+dz,y+.05,y-.04,8)
   if f.is_empty() or f.collider!=floors[k] or absf(f.position.y-y)>.0001 or not ray(5.07,z+dz,y+.05,y-.04,2).is_empty():fail("remote tread");return
   remote+=1
  for i in range(-10,11):
   for dz in [-.10,-.05,0.,.05,.10]:
    var q=PhysicsShapeQueryParameters3D.new();q.shape=shape;q.transform=Transform3D(Basis.IDENTITY,Vector3(5.07+i*.05,y+.896,z+dz));q.margin=.0001
    q.collision_mask=1;var old=not world.direct_space_state.intersect_shape(q,1).is_empty()
    q.collision_mask=3;var new=not world.direct_space_state.intersect_shape(q,1).is_empty()
    if old!=new:fail("standing mask changed "+str([k,i,dz,old,new]));return
    mask.append(1 if old else 0)
 actor=CharacterBody3D.new();actor.collision_layer=16;actor.collision_mask=3;actor.safe_margin=.0005;actor.floor_snap_length=.02
 root.add_child(actor);var cs=CollisionShape3D.new();cs.shape=shape;actor.add_child(cs);actor.position=Vector3(5.07,1.346,-10.2)
 await physics_frame;await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if not support():return
 if not await walk(Vector2(5.07,-11.34)):return
 if not await walk(Vector2(5.07,-10.2)):return
 print("PASS ",mode," contacts=",contact," paired_omissions=",omits," remote_floor=",remote," min_embed=",minembed if candidate else 0," mask_count=",mask.size()," mask_blocked=",mask.count(1)," mask_sha=",mask.hex_encode().sha256_text()," approach_moves=",moves," approach_support=",support_count," max_gap=",max_gap," endpoint=",actor.position);quit(0)
