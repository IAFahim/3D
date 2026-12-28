extends SceneTree
func gather(n:Node, meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
var body:CharacterBody3D
var active:AnimatableBody3D
var other:AnimatableBody3D
var visual:MeshInstance3D
var other_visual:MeshInstance3D
var exact:BoxShape3D
var wide:BoxShape3D
var origin:Vector3
var other_start:Transform3D
var angle=-102.0
var checks=0
var poses=0
var held=0
var max_foot=0.0
var max_lateral=0.0
var lane=0.0
func fail(s:String):
 print("ERROR ",s);quit(9)
func transform_at(a:float)->Transform3D:
 return Transform3D(Basis(Vector3.UP,deg_to_rad(a)),origin)
func overlap(a:float,shape:BoxShape3D)->bool:
 var q=PhysicsShapeQueryParameters3D.new()
 q.shape=shape
 q.transform=transform_at(a)*Transform3D(Basis.IDENTITY,Vector3(.445,1.07,-.0245))
 q.collision_mask=2;q.margin=.001
 return not body.get_world_3d().direct_space_state.intersect_shape(q,8).is_empty()
func pose_ok()->bool:
 var expected=transform_at(angle)
 var phys:Transform3D=PhysicsServer3D.body_get_state(active.get_rid(),PhysicsServer3D.BODY_STATE_TRANSFORM)
 return expected.is_equal_approx(active.global_transform) and expected.is_equal_approx(visual.global_transform) and expected.is_equal_approx(phys) and other_start.is_equal_approx(other.global_transform) and other_start.is_equal_approx(other_visual.global_transform)
func step(a:float)->bool:
 active.global_transform=transform_at(a);angle=a
 await physics_frame
 if not pose_ok():fail("native/visual pose mismatch at "+str(angle));return false
 poses+=1
 return true
func walk(target:float,allow_closed:bool=false)->bool:
 for tick in range(400):
  await physics_frame
  var zdelta=target-body.position.z
  body.velocity=Vector3(0,-.6,clampf(zdelta*120.0,-1.2,1.2));body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  var space=body.get_world_3d().direct_space_state
  var hit=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()]))
  var owner="" if hit.is_empty() else str(hit.collider.name)
  max_foot=maxf(max_foot,absf(foot-.18));max_lateral=maxf(max_lateral,absf(pos.x-lane))
  if not owner.begins_with("Native_Raised continuous pedestrian concourse") or absf(foot-.18)>.005 or max_lateral>.005:fail("floor/lateral "+str(pos)+" "+owner);return false
  checks+=1
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if col.get_normal().y>.95 and name.begins_with("Native_Raised continuous pedestrian concourse"):continue
   if allow_closed and col.get_collider()==active:
    print("BLOCK closed leaf angle=",angle," pos=",pos," support=",checks);return true
   fail("unexpected contact "+name+" "+str(pos));return false
  if absf(pos.z-target)<.001:
   if allow_closed:fail("crossed closed leaf");return false
   return true
 fail("walk timeout");return false
