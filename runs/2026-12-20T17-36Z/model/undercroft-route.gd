extends SceneTree
func gather(n:Node, meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 var mode=args[0];var kit=args[1]=="kit";var reverse=args[2]=="reverse"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=711:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var furniture=load("res://kit.glb").instantiate();root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(789 if kit else 711):print("ERROR kit count ",meshes.size());quit(2);return
 var omitted=0;var grade_rid=RID()
 for m in meshes:
  var name=str(m.name)
  if mode=="missing" and name.begins_with("Compact char grade"):omitted+=1;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(c)
  if name.begins_with("Compact char grade"):grade_rid=b.get_rid()
 if omitted!=(1 if mode=="missing" else 0):print("ERROR omitted ",omitted);quit(3);return
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var corners:Array[Vector2]=[Vector2(1,-.6),Vector2(13.5,-.6),Vector2(13.5,-5.2),Vector2(1,-5.2),Vector2(1,-.6)]
 if reverse:corners.reverse()
 if mode=="pier":corners=[Vector2(13.5 if reverse else 1,-3.1),Vector2(1 if reverse else 13.5,-3.1)]
 body.position=Vector3(corners[0].x,.896,corners[0].y)
 var leg=1;var checks=0;var max_foot=0.0;var max_lateral=0.0;var route_distance=0.0
 var prev=body.position;var stalled=0
 await physics_frame
 for tick in range(3800):
  await physics_frame
  var delta=corners[leg]-Vector2(body.position.x,body.position.z)
  var horizontal=delta.normalized()*minf(1.2,delta.length()*120.0)
  body.velocity=Vector3(horizontal.x,-.6,horizontal.y);body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  var ray=PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()])
  var hit=body.get_world_3d().direct_space_state.intersect_ray(ray)
  var owner="" if hit.is_empty() else str(hit.collider.name)
  if not owner.begins_with("Native_Compact char grade") or abs(foot)>.005:
   if mode=="missing" and owner=="" and checks==0:print("BLOCK missing ground initial support ",pos);quit(0);return
   print("ERROR floor ",owner," ",pos," tick=",tick);quit(4);return
  checks+=1;max_foot=maxf(max_foot,abs(foot))
  var a=corners[leg-1];var z=corners[leg];var lateral=absf(pos.z-a.y) if absf(z.x-a.x)>absf(z.y-a.y) else absf(pos.x-a.x)
  max_lateral=maxf(max_lateral,lateral)
  var progress=Vector2(pos.x-prev.x,pos.z-prev.z).length()
  route_distance+=progress;prev=pos
  if mode=="pier":
   if progress<.0001:stalled+=1
   else:stalled=0
   if stalled>=30:
    var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.collision_mask=1;q.exclude=[body.get_rid(),grade_rid];q.margin=.0005
    q.transform=Transform3D(Basis.IDENTITY,pos+Vector3(-.01 if reverse else .01,0,0))
    var overlaps=body.get_world_3d().direct_space_state.intersect_shape(q,16)
    var expected_suffix="007" if reverse else "004";var matched=0;var names:Array[String]=[]
    for h in overlaps:
     var n=str(h.collider.name);names.append(n)
     var expected=n.begins_with("Native_Grounded reinforced pier shoe") or n.begins_with("Native_Open undercroft rectangular pier") or n.begins_with("Native_Undercroft tide mark")
     if expected and n.ends_with(expected_suffix):matched+=1
    if matched>0 and matched==overlaps.size() and (pos.x>10.27 if reverse else pos.x<4.69):
     print("BLOCK pier sustained native stop reverse=",reverse," kit=",kit," owner=",names," checks=",checks," pos=",pos," stalled=",stalled," prospective_step_m=.01");quit(0);return
    print("ERROR sustained stop without expected shape intersection ",pos," names=",names);quit(9);return
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if col.get_normal().y>.95 and name.begins_with("Native_Compact char grade"):continue
   if mode=="pier":
    var expected_suffix="007" if reverse else "004"
    var expected_name=name.begins_with("Native_Grounded reinforced pier shoe") or name.begins_with("Native_Open undercroft rectangular pier") or name.begins_with("Native_Undercroft tide mark")
    if expected_name and name.ends_with(expected_suffix):
     print("BLOCK pier reverse=",reverse," kit=",kit," owner=",name," checks=",checks," pos=",pos);quit(0);return
   print("ERROR contact ",name," ",pos," ",col.get_normal());quit(5);return
  if max_lateral>.005:print("ERROR lateral ",max_lateral);quit(6);return
  if Vector2(pos.x,pos.z).distance_to(corners[leg])<.001:
   print("CORNER ",leg," tick=",tick," pos=",pos)
   leg+=1
   if leg>=corners.size():
    if mode!="full" or absf(route_distance-34.2)>.03:print("ERROR negative crossed or distance ",route_distance);quit(7);return
    print("CIRCUIT reverse=",reverse," kit=",kit," checks=",checks," distance=",route_distance," max_foot=",max_foot," max_lateral=",max_lateral," end=",pos);quit(0);return
 print("ERROR timeout final=",body.position," checks=",checks);quit(8)
