extends SceneTree
var actor:CharacterBody3D
var world:World3D
var variant=""
var config=""
var side=""
var lane=0.0
var sweeps=0
var moves=0
var supports=0
var max_gap=0.0
var lifts=0
var drops=0
var visited:Array[String]=[]
var low=""
var up=""
func _initialize():call_deferred("run")
func fail(s):print("FAIL ",variant," ",config," ",side," ",s," pos=",actor.position if actor else Vector3.ZERO," sweeps=",sweeps," supports=",supports);quit(2)
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func load_glb(path:String):
 var doc=GLTFDocument.new();var state=GLTFState.new();var err=doc.append_from_file("res://"+path,state)
 if err!=OK:fail("load "+path);return null
 return doc.generate_scene(state)
func move(motion:Vector3):
 sweeps+=1
 return actor.move_and_collide(motion,false,.0005)
func id(h):return "" if h.is_empty() else String(h.collider.name)
func support(height:float,allowed:Array):
 var p=actor.position;var foot=p.y-.895
 var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.04,p.z),Vector3(p.x,foot-.04,p.z),1,[actor.get_rid()]))
 if h.is_empty() or id(h) not in allowed or absf(h.position.y-height)>.00002 or absf(foot-height)>.003 or absf(p.x-lane)>.001:fail("support "+str([height,allowed,h,foot]));return false
 supports+=1;max_gap=maxf(max_gap,absf(foot-height))
 if visited.is_empty() or visited.back()!=id(h):visited.append(id(h))
 return true
func settle(height:float,distance:float,allowed:Array):
 var h=move(Vector3(0,-distance,0))
 if h==null or String(h.get_collider().name) not in allowed or h.get_normal().y<.99:fail("settle "+str([height,allowed,h.get_collider().name if h else "none"]));return false
 return support(height,allowed)
func traverse(target:float,flat:bool=false,height:float=0.,allowed:Array=[]):
 for count in range(500):
  if absf(target-actor.position.z)<.00015:return true
  await physics_frame
  var old=actor.position;var z=clampf(target-old.z,-.01,.01);var h=move(Vector3(0,0,z));moves+=1
  if h:fail("traverse collision "+str(h.get_collider().name)+" normal "+str(h.get_normal()));return false
  if absf(actor.position.z-old.z)<.00001 or absf(actor.position.x-lane)>.001:fail("progress or drift");return false
  if flat and not settle(height,.025,allowed):return false
 fail("bounded traverse exhausted");return false
func lift():
 var h=move(Vector3(0,.095,0));lifts+=1
 if h:fail("lift "+String(h.get_collider().name));return false
 return true
func run():
 var args=OS.get_cmdline_user_args();variant=args[0];config=args[1];side=args[2];lane=-9.0 if side=="west" else 9.0;low="N_lower_w" if side=="west" else "N_lower_e";up="N_upper_w" if side=="west" else "N_upper_e"
 var model=load_glb(variant+".glb");if model==null:return
 root.add_child(model);world=model.get_world_3d()
 var ms:Array[MeshInstance3D]=[];gather(model,ms)
 if ms.size()!=780:fail("mesh count");return
 if config=="kit":
  var furniture=load_glb("kit.glb");if furniture==null:return
  root.add_child(furniture);gather(furniture,ms)
  if ms.size()!=910:fail("kit owner count");return
 for m in ms:
  var name=String(m.name);var key="Other"
  if name.begins_with("Site grade, drop-off and bus apron") or name.begins_with("Site grade_ drop-off and bus apron"):key="grade"
  if name.begins_with("Raised continuous pedestrian concourse"):key="floor"
  if name.begins_with("Street-side wide terrace step 1"):key="upper_e" if name.ends_with("001") else "upper_w"
  if name.begins_with("Street-side wide terrace step 0"):key="lower_e" if name.ends_with("001") else "lower_w"
  var b=StaticBody3D.new();b.name="N_"+key;m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 actor=CharacterBody3D.new();root.add_child(actor);actor.collision_layer=2;actor.collision_mask=1;actor.safe_margin=.0005
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var shape=CollisionShape3D.new();shape.shape=cap;actor.add_child(shape);actor.position=Vector3(lane,.896,10.655)
 await physics_frame;await physics_frame
 if not settle(0.,.02,["N_grade"]):return
 if not await traverse(10.345,true,0.,["N_grade"]):return
 if not lift():return
 if not await traverse(9.945):return
 if not settle(.09,.02,[low]):return
 if not lift():return
 if not await traverse(9.565):return
 if not settle(.18,.02,[up]):return
 if not await traverse(8.905,true,.18,[up,"N_floor"]):return
 if not await traverse(9.565,true,.18,[up,"N_floor"]):return
 if not await traverse(9.945):return
 if not settle(.09,.10,[low]):return
 drops+=1
 if not await traverse(10.345):return
 if not settle(0.,.10,["N_grade"]):return
 drops+=1
 if not await traverse(10.655,true,0.,["N_grade"]):return
 if absf(actor.position.z-10.655)>.001 or absf(actor.position.y-.895)>.003:fail("end");return
 print("PASS ",variant," ",config," ",side," moves=",moves," sweeps=",sweeps," supported=",supports," lifts=",lifts," drops=",drops," max_gap=",max_gap," owners=",visited," end=",actor.position)
 quit(0)
