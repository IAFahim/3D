extends SceneTree
var body:CharacterBody3D
var sweeps=0
var supported=0
var lifts=0
var mode=""
var steps:Array[float]=[]
var landings:Array[float]=[]
var failure=""
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func fail(reason:String):
 failure=reason
 print("FAIL mode=",mode," reason=",reason," pos=",body.position if body else Vector3.ZERO," sweeps=",sweeps," support=",supported," up=",steps," down=",landings)
 quit(2)
func move(motion:Vector3)->KinematicCollision3D:
 sweeps+=1
 return body.move_and_collide(motion,false,.0005)
func flat(z:float,max_height:float,allow_door:bool=false)->bool:
 while absf(z-body.position.z)>.0001:
  await physics_frame
  var hit=move(Vector3(0,0,clampf(z-body.position.z,-.01,.01)))
  if hit:
   var owner=str(hit.get_collider().name)
   if allow_door and owner=="Native_Entrance_Hinge_Right":
    print("PASS closed door blocked route at ",body.position," after steps ",steps," sweeps=",sweeps," support=",supported)
    quit(0);return false
   fail("flat hit "+owner);return false
  var down=move(Vector3(0,-.025,0))
  if not down or not str(down.get_collider().name) in ["External_Ground","Native_Seven treads","Native_Level landing","Native_Raised deck"]:
   fail("flat support missing or unexpected");return false
  if absf(body.position.y-.895-max_height)>.003:fail("flat height "+str(body.position.y));return false
  supported+=1
 return true
func traverse(z:float)->bool:
 while absf(z-body.position.z)>.0001:
  await physics_frame
  var hit=move(Vector3(0,0,clampf(z-body.position.z,-.01,.01)))
  if hit:fail("lift/traverse hit "+str(hit.get_collider().name)+" normal "+str(hit.get_normal()));return false
 return true
func settle(height:float,expected:String,amount:float)->bool:
 var down=move(Vector3(0,-amount,0))
 if not down or str(down.get_collider().name)!=expected:
  fail("settle expected "+expected+" observed "+str(down.get_collider().name if down else "none"));return false
 var foot=body.position.y-.895
 var w=body.get_world_3d().direct_space_state
 var ray=w.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(0,foot+.02,body.position.z),Vector3(0,foot-.03,body.position.z),1,[body.get_rid()]))
 if absf(foot-height)>.003 or ray.is_empty() or str(ray.collider.name)!=expected or absf(ray.position.y-height)>.001:fail("settle ray or height expected "+str(height)+" actual "+str(foot));return false
 supported+=1;return true
func run():
 mode=OS.get_cmdline_user_args()[0]
 var model=load("res://Exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=32:fail("mesh count "+str(meshes.size()));return
 for m in meshes:
  if str(m.name)=="Entrance_Hinge_Right" and mode!="closed":m.rotate_y(deg_to_rad(-95.0))
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 if mode!="noground":
  var g=StaticBody3D.new();g.name="External_Ground";root.add_child(g);g.position=Vector3(0,-.05,5.2)
  var shape=BoxShape3D.new();shape.size=Vector3(2.4,.10,1.64);var c=CollisionShape3D.new();c.shape=shape;g.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var s=CollisionShape3D.new();s.shape=cap;body=CharacterBody3D.new();root.add_child(body);body.add_child(s)
 body.collision_layer=2;body.collision_mask=1;body.safe_margin=.0005;body.position=Vector3(0,.896,4.95)
 await physics_frame
 await physics_frame
 var first=move(Vector3(0,-.01,0))
 if mode=="noground":
  if not first:print("PASS omitted external ground fails spawn support");quit(0);return
  fail("omitted ground unexpectedly supported");return
 if not first or str(first.get_collider().name)!="External_Ground":fail("initial ground");return
 supported+=1
 if not await flat(4.66,0):return
 var zs=[4.35,4.07,3.79,3.51,3.23,2.95,2.67]
 for i in range(7):
  var up=Vector3(0,.185,0)
  if body.test_move(body.transform,up,null,.0005) or move(up):fail("up sweep "+str(i));return
  lifts+=1
  if not await traverse(zs[i]):return
  if not settle((i+1)*.18,"Native_Seven treads",.012):return
  steps.append((i+1)*.18)
 if not await flat(1.0,1.26,mode=="closed"):return
 if mode=="closed":fail("closed leaf did not block");return
 if not await flat(2.67,1.26):return
 for i in range(5,-1,-1):
  if not await traverse(zs[i]):return
  if not settle((i+1)*.18,"Native_Seven treads",.185):return
  landings.append((i+1)*.18)
 if not await traverse(4.66):return
 if not settle(0,"External_Ground",.185):return
 landings.append(0.)
 if not await flat(4.95,0.):return
 if absf(body.position.x)>.002 or absf(body.position.z-4.95)>.002 or absf(body.position.y-.895)>.003:fail("end");return
 print("PASS roundtrip open height sequence=",steps," down=",landings," sweeps=",sweeps," support=",supported," lift stages=",lifts," end=",body.position," test-only external terrain")
 quit(0)
