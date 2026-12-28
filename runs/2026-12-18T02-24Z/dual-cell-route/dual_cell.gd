extends SceneTree
var profile=""
var mode=""
var actor:CharacterBody3D
var world:World3D
var checked=0
var moves=0
var max_y=0.
var owners={}
var floor_owners=["Native_Ancient continuous ground pad","Native_Courtyard cell paving west","Native_Courtyard cell paving east","Native_Wear at open bay 1","Native_Wear at open bay 2","External_Ground"]
var targets:Array[Vector2]=[]
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",profile," ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," support=",checked)
 quit(2)
func gather(n:Node,list:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:list.append(n)
 for child in n.get_children():gather(child,list)
func support():
 var p=actor.position;var foot=p.y-.895
 var ray=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.02,p.z),Vector3(p.x,foot-.03,p.z),1,[actor.get_rid()]))
 if ray.is_empty() or not str(ray.collider.name) in floor_owners or absf(ray.position.y)>.002:
  fail("center floor "+str(ray));return false
 if absf(foot)>.003:fail("foot height "+str(foot));return false
 owners[str(ray.collider.name)]=owners.get(str(ray.collider.name),0)+1
 max_y=maxf(max_y,absf(foot));checked+=1
 return true
func walk(target:Vector2,negative:bool=false):
 while Vector2(actor.position.x,actor.position.z).distance_to(target)>.0001:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z)
  var delta=target-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120.0,-.24,v.y*120.0)
  actor.move_and_slide();moves+=1
  for idx in range(actor.get_slide_collision_count()):
   var hit=actor.get_slide_collision(idx)
   var name=str(hit.get_collider().name)
   # Ray-certified near-horizontal floor decoration is a walkable slope,
   # not a wall. Native move_and_slide actually resolves contact.
   if name in floor_owners and hit.get_normal().y>.99:continue
   if negative:
    var allowed=["Native_Courtyard masonry 2","Native_Courtyard brick faces","Native_Inner low front brick faces"] if mode=="pier" else ["Native_Center partition","Native_Room wall brick faces"]
    if name in allowed:
     print("PASS blocked ",profile," ",mode," owner=",name," pos=",actor.position," moves=",moves," support=",checked)
     quit(0);return false
   fail("unexpected collision "+name+" normal "+str(hit.get_normal()));return false
  var now=Vector2(actor.position.x,actor.position.z)
  var actual=now-p
  if actual.length()>.0105 or actual.dot(delta.normalized())<minf(.000025,delta.length()*.2):
   fail("horizontal progress/deviation "+str(actual));return false
  if not actor.is_on_floor():
   fail("native floor state false");return false
  if not support():return false
 if negative:fail("negative route reached destination");return false
 return true
func run():
 var args=OS.get_cmdline_user_args();profile=args[0];mode=args[1]
 var model=load("res://"+profile+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=29:fail("mesh count "+str(meshes.size()));return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 if mode!="noground":
  var b=StaticBody3D.new();b.name="External_Ground";root.add_child(b);b.position=Vector3(0,-.05,2.67)
  var shape=BoxShape3D.new();shape.size=Vector3(6,.1,1.26);var c=CollisionShape3D.new();c.shape=shape;b.add_child(c)
 actor=CharacterBody3D.new();actor.collision_layer=2;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.02
 root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var cs=CollisionShape3D.new();cs.shape=cap;actor.add_child(cs)
 var left=-1.8355;var right=1.7935;var start=Vector2(0.0 if mode=="pier" else left,2.55)
 actor.position=Vector3(start.x,.896,start.y);world=actor.get_world_3d()
 await physics_frame
 await physics_frame
 var initial=actor.move_and_collide(Vector3(0,-.01,0),false,.0005)
 if mode=="noground":
  if not initial:print("PASS ",profile," omitted ground fails spawn support");quit(0);return
  fail("unexpected initial support");return
 if not initial or str(initial.get_collider().name)!="External_Ground":fail("initial external support");return
 if not support():return
 if mode=="pier":await walk(Vector2(0,1.4),true);return
 if mode=="partition":
  if not await walk(Vector2(left,-.8)):return
  await walk(Vector2(0,-.8),true);return
 targets=[Vector2(left,-.8),Vector2(left,2.55),Vector2(right,2.55),Vector2(right,-.8),Vector2(right,2.55),Vector2(left,2.55)]
 for t in targets:
  if not await walk(t):return
 if Vector2(actor.position.x,actor.position.z).distance_to(start)>.002:fail("end");return
 print("PASS ",profile," full moves=",moves," support=",checked," max_y=",max_y," owners=",owners," end=",actor.position)
 quit(0)
