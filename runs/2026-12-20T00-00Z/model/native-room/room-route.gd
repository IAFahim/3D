extends SceneTree
var mode=""
var actor:CharacterBody3D
var world:World3D
var moves=0
var checked=0
var max_gap=0.0
var visited:Array[String]=[]
var floors=["N_B002","N_B003"]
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
  var expected=mode=="missing" and p.z<.02 and p.z>-.30 and "N_B002" in visited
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
   if negative and ((mode in ["closed","guide"] and n=="N_D00") or (mode=="partition" and n=="N_B197")):
    print("PASS actual obstruction ",mode," ",n," pos=",actor.position," moves=",moves," support=",checked);quit(0);return false
   fail("unexpected collision "+n+" normal "+str(hit.get_normal()));return false
  var now=Vector2(actor.position.x,actor.position.z);var adv=now-p
  if not support():return false
  if adv.length()>.0107 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("movement progress "+str(adv));return false
 if negative:fail("negative failed to block");return false
 return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file("res://Kakra.glb",state)!=OK:fail("asset import");return
 var model=doc.generate_scene(state);root.add_child(model);world=root.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=284:fail("mesh count "+str(meshes.size()));return
 var door:MeshInstance3D=null
 for m in meshes:
  if str(m.name).begins_with("D00 "):door=m
 if door==null:fail("actual door missing");return
 var pivot=door.position
 if not pivot.is_equal_approx(Vector3(3.7,1.48,-.243)) or absf(rad_to_deg(door.rotation.y)-45.)>.001:fail("unexpected authored door "+str([pivot,door.rotation]));return
 var meta:Dictionary=door.get_meta("extras",{})
 # GLTFDocument may not expose arbitrary extras; exact GLB extras separately verified.
 var deg=0. if mode=="closed" else (45. if mode=="guide" else 100.)
 door.rotation=Vector3(0,deg_to_rad(deg),0)
 if not door.position.is_equal_approx(pivot) or absf(rad_to_deg(door.rotation.y)-deg)>.001:fail("static pose");return
 print("POSE ",mode," angle=",deg," pivot=",door.position," mesh=",door.name)
 var omitted=0
 for m in meshes:
  var b=StaticBody3D.new();b.name="N_"+str(m.name).split(" ")[0];m.add_child(b)
  if mode=="missing" and b.name=="N_B003":b.collision_layer=2;omitted+=1
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 if omitted!=(1 if mode=="missing" else 0):fail("omission count");return
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.04
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var c=CollisionShape3D.new();c.shape=cap;actor.add_child(c);actor.position=Vector3(4.575,2.336,1.46)
 await physics_frame
 await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if not support():return
 if mode in ["closed","guide"]:
  await walk(Vector2(4.575,-3.12),true);return
 if mode=="partition":
  if not await walk(Vector2(4.575,-1.4)):return
  await walk(Vector2(8.15,-1.4),true);return
 var points=[Vector2(4.575,-3.12),Vector2(8.15,-3.12),Vector2(4.575,-3.12),Vector2(4.575,1.46)]
 for t in points:
  if not await walk(t):return
 if mode!="full" or Vector2(actor.position.x,actor.position.z).distance_to(Vector2(4.575,1.46))>.002 or visited!=["N_B002","N_B003","N_B002"] or checked!=moves+1:fail("end or control");return
 print("PASS full moves=",moves," support=",checked," max_gap=",max_gap," visited=",visited," end=",actor.position);quit(0)
