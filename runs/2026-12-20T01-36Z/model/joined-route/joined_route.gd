extends SceneTree
var mode=""
var actor:CharacterBody3D
var world:World3D
var moves=0
var checked=0
var floor_ids=["00","05","06","07","10","09","08"]
var visited:Array[String]=[]
var max_gap=0.0
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," checks=",checked," visited=",visited)
 quit(2)
func gather(n:Node,list:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:list.append(n)
 for child in n.get_children():gather(child,list)
func owner(n):return String(n.name).trim_prefix("Native_").substr(0,2)
func support()->bool:
 var p=actor.position;var foot=p.y-.895
 var ray=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.04,p.z),Vector3(p.x,foot-.05,p.z),1,[actor.get_rid()]))
 if ray.is_empty() or not actor.is_on_floor():
  if mode in ["missing05","missing09"]:
   print("PASS missing ramp ",mode," center ray=",not ray.is_empty()," floor=",actor.is_on_floor()," pos=",p," moves=",moves," prior_support=",checked," visited=",visited)
   quit(0);return false
  fail("lost floor");return false
 var id=owner(ray.collider)
 if not id in floor_ids or absf(foot-ray.position.y)>.025:
  fail("unexpected floor "+id+" gap="+str(foot-ray.position.y));return false
 max_gap=maxf(max_gap,absf(foot-ray.position.y))
 if visited.is_empty() or visited.back()!=id:visited.append(id)
 checked+=1;return true
func walk(target:Vector2,negative:bool=false):
 while Vector2(actor.position.x,actor.position.z).distance_to(target)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=target-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120.0,-.24,v.y*120.0)
  actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(i);var id=owner(hit.get_collider())
   if id in floor_ids and hit.get_normal().y>.99:continue
   if negative and ((mode=="separator" and id=="32") or (mode=="tank" and id in ["42","43","44"])):
    print("PASS blocked ",mode," owner=",id," pos=",actor.position," moves=",moves," support=",checked);quit(0);return false
   if mode in ["missing05","missing09"] and id in floor_ids:
    print("PASS missing ramp ",mode," actual blocking floor edge owner=",id," pos=",actor.position," moves=",moves," support=",checked," visited=",visited);quit(0);return false
   fail("unexpected collision "+id+" normal="+str(hit.get_normal()));return false
  var now=Vector2(actor.position.x,actor.position.z);var actual=now-p
  if not support():return false
  if actual.length()>.0106 or actual.dot(delta.normalized())<minf(.00002,delta.length()*.1):fail("horizontal progress "+str(actual));return false
 if negative:fail("negative reached target");return false
 return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 var model=load("res://Bogura.glb").instantiate();root.add_child(model);world=model.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=60:fail("mesh count "+str(meshes.size()));return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b)
  if (mode=="missing05" and owner(b)=="05") or (mode=="missing09" and owner(b)=="09"):b.collision_layer=2
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.04
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var cs=CollisionShape3D.new();cs.shape=cap;actor.add_child(cs)
 var start=Vector2(13.735,6.09) if mode=="tank" else Vector2(8.425,-3.5)
 actor.position=Vector3(start.x,1.196 if mode=="tank" else .896,start.y)
 await physics_frame
 await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if not support():return
 if mode=="tank":await walk(Vector2(13.735,9.15),true);return
 if mode=="separator":
  if not await walk(Vector2(8.425,4.9)):return
  await walk(Vector2(10.85,4.9),true);return
 var points=[Vector2(8.425,-3.5),Vector2(8.425,6.09),Vector2(10.85,6.09),Vector2(10.85,9.15),Vector2(13.735,9.15),Vector2(13.735,15.8),Vector2(13.735,9.15),Vector2(10.85,9.15),Vector2(10.85,6.09),Vector2(8.425,6.09),Vector2(8.425,-3.5)]
 for i in range(1,points.size()):
  if not await walk(points[i]):return
 if mode!="full" or Vector2(actor.position.x,actor.position.z).distance_to(start)>.002:fail("end or missing fault undetected");return
 print("PASS full moves=",moves," checks=",checked," max_floor_gap=",max_gap," visited=",visited," end=",actor.position);quit(0)
