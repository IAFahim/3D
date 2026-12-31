extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func stage(name:String)->int:
 if name.begins_with("Native_Arrival stair · tread "):return int(name.get_slice(" ",4))
 if name=="Native_Walkable upper uthan with earth aggregate":return 5
 return -1
func lip_surface(name:String,point:Vector3,normal:Vector3,center:Vector3,margin:float)->bool:
 # Only the actual exposed 40 mm top lip of the mound within the original stair approach.
 return name=="Native_Floodplain mound · fired brick facing" and absf(center.x+3.45)<=.006 and absf(point.x-center.x)<=margin and absf(point.y+.01)<=margin and point.z>=6.86-margin and point.z<=6.90+margin and normal.y>0 and normal.z>=-margin and absf(normal.x)<=margin and center.z>=6.86-.23-margin and center.z<=6.90+.23+margin
func contact_stage(hit:KinematicCollision3D,body:CharacterBody3D)->int:
 if not hit:return -1
 var own=str(hit.get_collider().name)
 var ordinary=stage(own)
 if ordinary>=1:return ordinary
 var q=hit.get_position();var n=hit.get_normal();var p=body.position;var m=body.safe_margin
 if not lip_surface(own,q,n,p,m):return -1
 var axis_bottom=p-Vector3(0,.895-.23,0)
 if absf(axis_bottom.distance_to(q)-.23)>m:return -1
 if q.y>axis_bottom.y:return -1
 print("UPPER LIP contact pos=",p," point=",q," normal=",n)
 return 5
func ray_stage(h:Dictionary,p:Vector3,m:float)->int:
 if h.is_empty():return -1
 var own=str(h.collider.name);var ordinary=stage(own)
 if ordinary>=1:return ordinary
 return 5 if lip_surface(own,h.position,h.normal,p,m) else -1
func diagnostic_vector(v:Vector3)->Array:
 return [v.x,v.y,v.z]
func diagnose_floor(hit:KinematicCollision3D,body:CharacterBody3D,previous:Vector3,before_settle:Vector3,move:Vector3,tick:int,ascending:bool):
 var p=body.position
 var m=body.safe_margin
 var report={"tick":tick,"ascending":ascending,"previous_center":diagnostic_vector(previous),"before_settle_center":diagnostic_vector(before_settle),"center":diagnostic_vector(p),"horizontal_requested":diagnostic_vector(move),"settle_budget":[0,-.145,0],"safe_margin":m,"capsule_radius":.23,"capsule_height":1.79,"collision_present":hit!=null}
 if hit:
  var owner=str(hit.get_collider().name)
  var q=hit.get_position()
  var n=hit.get_normal()
  var axis_bottom=p-Vector3(0,.895-.23,0)
  var radial=axis_bottom-q
  var distance=radial.length()
  var radial_unit=radial.normalized()
  var dot=clampf(n.normalized().dot(radial_unit),-1.0,1.0)
  var predicates={
   "ordinary_stage_claim":stage(owner)>=1,
   "brick_facing_owner":owner=="Native_Floodplain mound · fired brick facing",
   "center_x_within_6mm":absf(p.x+3.45)<=.006,
   "point_x_within_margin":absf(q.x-p.x)<=m,
   "point_y_within_top_lip_margin":absf(q.y+.01)<=m,
   "point_z_at_least_lower_lip_minus_margin":q.z>=6.86-m,
   "point_z_at_most_upper_lip_plus_margin":q.z<=6.90+m,
   "normal_y_positive":n.y>0,
   "normal_z_not_negative_beyond_margin":n.z>=-m,
   "normal_x_within_margin":absf(n.x)<=m,
   "center_z_at_least_lower_lip_minus_radius_margin":p.z>=6.86-.23-m,
   "center_z_at_most_upper_lip_plus_radius_margin":p.z<=6.90+.23+m,
   "endpoint_distance_matches_radius_within_margin":absf(distance-.23)<=m,
   "point_not_above_bottom_axis_endpoint":q.y<=axis_bottom.y}
  var rejected=[]
  for key in predicates:
   if key!="ordinary_stage_claim" and not predicates[key]:rejected.append(key)
  report["collider"]=owner
  report["point"]=diagnostic_vector(q)
  report["normal"]=diagnostic_vector(n)
  report["normal_length"]=n.length()
  report["travel"]=diagnostic_vector(hit.get_travel())
  report["remainder"]=diagnostic_vector(hit.get_remainder())
  report["penetration_depth"]=hit.get_depth()
  report["collision_count"]=hit.get_collision_count()
  report["bottom_axis_endpoint"]=diagnostic_vector(axis_bottom)
  report["axis_minus_point"]=diagnostic_vector(radial)
  report["axis_distance"]=distance
  report["radius_residual_signed"]=distance-.23
  report["radius_residual_abs"]=absf(distance-.23)
  report["axis_radial_unit"]=diagnostic_vector(radial_unit)
  report["normal_radial_dot"]=dot
  report["normal_radial_angle_deg"]=rad_to_deg(acos(dot))
  report["normal_yz_projected_slope_deg"]=rad_to_deg(atan2(n.z,n.y))
  report["radial_yz_projected_slope_deg"]=rad_to_deg(atan2(radial.z,radial.y))
  report["normal_angle_from_up_deg"]=rad_to_deg(acos(clampf(n.normalized().y,-1.0,1.0)))
  report["center_vertical_minus_point"]=p.y-q.y
  report["axis_vertical_minus_point"]=axis_bottom.y-q.y
  report["point_z_minus_lip_max"]=q.z-6.90
  report["point_y_plus_lip_offset"]=q.y+.01
  report["predicates"]=predicates
  report["failed_lip_or_radius_predicates"]=rejected
 print("DESCENT_FLOOR_DIAGNOSTIC "+JSON.stringify(report,"",true,true))
