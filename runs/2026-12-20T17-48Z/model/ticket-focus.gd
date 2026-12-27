extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func suffix(i:int)->String:return "" if i==0 else "_%03d"%i
func hit_name(hit:Dictionary)->String:return "" if hit.is_empty() else str(hit.collider.name)
func ray(space:PhysicsDirectSpaceState3D,a:Vector3,b:Vector3,body:CharacterBody3D)->Dictionary:return space.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,1,[body.get_rid()]))
func run():
 var args=OS.get_cmdline_user_args();var kit=args[0]=="kit";var i=int(args[1])-1
 var centers=[-14.27,-12.70,-11.13];var x:float=centers[i]
 var model=load("res://exterior.glb").instantiate();root.add_child(model);var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=772:print("ERROR exterior count");quit(1);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(902 if kit else 772):print("ERROR kit count");quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape);body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005;body.position=Vector3(x,1.076,5)
 await physics_frame;await physics_frame
 var space=body.get_world_3d().direct_space_state;var top="Native_Ticket counter warm stone top";var frame="Native_Ticket glazed booth lower solid frame";var console_name="Native_Optional ticket equipment console"
 var far=ray(space,Vector3(x,1.45,5),Vector3(x,1.27,2.2),body)
 if hit_name(far)!=top+suffix(i) or absf(far.position.z-2.51)>.002:print("ERROR far ",hit_name(far));quit(3);return
 var target=3.6;var checks=0;var leg=0;var ray_checks=1;var far_distance=Vector3(x,1.45,5).distance_to(far.position)
 for tick in range(500):
  await physics_frame
  var zdelta=target-body.position.z;body.velocity=Vector3(0,-.6,clampf(zdelta*120,-1.2,1.2));body.move_and_slide();var pos=body.position;var foot=pos.y-.895
  var floor_hit=ray(space,Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),body)
  if not hit_name(floor_hit).begins_with("Native_Raised continuous pedestrian concourse") or absf(foot-.18)>.005 or absf(pos.x-x)>.005:print("ERROR floor ",pos," ",hit_name(floor_hit));quit(4);return
  for j in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(j)
   if col.get_normal().y<.95 or not str(col.get_collider().name).begins_with("Native_Raised continuous pedestrian concourse"):print("ERROR contact ",col.get_collider().name);quit(5);return
  checks+=1
  if absf(pos.z-target)<.001:
   if leg==0:
    var eye=Vector3(pos.x,1.45,pos.z)
    var own=ray(space,eye,Vector3(x,1.27,2.2),body);var horizontal=ray(space,eye,Vector3(x,1.45,1.5),body);var high=ray(space,eye,Vector3(x+.58,1.85,1.5),body);var rear=ray(space,Vector3(x,1.45,.9),Vector3(x,1.27,2.2),body)
    if hit_name(own)!=top+suffix(i) or absf(own.position.z-2.51)>.002 or absf(own.position.y-1.309857)>.002 or hit_name(horizontal)!=(console_name if kit else frame)+suffix(i) or absf(horizontal.position.z-(2.24 if kit else 1.78))>.002 or not high.is_empty() or hit_name(rear)!=frame+suffix(i) or absf(rear.position.z-1.7)>.002:print("ERROR local rays ",hit_name(own)," / ",hit_name(horizontal)," / ",hit_name(high)," / ",hit_name(rear));quit(6);return
    ray_checks+=4
    for j in range(3):
     if j==i:continue
     var cross=ray(space,eye,Vector3(centers[j],1.27,2.2),body);var expected=top+suffix(j);var y=1.309857;var z=2.51
     if i==0 and j==2:expected="Native_Ticket service-window side stile_004";y=1.31219;z=2.52815
     if i==2 and j==0:expected="Native_Ticket service-window side stile_001";y=1.31219;z=2.52815
     if hit_name(cross)!=expected or absf(cross.position.y-y)>.002 or absf(cross.position.z-z)>.002 or hit_name(cross)==hit_name(own):print("ERROR cross ",i," to ",j," ",hit_name(cross));quit(7);return
     print("CROSS ",i+1,"->",j+1," ",hit_name(cross)," ",cross.position);ray_checks+=1
    print("STANCE ",pos," own=",hit_name(own)," horizontal=",hit_name(horizontal)," high=clear rear=",hit_name(rear)," far_dist=",far_distance," near_dist=",eye.distance_to(own.position));leg=1;target=5
   else:
    print("PASS kit=",kit," counter=",i+1," supported_steps=",checks," ray_checks=",ray_checks," end=",pos);quit(0);return
 print("ERROR timeout");quit(8)
