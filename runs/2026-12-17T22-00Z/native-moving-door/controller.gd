extends SceneTree
var door: MeshInstance3D
var moving: AnimatableBody3D
var player: CharacterBody3D
var parts:Array[ConvexPolygonShape3D]=[]
var angle=0.0
var checks=0
var support_checks=0
var max_pose=0.0
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func pose_error()->float:
 var actual=PhysicsServer3D.body_get_state(moving.get_rid(),PhysicsServer3D.BODY_STATE_TRANSFORM) as Transform3D
 var wanted=door.global_transform
 return max(actual.origin.distance_to(wanted.origin),max(actual.basis.x.distance_to(wanted.basis.x),max(actual.basis.y.distance_to(wanted.basis.y),actual.basis.z.distance_to(wanted.basis.z))))
func overlaps_player(a:float)->bool:
 var trans=Transform3D(Basis(Vector3.UP,deg_to_rad(a)),door.global_position)
 var space=door.get_world_3d().direct_space_state
 for part in parts:
  var q=PhysicsShapeQueryParameters3D.new();q.shape=part;q.transform=trans;q.collision_mask=2;q.margin=0
  for hit in space.intersect_shape(q,8):
   if hit.collider==player:return true
 return false
func set_pose(a:float,stale:bool=false):
 angle=a;door.rotation.y=deg_to_rad(a);door.force_update_transform()
 if not stale:moving.global_transform=door.global_transform;moving.force_update_transform()
 await physics_frame
 var err=pose_error();max_pose=max(max_pose,err);checks+=1
 return err<0.00001
func support()->bool:
 var p=player.position;var foot=p.y-.895
 var q=PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.03,p.z),Vector3(p.x,foot-.04,p.z),1,[player.get_rid()])
 var hit=player.get_world_3d().direct_space_state.intersect_ray(q)
 if hit.is_empty() or not str(hit.collider.name).begins_with("Native_Plinth brick and walking deck") or abs(foot-.12)>.005:return false
 support_checks+=1;return true
func run():
 var args=OS.get_cmdline_user_args();var mode=args[0]
 var model=load("res://atchala.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=26:print("ERROR meshes");quit(1);return
 for m in meshes:
  var name=str(m.name)
  if name.begins_with("Entrance_Hinge_Right"):door=m;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(c)
 if door==null:print("ERROR door");quit(2);return
 moving=AnimatableBody3D.new();moving.name="Native_Entrance_Hinge_Right";moving.sync_to_physics=false;root.add_child(moving);moving.global_transform=door.global_transform
 var input=JSON.parse_string(FileAccess.get_file_as_string("res://doorparts.json"))
 if input.size()!=4:print("ERROR parts");quit(3);return
 for box in input:
  var points=PackedVector3Array()
  for p in box:points.append(Vector3(p[0],p[1],p[2]))
  if points.size()!=8:print("ERROR points");quit(4);return
  var shape=ConvexPolygonShape3D.new();shape.points=points;parts.append(shape)
  var c=CollisionShape3D.new();c.shape=shape;moving.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 player=CharacterBody3D.new();player.collision_layer=2;player.collision_mask=1;player.floor_snap_length=.025;player.safe_margin=.0005;root.add_child(player)
 var c=CollisionShape3D.new();c.shape=cap;player.add_child(c)
 var occupied=mode=="occupied" or mode=="unguarded"
 player.position=Vector3(0 if occupied else -1,1.016,1.2)
 await physics_frame;await physics_frame
 if not support():print("ERROR initial support ",player.position);quit(5);return
 if mode=="stale":
  if await set_pose(-.25,true):print("ERROR undetected stale collider");quit(6);return
  print("STALE detected pose_error=",max_pose);quit(0);return
 if occupied:
  if not await set_pose(-103):print("ERROR initial pose",max_pose);quit(7);return
  if overlaps_player(angle):print("ERROR initial occupied overlap");quit(8);return
 else:
  for i in range(1,413):
   var next=-min(103.0,i*.25)
   if overlaps_player(next) or not await set_pose(next):print("ERROR opening ",next," pose=",max_pose);quit(9);return
 if angle!=-103:print("ERROR did not open");quit(10);return
 var paused=false;var blocked=0.0;var walk_steps=0
 for i in range(1,413):
  var next=min(0.0,-103.0+i*.25)
  if overlaps_player(next):
   if mode=="unguarded":
    if not await set_pose(next):print("ERROR negative sync");quit(11);return
    if not overlaps_player(angle):print("ERROR negative no overlap");quit(12);return
    print("UNGUARDED overlap angle=",angle," checks=",checks);quit(0);return
   if not occupied or paused:print("ERROR unexpected obstruction ",next);quit(13);return
   blocked=next;paused=true
   for hold in range(30):
    await physics_frame
    if not overlaps_player(next) or overlaps_player(angle) or pose_error()>=.00001 or not support():
     print("ERROR hold ",hold," angle=",angle);quit(14);return
   print("PAUSE angle=",angle," proposed=",blocked," held=30")
   for tick in range(150):
    await physics_frame
    player.velocity=Vector3(-1.2,-.6,0);player.move_and_slide()
    if overlaps_player(angle) or pose_error()>=.00001 or not support():
     print("ERROR player escape ",tick," ",player.position);quit(15);return
    for j in range(player.get_slide_collision_count()):
     if not str(player.get_slide_collision(j).get_collider().name).begins_with("Native_Plinth brick and walking deck"):
      print("ERROR escape obstacle ",player.get_slide_collision(j).get_collider().name);quit(16);return
    walk_steps+=1
    if player.position.x<=-.99:break
   if overlaps_player(next) or player.position.x>-.99:print("ERROR escape insufficient ",player.position);quit(17);return
   print("CLEARED positioned=",player.position," moves=",walk_steps)
  if not await set_pose(next) or overlaps_player(angle):
   print("ERROR close pose ",next," err=",max_pose);quit(18);return
 if angle!=0 or (occupied and not paused) or (not occupied and paused):print("ERROR final angle/control");quit(19);return
 print("PASS mode=",mode," angle=",angle," checks=",checks," support=",support_checks," pause=",paused," blocked=",blocked," walk=",walk_steps," max_pose_error=",max_pose)
 quit(0)
