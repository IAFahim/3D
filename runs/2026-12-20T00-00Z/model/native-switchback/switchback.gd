extends SceneTree
var mode=""
var actor:CharacterBody3D
var world:World3D
var moves=0
var checked=0
var max_gap=0.0
var visited:Array[String]=[]
var floors=["N_B002","N_B004","N_B005","N_S00","N_S01","External_Ground"]
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," support=",checked," visited=",visited)
 quit(2)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func id(n):return String(n.name)
func support()->bool:
 var p=actor.position;var foot=p.y-.895
 var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.04,p.z),Vector3(p.x,foot-.05,p.z),1,[actor.get_rid()]))
 if h.is_empty() or not actor.is_on_floor():
  var expected=mode=="turn" and absf(p.z+7.74)<.28 and "N_S00" in visited or mode=="upper" and absf(p.z+7.74)<.28 and "N_B004" in visited
  if expected:
   print("PASS missing ",mode," center ray=",not h.is_empty()," floor=",actor.is_on_floor()," pos=",p," moves=",moves," prior_support=",checked," visited=",visited);quit(0);return false
  fail("lost floor");return false
 var n=id(h.collider)
 if not n in floors or absf(foot-h.position.y)>.025:fail("unexpected floor "+n+" gap="+str(foot-h.position.y));return false
 max_gap=maxf(max_gap,absf(foot-h.position.y))
 if visited.is_empty() or visited.back()!=n:visited.append(n)
 checked+=1;return true
func walk(t:Vector2,negative:bool=false):
 while Vector2(actor.position.x,actor.position.z).distance_to(t)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=t-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120,-.24,v.y*120);actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(i);var n=id(hit.get_collider())
   if n in floors and hit.get_normal().y>.99:continue
   if negative and n in ["N_S05","N_B038","N_B039","N_B040","N_B041","N_B042"]:
    print("PASS actual lower side guard ",n," pos=",actor.position," moves=",moves," support=",checked);quit(0);return false
   fail("unexpected collision "+n+" normal "+str(hit.get_normal()));return false
  var now=Vector2(actor.position.x,actor.position.z);var adv=now-p
  if not support():return false
  if adv.length()>.0107 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("movement progress "+str(adv));return false
 if negative:fail("guard failed to block");return false
 return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 var model=load("res://Kakra.glb").instantiate();root.add_child(model);world=model.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=284:fail("mesh count "+str(meshes.size()));return
 for m in meshes:
  var b=StaticBody3D.new();b.name="N_"+str(m.name).split(" ")[0];m.add_child(b)
  if (mode=="turn" and b.name=="N_B004") or (mode=="upper" and b.name=="N_S01"):b.collision_layer=2
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 if mode!="noground":
  var ground=StaticBody3D.new();ground.name="External_Ground";root.add_child(ground);ground.position=Vector3(13.855,-.05,1.345)
  var shp=BoxShape3D.new();shp.size=Vector3(1.01,.1,.91);var c=CollisionShape3D.new();c.shape=shp;ground.add_child(c)
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.04
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var c=CollisionShape3D.new();c.shape=cap;actor.add_child(c);actor.position=Vector3(13.855,.896,1.30)
 await physics_frame
 await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if mode=="noground":
  if not actor.is_on_floor():print("PASS omitted grade fails initial spawn support");quit(0);return
  fail("unexpected initial grade");return
 if not support():return
 if mode=="guard":
  if not await walk(Vector2(13.855,-3.5)):return
  await walk(Vector2(14.8,-3.5),true);return
 var points=[Vector2(13.855,-8.54),Vector2(12.095,-8.54),Vector2(12.095,1.46),Vector2(4.575,1.46),Vector2(12.095,1.46),Vector2(12.095,-8.54),Vector2(13.855,-8.54),Vector2(13.855,1.30)]
 for t in points:
  if not await walk(t):return
 if mode!="full" or Vector2(actor.position.x,actor.position.z).distance_to(Vector2(13.855,1.30))>.002:fail("end or control");return
 print("PASS full moves=",moves," support=",checked," max_gap=",max_gap," visited=",visited," end=",actor.position);quit(0)
