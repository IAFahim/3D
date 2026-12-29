extends SceneTree
var bodies={}
var opt={}
var side=""
var mode=""
var floor_y=0.0
var center_z=0.0
var deck=""
var landing=""
var actor:CharacterBody3D
var world:World3D
var checks=0
var moves=0
var max_y=0.0
var max_z=0.0
var visited={}
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",side," ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," steps=",moves," supported=",checks)
 quit(2)
func gather(n:Node):
 if n is MeshInstance3D and n.mesh:
  var id=String(n.name).substr(0,3)
  if not id.is_valid_int() or bodies.has(id):fail("invalid owner "+id);return
  var b=StaticBody3D.new()
  b.name="owner_"+id
  b.collision_layer=2 if (mode=="core" and opt.has(id)) or (mode=="missing" and id==deck) else 1
  n.add_child(b)
  var c=CollisionShape3D.new()
  c.shape=n.mesh.create_trimesh_shape()
  c.shape.backface_collision=true
  b.add_child(c)
  bodies[id]=b
 for child in n.get_children():
  if not child is StaticBody3D:gather(child)
func ray_at(x:float,z:float):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,floor_y+.025,z),Vector3(x,floor_y-.05,z),1,[actor.get_rid()]))
func support():
 var pos=actor.position
 var hit=ray_at(pos.x,pos.z)
 if hit.is_empty():
  if mode=="missing" and pos.x<11.52:
   print("PASS missing deck control ",side," x=",pos.x," z=",pos.z," moved=",moves," prior_support=",checks," removed_owner=",deck)
   quit(0);return false
  fail("unsupported center");return false
 var id=str(hit.collider.name).trim_prefix("owner_")
 if not id in [deck,landing] or absf(hit.position.y-floor_y)>.002:
  fail("unexpected support "+id+" y="+str(hit.position.y));return false
 if mode=="missing" and id==deck:fail("removed deck still hit");return false
 visited[id]=visited.get(id,0)+1
 max_y=maxf(max_y,absf(pos.y-.895-floor_y))
 max_z=maxf(max_z,absf(pos.z-center_z))
 if max_y>.003 or max_z>.002:fail("body deviation");return false
 checks+=1;return true
func run():
 var a=OS.get_cmdline_user_args();side=a[0];mode=a[1]
 if side=="front":floor_y=15.48;center_z=6.635;deck="125";landing="553"
 elif side=="rear":floor_y=17.01;center_z=10.40;deck="256";landing="557"
 else:fail("side");return
 var j=JSON.parse_string(FileAccess.get_file_as_string("res://optional.json"))
 for name in j:opt[String(name).substr(0,3)]=true
 if opt.size()!=31:fail("kit owners");return
 var model=load("res://"+OS.get_cmdline_user_args()[-1]+".glb").instantiate();root.add_child(model);gather(model)
 if bodies.size()!=609:fail("mesh owners "+str(bodies.size()));return
 world=model.get_world_3d()
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005
 root.add_child(actor)
 var shape=CapsuleShape3D.new();shape.radius=.23;shape.height=1.79
 var c=CollisionShape3D.new();c.shape=shape;actor.add_child(c)
 actor.position=Vector3(12.8,floor_y+.896,center_z)
 await physics_frame
 await physics_frame
 var initial=actor.move_and_collide(Vector3(0,-.01,0),false,.0005)
 if not initial or str(initial.get_collider().name)!="owner_"+landing:fail("initial support");return
 if not support():return
 for target in [9.8,12.8]:
  while absf(target-actor.position.x)>.0001:
   await physics_frame
   var hit=actor.move_and_collide(Vector3(clampf(target-actor.position.x,-.01,.01),0,0),false,.0005);moves+=1
   if hit:fail("horizontal collision "+str(hit.get_collider().name));return
   if not support():return
   var settle=actor.move_and_collide(Vector3(0,-.01,0),false,.0005)
   if not settle or not str(settle.get_collider().name).trim_prefix("owner_") in [deck,landing]:
    fail("capsule support collision missing");return
 if mode=="missing" or not visited.has(deck) or not visited.has(landing) or actor.position.distance_to(Vector3(12.8,floor_y+.895,center_z))>.003:
  fail("end or missing support owners");return
 print("PASS ",side," ",mode," moves=",moves," support=",checks," landing/deck=",visited," max_y=",max_y," max_z=",max_z," end=",actor.position)
 quit(0)
