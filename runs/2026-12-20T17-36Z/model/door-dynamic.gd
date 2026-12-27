extends SceneTree
const CENTER=Vector3(.5675,1.085,-.0175)
const BOX=Vector3(1.145,2.17,.045)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func pose(origin:Vector3,a:float)->Transform3D:return Transform3D(Basis(Vector3.UP,deg_to_rad(a)),origin)
func server_pose(body:AnimatableBody3D)->Transform3D:return PhysicsServer3D.body_get_state(body.get_rid(),PhysicsServer3D.BODY_STATE_TRANSFORM)
func overlap(space:PhysicsDirectSpaceState3D,shape:BoxShape3D,trans:Transform3D)->bool:
 var q=PhysicsShapeQueryParameters3D.new();q.shape=shape;q.transform=trans*Transform3D(Basis.IDENTITY,CENTER);q.collision_mask=2;q.margin=.001;return not space.intersect_shape(q,4).is_empty()
func run():
 var args=OS.get_cmdline_user_args();var use_kit=args[0]=="kit";var selected=int(args[1])-1;var mode=args[2] if args.size()>2 else "full"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=711:print("ERROR exterior count ",meshes.size());quit(1);return
 if use_kit:
  var kit=load("res://kit.glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(789 if use_kit else 711):print("ERROR kit count");quit(2);return
 var door_mesh:Array[MeshInstance3D]=[]
 var door_bodies:Array[AnimatableBody3D]=[]
 var origins:Array[Vector3]=[]
 var angles:Array[float]=[105.0,105.0,105.0]
 var shape=BoxShape3D.new();shape.size=BOX
 for m in meshes:
  var nm=str(m.name)
  if "main opening operable leaf" in nm:door_mesh.append(m);continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+nm;m.add_child(b);b.add_child(c)
 door_mesh.sort_custom(func(a,b):return str(a.name)<str(b.name))
 if door_mesh.size()!=3:print("ERROR door count");quit(3);return
 for i in range(3):
  var m=door_mesh[i]
  if not str(m.name).begins_with("Room "+str(i+1)+" main opening operable leaf"):print("ERROR owner");quit(4);return
  var origin=m.global_position;origins.append(origin)
  var box=m.mesh.get_aabb()
  if not box.position.is_equal_approx(CENTER-BOX/2) or not box.size.is_equal_approx(BOX):print("ERROR box ",box);quit(5);return
  var a=AnimatableBody3D.new();a.name="Door_"+str(i+1);a.sync_to_physics=false;root.add_child(a);a.global_transform=pose(origin,105)
  m.reparent(a,false);m.transform=Transform3D.IDENTITY
  var c=CollisionShape3D.new();c.shape=shape;c.position=CENTER;a.add_child(c);door_bodies.append(a)
 var capsule=CapsuleShape3D.new();capsule.radius=.23;capsule.height=1.79
 var body=CharacterBody3D.new();root.add_child(body);var cs=CollisionShape3D.new();cs.shape=capsule;body.add_child(cs);body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var x=1.1375+5*selected;body.position=Vector3(x,3.656,-.35)
 await physics_frame;await physics_frame
 var space=body.get_world_3d().direct_space_state
 var blocked=0;var checks=0;var moving=0;var hold=0;var released=false;var blocked_angle=-1.0;var reopening=false;var released_angle=-1.0
 for tick in range(1000):
  await physics_frame
  for i in range(3):
   var expected=pose(origins[i],angles[i]);var actual=server_pose(door_bodies[i])
   if not actual.is_equal_approx(expected) or not door_mesh[i].global_transform.is_equal_approx(expected):
    if mode=="stale" and tick==11 and i==selected and actual.is_equal_approx(expected):print("PASS_NEG stale visual-only room=",i+1);quit(0);return
    if mode=="wrong" and tick==11 and i==(selected+1)%3 and door_mesh[i].global_transform.is_equal_approx(actual):print("PASS_NEG wrong room command room=",i+1);quit(0);return
    print("ERROR stale or wrong pose ",tick," room ",i," actual ",actual," expected ",expected);quit(6);return
   if overlap(space,shape,actual):
    if mode=="unguarded" and i==selected:print("PASS_NEG missing occupancy guard room=",i+1," tick=",tick," angle=",angles[i]);quit(0);return
    print("ERROR current occupied collision ",tick," room ",i);quit(7);return
   checks+=1
  if not released and angles[(selected+1)%3]==0 and angles[(selected+2)%3]==0:
   if angles[selected]<=0 or blocked==0:print("ERROR occupant not isolated");quit(8);return
   hold+=1
   if hold==30:released=true;released_angle=angles[selected]
  if released and not reopening and body.position.z<.89:
   body.velocity=Vector3(0,-.6,1.2);body.move_and_slide();moving+=1
   var foot=body.position.y-.895
   var ray=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(body.position.x,foot+.03,body.position.z),Vector3(body.position.x,foot-.04,body.position.z),1,[body.get_rid()]))
   if ray.is_empty() or not str(ray.collider.name).begins_with("Native_Continuous classroom and gallery structural deck") or abs(foot-2.76)>.005 or abs(body.position.x-x)>.005:print("ERROR route ",body.position);quit(9);return
   for j in range(body.get_slide_collision_count()):
    var col=body.get_slide_collision(j)
    if col.get_normal().y<.95 or not str(col.get_collider().name).begins_with("Native_Continuous classroom and gallery structural deck"):print("ERROR moving occupant contact ",col.get_collider().name);quit(10);return
  elif released and not reopening and angles[selected]==0 and body.position.z>=.89:
   reopening=true
  if reopening and angles==[100.0,100.0,100.0]:
   if mode!="full":print("ERROR negative escaped");quit(13);return
   print("PASS kit=",use_kit," room=",selected+1," pose_checks=",checks," blocked_ticks=",blocked," blocked_angle=",blocked_angle," release_angle=",released_angle," isolated_hold=",hold," movement=",moving," final_angles=",angles," end=",body.position);quit(0);return
  for i in range(3):
   if (reopening and angles[i]>=100) or (not reopening and angles[i]<=0):continue
   var next=minf(100,angles[i]+.5) if reopening else maxf(0,angles[i]-.5);var intended=pose(origins[i],next)
   if overlap(space,shape,intended) and mode!="unguarded":
    if i!=selected:print("ERROR wrong room paused");quit(11);return
    blocked+=1;blocked_angle=angles[i];continue
   angles[i]=next;door_bodies[i].global_transform=intended
  if tick==10 and mode=="stale":door_mesh[selected].rotation.y=deg_to_rad(3)
  if tick==10 and mode=="wrong":door_bodies[(selected+1)%3].global_transform=pose(origins[(selected+1)%3],angles[(selected+1)%3]+3)
 print("ERROR timeout ",angles," ",body.position);quit(12)
