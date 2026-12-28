extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func stage(name:String)->int:
 if name.begins_with("Native_Arrival stair · tread "):return int(name.get_slice(" ",4))
 if name=="Native_Walkable upper uthan with earth aggregate":return 5
 return -1
func run():
 var a=OS.get_cmdline_user_args();var variant=a[0];var kit=a[1]=="kit";var omitted=a[2]=="missing"
 var model=load("res://"+variant+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR mesh count ",meshes.size());quit(2);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(277 if kit else 252):print("ERROR kit count");quit(2);return
 for m in meshes:
  if omitted and str(m.name)=="Arrival stair · tread 2":continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var s=CollisionShape3D.new();s.shape=cap;var body=CharacterBody3D.new();root.add_child(body);body.add_child(s)
 body.collision_layer=2;body.collision_mask=1;body.safe_margin=.0005
 body.position=Vector3(-3.45,.336,7.685)
 var checks=0;var steps=0;var ascending=true;var order:Array[int]=[];var target=6.30;var max_lateral=0.0;var max_gap=0.0;var edges=0
 await physics_frame
 await physics_frame
 var initial=body.move_and_collide(Vector3(0,-.002,0),false,.0005)
 if not initial or stage(str(initial.get_collider().name))!=1:print("ERROR initial support",body.position);quit(4);return
 order.append(1)
 for tick in range(500):
  await physics_frame
  var prev=body.position;var dz=target-prev.z
  if absf(dz)<.0001:
   if ascending:ascending=false;target=7.685;continue
   if omitted:print("ERROR missing tread reached full route");quit(9);return
   if order!=[1,2,3,4,5,4,3,2,1]:print("ERROR stage order ",order);quit(9);return
   print("PASS route variant=",variant," kit=",kit," checks=",checks," steps=",steps," native_order=",order," edges=",edges," max_gap=",max_gap," max_lateral=",max_lateral," end=",prev);quit(0);return
  var motion=Vector3(0,0,clampf(dz,-.01,.01));var hit=body.move_and_collide(motion,false,.0005)
  if hit:
   var own=str(hit.get_collider().name);var st=stage(own)
   if not ascending or st<2 or st>5 or hit.get_normal().y>.99:print("ERROR motion contact ",own," ",hit.get_normal()," ",body.position," tick=",tick);quit(5);return
   var origin=body.position;var up=Vector3(0,.145,0)
   if body.test_move(body.transform,up,null,.0005):print("ERROR up blocked ",origin);quit(5);return
   if body.move_and_collide(up,false,.0005):print("ERROR upward sweep ",origin);quit(5);return
   var forward=body.move_and_collide(Vector3(0,0,-.12),false,.0005)
   if forward and stage(str(forward.get_collider().name))!=st+1:print("ERROR forward sweep ",forward.get_collider().name);quit(5);return
   var down=body.move_and_collide(Vector3(0,-.152,0),false,.0005)
   if not down or not (stage(str(down.get_collider().name))==st or (stage(str(down.get_collider().name))==st+1 and not order.is_empty() and order.back()==st)):
    if omitted:print("BLOCK missing step variant=",variant," kit=",kit," pos=",body.position," steps=",steps," checks=",checks);quit(0);return
    print("ERROR step landing ",st," pos=",body.position," owner=",null if not down else down.get_collider().name);quit(5);return
   var rise=body.position.y-origin.y
   if rise<.02 or rise>.145:print("ERROR rise ",rise," pos=",body.position);quit(5);return
   steps+=1;print("STEP ",steps," owner=",own," landing=",down.get_collider().name," rise=",rise," origin=",origin," end=",body.position)
  var settle=body.move_and_collide(Vector3(0,-.145,0),false,.0005)
  if not settle or stage(str(settle.get_collider().name))<1:
   if omitted:print("BLOCK missing support variant=",variant," kit=",kit," pos=",body.position," steps=",steps," checks=",checks);quit(0);return
   print("ERROR floor ",body.position," owner=",null if not settle else settle.get_collider().name);quit(6);return
  var st=stage(str(settle.get_collider().name));if order.is_empty() or order.back()!=st:order.append(st)
  var p=body.position;var foot=p.y-.895;var h=body.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.02,p.z),Vector3(p.x,foot-.32,p.z),1,[body.get_rid()]))
  if h.is_empty() or stage(str(h.collider.name))<1:
   if omitted:print("BLOCK missing center support variant=",variant," kit=",kit," pos=",p," checks=",checks);quit(0);return
   print("ERROR center support ",p);quit(7);return
  var gap=foot-h.position.y;max_gap=maxf(max_gap,gap)
  if gap<-.005 or gap>.285:print("ERROR gap ",gap," pos=",p);quit(7);return
  if gap>.005:edges+=1
  max_lateral=maxf(max_lateral,absf(p.x+3.45));if max_lateral>.006:print("ERROR lateral ",max_lateral);quit(8);return
  checks+=1
 print("ERROR timeout ",body.position," order=",order);quit(10)
