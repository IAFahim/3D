extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D: meshes.append(n)
 for c in n.get_children(): gather(c,meshes)
func _initialize():call_deferred("run")
func support(p:Vector3,b:CharacterBody3D)->Dictionary:
 var foot=p.y-.895
 return b.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.015,p.z),Vector3(p.x,foot-.135,p.z),1,[b.get_rid()]))
func own(h:Dictionary)->String:
 return "" if h.is_empty() else str(h.collider.name)
func stage(n:String)->int:
 if n.begins_with("Native_Street landing"):return 0
 if n.begins_with("Native_Ground threshold 100 mm"):return 1
 if n.begins_with("Native_Portico floor and second rise"):return 2
 if n.begins_with("Native_Dome bath bearing brick floor"):return 3
 if n.begins_with("Native_Former cool room floor"):return 4
 if n.begins_with("Native_Service courtyard east paving"):return 5
 return -1
func run():
 var args=OS.get_cmdline_user_args()
 var mode=args[0];var x=float(args[1]);var kit=args[2]=="kit"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=524:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var furniture=load("res://kit.glb").instantiate();root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(534 if kit else 524):print("ERROR kit count");quit(2);return
 var omitted=0
 for m in meshes:
  var nm=str(m.name)
  if (mode=="missing_threshold" and nm.begins_with("Ground threshold 100 mm")) or (mode=="missing_portico" and nm.begins_with("Portico floor and second rise")) or (mode=="missing_cool" and nm.begins_with("Former cool room floor")) or (mode=="missing_paving" and nm.begins_with("Service courtyard east paving")):omitted+=1;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+nm;m.add_child(b);b.add_child(c)
 if omitted!=(1 if mode.begins_with("missing") else 0):print("ERROR omitted count ",omitted);quit(3);return
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.safe_margin=.0005
 body.position=Vector3(x,.896,4.50)
 var order:Array[int]=[];var count=0;var max_gap=0.0;var max_lateral=0.0;var steps=0;var edge_transitions=0
 var phases=[Vector3(x,0,-3.02),Vector3(13.9,0,-3.02),Vector3(x,0,-3.02),Vector3(x,0,4.50)]
 var phase=0
 await physics_frame
 for tick in range(4200):
  await physics_frame
  var p=body.position
  var target:Vector3=phases[phase]
  var delta=Vector3(target.x-p.x,0,target.z-p.z)
  if delta.length()<.0001:
   if phase==3:
    if mode!="full" or order!=[0,1,2,3,4,5,4,3,2,1,0] or steps!=2:print("ERROR result ",order," steps ",steps);quit(9);return
    print("ROUNDTRIP kit=",kit," x=",x," ticks=",tick," floor_checks=",count," order=",order," native_stepups=",steps," edge_samples=",edge_transitions," max_center_gap=",max_gap," max_lateral=",max_lateral," end=",p);quit(0);return
   phase+=1;continue
  var move=delta.limit_length(.01)
  # Actual horizontal sweep, never reposition character at a waypoint.
  var hit=body.move_and_collide(move,false,.0005)
  if hit:
   var n=str(hit.get_collider().name)
   if mode=="edge" and "jamb" in n and body.position.z>1.9:
    print("BLOCK jamb kit=",kit," tick=",tick," owner=",n," pos=",body.position," floor_checks=",count);quit(0);return
   if phase==0 and (stage(n)==1 or stage(n)==2) and hit.get_normal().y<.99:
    # Bound actual ascent to one 100 mm rise plus five mm skin. Native sweeps in all three directions.
    var origin=body.position
    var up=Vector3(0,.105,0)
    var advance=Vector3(0,0,-.26)
    if body.test_move(body.transform,up,null,.0005):print("ERROR stair upward blocked ",origin);quit(5);return
    if body.move_and_collide(up,false,.0005):print("ERROR step up sweep");quit(5);return
    if body.move_and_collide(advance,false,.0005):print("ERROR step forward sweep ",body.position);quit(5);return
    var down=body.move_and_collide(Vector3(0,-.112,0),false,.0005)
    if not down or stage(str(down.get_collider().name))!=stage(n):print("ERROR stair landing ",body.position);quit(5);return
    var rise=body.position.y-origin.y
    if rise<.045 or rise>.105:print("ERROR rise ",rise," origin=",origin," land=",body.position);quit(5);return
    steps+=1;print("STEP ",steps," owner=",n," origin=",origin," land=",body.position," net_rise=",rise)
   else:
    print("ERROR unexpected contact ",n," normal=",hit.get_normal()," pos=",body.position);quit(5);return
  # Sweep down at most one riser plus skin; native collision stops the descent.
  var settle=body.move_and_collide(Vector3(0,-.105,0),false,.0005)
  var h=support(body.position,body);var n=own(h);var st=stage(n)
  if st<0:
   if count>0 and ((mode=="missing_threshold" or mode=="missing_portico") and phase==0 and body.position.z<3.14 and body.position.z>-.14 or mode=="missing_cool" and phase==1 and body.position.x>=6.84 or mode=="missing_paving" and phase==1 and body.position.x>=11.39):
    print("BLOCK missing kit=",kit," mode=",mode," owner=",n," pos=",body.position," floor_checks=",count);quit(0);return
   print("ERROR unsupported owner=",n," pos=",body.position," tick=",tick);quit(6);return
  if not settle or stage(str(settle.get_collider().name))<0:
   print("ERROR no native support collision ",body.position," ray=",n);quit(6);return
  var gap=body.position.y-.895-float(h.position.y)
  if gap<-.005 or gap>.105:print("ERROR foot unsupported ",gap," ",body.position);quit(7);return
  if gap>.005:
   if phase!=3 or not (abs(body.position.z-2.4)<.25 or abs(body.position.z-3.13)<.25):print("ERROR unexpected edge support gap ",gap," ",body.position);quit(7);return
   edge_transitions+=1
  max_gap=max(gap,max_gap);count+=1
  if order.is_empty() or order.back()!=st:order.append(st)
  var lateral=abs(body.position.x-x) if phase==0 or phase==3 else abs(body.position.z+3.02)
  max_lateral=max(max_lateral,lateral)
  if lateral>.006:print("ERROR lateral ",lateral);quit(8);return
 print("ERROR timeout ",body.position," order=",order);quit(10)