func run():
 var args=OS.get_cmdline_user_args();var mode=args[0];var kit=args[1]=="kit";var east=args[2]=="east"
 var m=load("res://exterior.glb").instantiate();root.add_child(m)
 var mesh:Array[MeshInstance3D]=[];gather(m,mesh)
 if mesh.size()!=780:fail("exterior owner count "+str(mesh.size()));return
 if kit:
  var k=load("res://kit.glb").instantiate();root.add_child(k);gather(k,mesh)
 if mesh.size()!=(910 if kit else 780):fail("total owner count");return
 exact=BoxShape3D.new();exact.size=Vector3(.89,2.14,.049)
 wide=BoxShape3D.new();wide.size=Vector3(.908,2.14,.067)
 var doors:Array[AnimatableBody3D]=[];var leaves:Array[MeshInstance3D]=[]
 for x in mesh:
  var n=str(x.name)
  if n.to_lower().contains("restroom") and n.to_lower().contains("leaf"):
   var t=x.global_transform
   if not (abs(t.origin.x-16.8)<.001 or abs(t.origin.x-19.01)<.001) or abs(t.origin.y-.194)>.001 or abs(t.origin.z-.096)>.001:fail("unexpected pivot "+str(t));return
   if not t.basis.is_equal_approx(Basis(Vector3.UP,deg_to_rad(-102.0))):fail("unexpected imported rotation "+str(t));return
   var bb=x.get_aabb()
   if not bb.position.is_equal_approx(Vector3(0,0,-.049)) or not bb.size.is_equal_approx(Vector3(.89,2.14,.049)):fail("unexpected bounds "+str(bb));return
   var door=AnimatableBody3D.new();door.name="Dynamic_"+n;door.sync_to_physics=false;door.collision_layer=1;door.collision_mask=0;root.add_child(door);door.global_transform=t
   x.reparent(door,true)
   var c=CollisionShape3D.new();c.shape=exact;c.position=Vector3(.445,1.07,-.0245);door.add_child(c);doors.append(door);leaves.append(x)
  else:
   var c=CollisionShape3D.new();c.shape=x.mesh.create_trimesh_shape();c.shape.backface_collision=true
   var b=StaticBody3D.new();b.name="Native_"+n;x.add_child(b);b.add_child(c)
 if doors.size()!=2:fail("leaf count");return
 var idx=0 if (doors[0].global_position.x>18)==east else 1
 active=doors[idx];visual=leaves[idx];other=doors[1-idx];other_visual=leaves[1-idx];origin=active.global_position;other_start=other.global_transform
 lane=18.495 if east else 16.23
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 body.position=Vector3(lane,1.076,1.4)
 await physics_frame
 await physics_frame
 if not pose_ok():fail("initial native pose");return
 if mode=="closed":
  if not await step(-180):return
  if not await walk(-1.75,true):return
  quit(0);return
 if mode=="stale":
  visual.global_transform=transform_at(-150)
  await physics_frame
  if pose_ok():fail("stale visual accepted");return
  print("BLOCK stale visual pose mismatch");quit(0);return
 if not await walk(.55):return
 var stop_angle=0.0;var stopped=false
 for i in range(156):
  var proposed=angle-.5
  if mode=="guarded" and overlap(proposed,wide):
   stopped=true;stop_angle=angle;break
  if not await step(proposed):return
  if overlap(angle,exact):
   if mode=="unguarded":print("BLOCK unguarded actual overlap angle=",angle," checks=",checks," poses=",poses);quit(0);return
   fail("guarded actual overlap at "+str(angle));return
 if mode!="guarded" or not stopped:fail("expected guard stop/negative overlap");return
 for tick in range(30):
  await physics_frame
  if angle!=stop_angle or not pose_ok() or overlap(angle,exact) or not overlap(angle-.5,wide):fail("hold failed");return
  held+=1
 print("HOLD angle=",angle," ticks=",held," position=",body.position)
 if not await walk(-1.75):return
 if overlap(angle,exact):fail("actual overlap after inward clear");return
 var space=body.get_world_3d().direct_space_state;var eye=Vector3(body.position.x,1.45,body.position.z)
 var own_x=18.6 if east else 16.4;var other_x=16.4 if east else 18.6
 var own=space.intersect_ray(PhysicsRayQueryParameters3D.create(eye,Vector3(own_x,1.03,-2.35),1,[body.get_rid()]))
 var cross=space.intersect_ray(PhysicsRayQueryParameters3D.create(eye,Vector3(other_x,1.03,-2.35),1,[body.get_rid()]))
 var own_name="" if own.is_empty() else str(own.collider.name);var cross_name="" if cross.is_empty() else str(cross.collider.name)
 var expected="Native_Separate service ceramic basin_001" if east else "Native_Separate service ceramic basin"
 if own_name!=(expected if kit else "") or not cross_name.begins_with("Native_Service pod solid partition") or not cross_name.ends_with("001"):fail("stance rays "+own_name+" "+cross_name);return
 while angle>-180:
  var p=angle-.5
  if overlap(p,wide):fail("guard remained blocked after clearing");return
  if not await step(p):return
  if overlap(angle,exact):fail("overlap after clear");return
 while angle<-102:
  var p=angle+.5
  if overlap(p,wide):fail("reopen blocked");return
  if not await step(p):return
  if overlap(angle,exact):fail("reopen overlap");return
 if not await walk(1.4):return
 print("PASS guarded kit=",kit," east=",east," stop=",stop_angle," held=",held," poses=",poses," support=",checks," foot=",max_foot," lateral=",max_lateral," end=",body.position," own=",own_name," cross=",cross_name);quit(0)