func trace_motion(tick:int,phase:String,start:Vector3,request:Vector3,body:CharacterBody3D,hit:KinematicCollision3D):
 var t={"tick":tick,"phase":phase,"old":Array(PackedFloat32Array([start.x,start.y,start.z])),"new":Array(PackedFloat32Array([body.position.x,body.position.y,body.position.z])),"request":str(request)}
 if hit:
  t["owner"]=str(hit.get_collider().name);t["stage"]=stage(t["owner"]);t["point"]=str(hit.get_position());t["normal"]=str(hit.get_normal());t["travel"]=str(hit.get_travel());t["remainder"]=str(hit.get_remainder())
 print("TRACE ",JSON.stringify(t,"",true,true))
func run():
 var a=OS.get_cmdline_user_args();var variant=a[0];var kit=a[1]=="kit";var omitted=a[2]=="missing"
 var model=load("res://"+variant+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR mesh count ",meshes.size());quit(2);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(277 if kit else 252):print("ERROR kit count");quit(2);return
 var collider_count=0;var second=0
 for m in meshes:
  if omitted and str(m.name)=="Arrival stair · tread 2":continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
  collider_count+=1
  if str(m.name)=="Arrival stair · tread 2":second+=1
 print("COUNT ",meshes.size()," ",collider_count," ",second)
 if collider_count!=meshes.size()-int(omitted) or second!=int(not omitted):quit(13);return
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var s=CollisionShape3D.new();s.shape=cap;var body=CharacterBody3D.new();root.add_child(body);body.add_child(s)
 body.collision_layer=2;body.collision_mask=1;body.safe_margin=.0005
 body.position=Vector3(-3.45,.336,7.685)
 var checks=0;var steps=0;var ascending=true;var order:Array[int]=[];var target=6.30;var max_lateral=0.0;var max_gap=0.0;var edges=0
 await physics_frame
 await physics_frame
 var initial_before=body.position
 var initial=body.move_and_collide(Vector3(0,-.002,0),false,.0005)
 trace_motion(-1,"initial",initial_before,Vector3(0,-.002,0),body,initial)
 if not initial or stage(str(initial.get_collider().name))!=1:print("ERROR initial support",body.position);quit(4);return
 order.append(1)
 var actual_order:Array[int]=[1];var initial_pos=body.position;var ascending_checks=0;var descending_checks=0
 for tick in range(500):
  await physics_frame
  var prev=body.position;var dz=target-prev.z
  if absf(dz)<.0001:
   if ascending:print("REACHED deck target=",prev," checked=",ascending_checks," order=",order," actual_order=",actual_order);ascending=false;target=7.685;continue
   if omitted:print("ERROR missing tread reached full route");quit(9);return
   if actual_order!=[1,2,3,4,5,4,3,2,1] or absf(prev.y-initial_pos.y)>.005:print("ERROR actual tread order or return ",actual_order," initial=",initial_pos," end=",prev);quit(9);return
   if order!=[1,2,3,4,5,4,3,2,1]:print("ERROR stage order ",order);quit(9);return
   print("EXACT ORIGINAL OWNERS ",actual_order," ascending_checks=",ascending_checks," descending_checks=",descending_checks," return_error=",prev.distance_to(initial_pos))
   print("PASS route variant=",variant," kit=",kit," checks=",checks," steps=",steps," native_order=",order," edges=",edges," max_gap=",max_gap," max_lateral=",max_lateral," end=",prev);quit(0);return
  var motion=Vector3(0,0,clampf(dz,-.01,.01));var hit=body.move_and_collide(motion,false,.0005)
  trace_motion(tick,"walk",prev,motion,body,hit)
  if hit:
   var own=str(hit.get_collider().name);var st=contact_stage(hit,body)
   if not ascending or st<2 or st>5 or hit.get_normal().y>.99:print("ERROR motion contact ",own," ",hit.get_normal()," ",body.position," tick=",tick);quit(5);return
   var origin=body.position;var up=Vector3(0,.145,0)
   if body.test_move(body.transform,up,null,.0005):print("ERROR up blocked ",origin);quit(5);return
   if body.move_and_collide(up,false,.0005):print("ERROR upward sweep ",origin);quit(5);return
   var lift_end=body.position
   var forward=body.move_and_collide(Vector3(0,0,-.22 if st==5 and own=="Native_Floodplain mound · fired brick facing" else -.12),false,.0005)
   trace_motion(tick,"forward",lift_end,Vector3(0,0,-.22 if st==5 and own=="Native_Floodplain mound · fired brick facing" else -.12),body,forward)
   if forward and contact_stage(forward,body)!=st+1:print("ERROR forward sweep ",forward.get_collider().name);quit(5);return
   var down=body.move_and_collide(Vector3(0,-.152,0),false,.0005)
   if not down or not (contact_stage(down,body)==st or (contact_stage(down,body)==st+1 and not order.is_empty() and order.back()==st)):
    if omitted:print("BLOCK missing step variant=",variant," kit=",kit," pos=",body.position," steps=",steps," checks=",checks);quit(0);return
    print("ERROR step landing ",st," pos=",body.position," owner=",null if not down else down.get_collider().name);quit(5);return
   var rise=body.position.y-origin.y
   if rise<.02 or rise>.145:print("RISE REJECTION owner=",down.get_collider().name," point=",down.get_position()," normal=",down.get_normal()," previous=",origin," new=",body.position);
   if rise<.02 or rise>.145:print("ERROR rise ",rise," pos=",body.position);quit(5);return
   steps+=1;print("STEP ",steps," owner=",own," landing=",down.get_collider().name," rise=",rise," origin=",origin," end=",body.position)
  var diagnostic_before_settle=body.position
  var settle:KinematicCollision3D=null
  if ascending:
   settle=body.move_and_collide(Vector3(0,-.145,0),false,.0005)
  else:
   for part in range(15):
    var amount=.01 if part<14 else .005
    settle=body.move_and_collide(Vector3(0,-amount,0),false,.0005)
    if settle:
     print("SEGMENT tick=",tick," count=",part+1," last_down=",amount," budget=0.145")
     break
  if not settle or contact_stage(settle,body)<1:
   if omitted:print("BLOCK missing support variant=",variant," kit=",kit," pos=",body.position," steps=",steps," checks=",checks);quit(0);return
   diagnose_floor(settle,body,prev,diagnostic_before_settle,motion,tick,ascending)
   print("ERROR floor ",body.position," owner=",null if not settle else settle.get_collider().name);quit(6);return
  var st=contact_stage(settle,body);if order.is_empty() or order.back()!=st:order.append(st)
  var original_stage=stage(str(settle.get_collider().name));if original_stage>=1 and actual_order.back()!=original_stage:actual_order.append(original_stage)
  var p=body.position;var foot=p.y-.895;var h=body.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+.02,p.z),Vector3(p.x,foot-.32,p.z),1,[body.get_rid()]))
  if h.is_empty() or ray_stage(h,p,body.safe_margin)<1:
   if omitted:print("BLOCK missing center support variant=",variant," kit=",kit," pos=",p," checks=",checks);quit(0);return
   print("ERROR center support ",p);quit(7);return
  var gap=foot-h.position.y;max_gap=maxf(max_gap,gap)
  if gap<-.005 or gap>.285:print("ERROR gap ",gap," pos=",p);quit(7);return
  if gap>.005:edges+=1
  max_lateral=maxf(max_lateral,absf(p.x+3.45));if max_lateral>.006:print("ERROR lateral ",max_lateral);quit(8);return
  checks+=1
  if ascending:ascending_checks+=1
  else:descending_checks+=1
 print("ERROR timeout ",body.position," order=",order);quit(10)
