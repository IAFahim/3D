extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(w:World3D,p:Vector3,q:Vector3,b:CharacterBody3D)->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,1,[b.get_rid()]))
func name(h:Dictionary)->String:
 return "" if h.is_empty() else str(h.collider.name)
func run():
 var args=OS.get_cmdline_user_args();var kit=args[0]=="kit";var closed=args[1]=="closed"
 var model=load("res://candidate.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=715:print("ERROR exterior count");quit(2);return
 var leaf:MeshInstance3D=null
 for m in meshes:
  if str(m.name).begins_with("Room 2 main opening operable leaf"):leaf=m
 if leaf==null or not leaf.global_position.is_equal_approx(Vector3(5.57,2.787,-.105)):print("ERROR leaf identity");quit(2);return
 if closed:leaf.global_basis=Basis.IDENTITY
 if kit:
  var furniture=load("res://kit.glb").instantiate();root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(793 if kit else 715):print("ERROR combined count ",meshes.size());quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var points:Array[Vector2]=[Vector2(6.1375,.90),Vector2(6.1375,-5.60),Vector2(8.2775,-5.60),Vector2(6.1375,-5.60),Vector2(6.1375,.90)]
 body.position=Vector3(points[0].x,3.656,points[0].y)
 var leg=1;var checks=0;var max_foot=0.0;var path=0.0;var prev=body.position
 var focus=0;var wrong=0
 await physics_frame
 for tick in range(1800):
  await physics_frame
  var dl=points[leg]-Vector2(body.position.x,body.position.z)
  var dir=dl.normalized()*minf(1.2,dl.length()*120)
  body.velocity=Vector3(dir.x,-.6,dir.y);body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  var world=body.get_world_3d();var hit=ray(world,Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),body)
  var owner=name(hit)
  if not owner.begins_with("Native_Continuous classroom and gallery structural deck") or absf(foot-2.76)>.005 or not body.is_on_floor():print("ERROR support ",owner," ",pos);quit(3);return
  max_foot=maxf(max_foot,absf(foot-2.76));checks+=1
  path+=Vector2(pos.x-prev.x,pos.z-prev.z).length();prev=pos
  for i in range(body.get_slide_collision_count()):
   var c=body.get_slide_collision(i);var n=str(c.get_collider().name)
   if c.get_normal().y>.95 and n.begins_with("Native_Continuous classroom and gallery structural deck"):continue
   if closed and n.begins_with("Native_Room 2 main opening operable leaf"):
    print("BLOCK actual closed Room2 leaf kit=",kit," checks=",checks," pos=",pos);quit(0);return
   print("ERROR contact ",n," ",pos);quit(4);return
  if Vector2(pos.x,pos.z).distance_to(points[leg])<.001:
   if leg==2:
    if closed:print("ERROR closed reached board");quit(5);return
    var eye=Vector3(pos.x,foot+1.55,pos.z)
    for i in range(9):
     for j in range(9):
      var q=Vector3(lerpf(7.30,9.21,float(i)/8),lerpf(3.82,4.60,float(j)/8),-7.66)
      var h=ray(world,eye,q,body);var n=name(h)
      if n!=("Native_Teacher standing chalkboard_001" if kit else ""):print("ERROR focus ",i,j,n);quit(6);return
      if kit and absf(h.position.z+7.642)>.00002:print("ERROR board depth ",h.position);quit(6);return
      focus+=1
    for other in [0,1]:
     var x0=2.28 if other==0 else 12.28;var x1=4.23 if other==0 else 14.23
     var expected="Native_Separating classroom partition" if other==0 else "Native_Separating classroom partition_001"
     for i in range(3):
      for j in range(3):
       var q=Vector3(lerpf(x0,x1,float(i)/2),lerpf(3.82,4.60,float(j)/2),-7.66)
       var h=ray(world,eye,q,body);var n=name(h)
       if n!=expected:print("ERROR wrong room ",n," expected ",expected);quit(7);return
       wrong+=1
    print("STANCE kit=",kit," actual eye=",eye," own board checks=",focus," wrong room blockers=",wrong)
   leg+=1
   if leg>=points.size():
    if closed or focus!=81 or wrong!=18 or absf(path-17.28)>.03:print("ERROR final ",path);quit(8);return
    print("PASS roundtrip kit=",kit," checks=",checks," path=",path," max_foot=",max_foot," end=",pos," focus=",focus," wrong=",wrong);quit(0);return
 print("ERROR timeout ",body.position);quit(9)
