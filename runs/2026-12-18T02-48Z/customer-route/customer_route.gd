extends SceneTree
var actor:CharacterBody3D
var world:World3D
var mode=""
var moves=0
var supported=0
var max_y=0.
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," support=",supported)
 quit(2)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func ray(x:float,y:float,z0:float,z1:float):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y,z0),Vector3(x,y,z1),1,[actor.get_rid()]))
func owner(hit:Dictionary)->String:
 return "clear" if hit.is_empty() else str(hit.collider.name)
func support()->bool:
 var p=actor.position;var foot=p.y-.895
 var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.02,p.z),Vector3(p.x,foot-.03,p.z),1,[actor.get_rid()]))
 if not actor.is_on_floor() or h.is_empty() or owner(h)!="External_Ground" or absf(h.position.y)>.001 or absf(foot)>.003:fail("grade support "+str(h));return false
 supported+=1;max_y=maxf(max_y,absf(foot));return true
func walk(target:Vector2,negative:bool=false)->bool:
 while Vector2(actor.position.x,actor.position.z).distance_to(target)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=target-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120,-.24,v.y*120)
  actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(i);var name=str(hit.get_collider().name)
   if name=="External_Ground" and hit.get_normal().y>.99:continue
   if negative and name in ["Native_Public slat bench seat","Native_Public slat bench support"]:
    print("PASS bench actual blocker mode=",mode," owner=",name," pos=",actor.position," moves=",moves," support=",supported);quit(0);return false
   fail("unexpected wall "+name);return false
  var now=Vector2(actor.position.x,actor.position.z);var adv=now-p
  if adv.length()>.0105 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("movement progress");return false
  if not support():return false
 if negative:fail("bench did not block");return false
 return true
func focus()->bool:
 var clear=ray(5.389,1.30,-1.53,-2.3)
 var pane1=ray(5.389,1.50,-1.53,-2.3)
 var pane2=ray(6.10,1.30,-1.53,-2.3)
 print("FOCUS ",mode," service=",owner(clear)," pane1=",owner(pane1)," pane2=",owner(pane2))
 if not clear.is_empty() or owner(pane1)!="Native_Ticket frosted removable panel 1" or owner(pane2)!="Native_Ticket frosted removable panel 2":
  fail("window focus");return false
 return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 var model=load("res://Exterior.glb").instantiate();root.add_child(model);world=model.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=24:fail("exterior count");return
 if mode=="kit":
  var kit=load("res://Interior.glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(26 if mode=="kit" else 24):fail("total owners");return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b)
  if mode=="removed" and str(m.name) in ["Public slat bench seat","Public slat bench support"]:b.collision_layer=2
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 if mode!="noground":
  var ground=StaticBody3D.new();ground.name="External_Ground";root.add_child(ground);ground.position=Vector3(3.6,-.05,-.975)
  var shp=BoxShape3D.new();shp.size=Vector3(7.0,.1,1.75);var c=CollisionShape3D.new();c.shape=shp;ground.add_child(c)
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.02
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var cs=CollisionShape3D.new();cs.shape=cap;actor.add_child(cs);actor.position=Vector3(2.3,.896,-.85)
 await physics_frame
 await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if mode=="noground":
  if not actor.is_on_floor():print("PASS no grade spawn support");quit(0);return
  fail("unexpected grade");return
 if not support():return
 var seat=ray(2.3,.47,-.85,-1.7);var above=ray(2.3,.6,-.85,-1.7)
 print("BENCH ",mode," seated_ray=",owner(seat)," above=",owner(above))
 if not above.is_empty() or (mode=="removed" and not seat.is_empty()) or (mode!="removed" and owner(seat)!="Native_Public slat bench seat"):
  fail("bench ray");return
 if mode=="block":await walk(Vector2(2.3,-1.5),true);return
 if mode=="removed":
  if not await walk(Vector2(2.3,-1.5)):return
  print("PASS removal traversal moves=",moves," support=",supported," end=",actor.position);quit(0);return
 if not await walk(Vector2(5.389,-.85)):return
 if not await walk(Vector2(5.389,-1.53)):return
 if not focus():return
 if not await walk(Vector2(5.389,-.85)):return
 if not await walk(Vector2(2.3,-.85)):return
 if Vector2(actor.position.x,actor.position.z).distance_to(Vector2(2.3,-.85))>.002:fail("end");return
 print("PASS ",mode," moves=",moves," support=",supported," max_y=",max_y," end=",actor.position);quit(0)
