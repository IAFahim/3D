extends SceneTree
var mode=""
var actor:CharacterBody3D
var world:World3D
var moves=0
var supported=0
var max_gap=0.0
var visited:Array[String]=[]
var proxy:MeshInstance3D
var visual:MeshInstance3D
var floors=["COL_S06","SONALI_APRON_WALKABLE_GRADE"]
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," support=",supported," visited=",visited)
 quit(2)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func asset(path:String,count:int,collide:bool)->Array[MeshInstance3D]:
 var meshes:Array[MeshInstance3D]=[]
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file("res://"+path,state)!=OK:fail("load "+path);return meshes
 var model=doc.generate_scene(state);root.add_child(model);gather(model,meshes)
 if meshes.size()!=count:fail("owner count "+path+" "+str(meshes.size()));return []
 for m in meshes:
  if path=="Exterior.glb" and String(m.name).begins_with("D1 leaf"):visual=m
  if path=="Collision.glb" and String(m.name)=="COL_D1":proxy=m
  if not collide:continue
  var b=StaticBody3D.new();b.name=String(m.name);m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 return meshes
func support()->bool:
 var p=actor.position;var foot=p.y-.895
 var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.04,p.z),Vector3(p.x,foot-.05,p.z),1,[actor.get_rid()]))
 if not actor.is_on_floor() or h.is_empty():fail("lost floor "+str(h));return false
 var name=String(h.collider.name)
 if not name in floors or absf(foot-h.position.y)>.025:fail("unexpected support "+name+" gap="+str(foot-h.position.y));return false
 if visited.is_empty() or visited.back()!=name:visited.append(name)
 max_gap=maxf(max_gap,absf(foot-h.position.y));supported+=1;return true
func walk(t:Vector2)->bool:
 while Vector2(actor.position.x,actor.position.z).distance_to(t)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=t-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120,-.24,v.y*120);actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(i);var name=String(hit.get_collider().name)
   if name in floors and hit.get_normal().y>.98:continue
   if mode.begins_with("closed") and name=="COL_D1":
    if not support():return false
    print("PASS closed actual door blocker owner=",name," pos=",actor.position," moves=",moves," support=",supported," visited=",visited);quit(0);return false
   fail("unexpected collision "+name+" normal="+str(hit.get_normal()));return false
  if not support():return false
  var adv=Vector2(actor.position.x,actor.position.z)-p
  if mode.begins_with("closed") and adv.length()<.00002:
   var check=KinematicCollision3D.new()
   var blocked=actor.test_move(actor.global_transform,Vector3(0,0,-.01),check,actor.safe_margin,false,4)
   var owner=""
   for i in range(check.get_collision_count()):
    if String(check.get_collider(i).name)=="COL_D1":owner="COL_D1"
   var p3=actor.position
   var ray=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p3.x,1.0,p3.z),Vector3(p3.x,1.0,-.35),1,[actor.get_rid()]))
   print("STALL diagnostic blocked=",blocked," owners=",check.get_collision_count()," leaf=",owner," ray=",String(ray.collider.name) if not ray.is_empty() else "none")
   if blocked and owner=="COL_D1" and not ray.is_empty() and String(ray.collider.name)=="COL_D1":
    print("PASS closed actual door blocker at stopped capsule owner=",owner," pos=",actor.position," moves=",moves," support=",supported," visited=",visited);quit(0);return false
  if adv.length()>.0107 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("movement progress "+str(adv));return false
 return true
func set_pose(angle:float)->bool:
 visual.rotation.y=deg_to_rad(angle);proxy.rotation.y=deg_to_rad(angle)
 if not visual.global_transform.is_equal_approx(proxy.global_transform):fail("door world transform mismatch");return false
 print("POSE static angle=",angle," visual=",visual.name," proxy=",proxy.name," local=",proxy.transform," world=",proxy.global_transform)
 return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 if asset("Exterior.glb",26,false).size()!=26:return
 if asset("Collision.glb",24,true).size()!=24:return
 if asset("Apron.glb",1,false).size()!=1:return
 if asset("ApronCollision.glb",1,not mode.begins_with("omitted")).size()!=1:return
 if mode.ends_with("kit"):
  if asset("Interior.glb",17,false).size()!=17:return
  if asset("InteriorCollision.glb",2,true).size()!=2:return
 if not visual or not proxy:fail("door identity");return
 if not visual.global_transform.is_equal_approx(proxy.global_transform) or proxy.global_position.distance_to(Vector3(3.839,0,-.201))>.00001:fail("original pivot mismatch");return
 world=proxy.get_world_3d()
 if not set_pose(0):return
 if not mode.begins_with("closed") and not set_pose(-95):return
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.04
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var c=CollisionShape3D.new();c.shape=cap;actor.add_child(c)
 actor.position=Vector3(3.27,.818,5.20)
 await physics_frame
 await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if mode.begins_with("omitted"):
  var p=actor.position;var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p-Vector3(0,.855,0),p-Vector3(0,.945,0),1,[actor.get_rid()]))
  if not actor.is_on_floor() and h.is_empty():print("PASS omitted exact apron collider initial support absent");quit(0);return
  fail("omission false positive");return
 if not support():return
 if not await walk(Vector2(3.27,-4.0)):return
 if mode.begins_with("closed"):fail("closed did not block");return
 if not await walk(Vector2(3.27,5.20)):return
 if visited!=["SONALI_APRON_WALKABLE_GRADE","COL_S06","SONALI_APRON_WALKABLE_GRADE"]:fail("wrong floor sequence");return
 if Vector2(actor.position.x,actor.position.z).distance_to(Vector2(3.27,5.2))>.002:fail("return");return
 if not set_pose(0):return
 print("PASS ",mode," moves=",moves," support=",supported," max_gap=",max_gap," visited=",visited," end=",actor.position);quit(0)
