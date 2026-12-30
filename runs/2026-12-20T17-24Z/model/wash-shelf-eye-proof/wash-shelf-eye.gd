extends SceneTree
const FLOOR="Native_Former cool room floor"
const SHELF="Native_Cool room optional wash shelf"
const PIER="Native_Wash shelf grounded pier"
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(world:World3D,p:Vector3,q:Vector3,mask:int,body:CharacterBody3D)->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,mask,[body.get_rid()]))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func expect(world:World3D,p:Vector3,q:Vector3,mask:int,body:CharacterBody3D,want:String,height:float=INF)->bool:
 var h=ray(world,p,q,mask,body)
 if owner(h)!=want or (height!=INF and (h.is_empty() or absf(h.position.y-height)>.000005)):
  print("ERROR ray ",p," ",q," actual=",owner(h)," want=",want);return false
 return true
func eye_focus(world:World3D,body:CharacterBody3D,pos:Vector3,mode:String,shelf:bool)->bool:
 var checked=0;var hits=0;var clears=0;var top_count=0;var front_count=0;var max_error=0.;var min_range=INF;var max_range=0.
 var points:Array[Vector3]=[]
 for x in [9.025,9.30,9.95,10.60,10.86]:
  for z in [-4.58,-4.64,-4.735,-4.83,-4.89]:points.append(Vector3(x,.87,z))
  for y in [.80,.825,.85]:points.append(Vector3(x,y,-4.53))
 if points.size()!=40:print("ERROR eye target count");return false
 for height in [1.50,1.62,1.70]:
  var eye=Vector3(pos.x,pos.y-.895+height,pos.z)
  for j in range(points.size()):
   var p=points[j];var offset=p-eye;var distance=offset.length()
   min_range=minf(min_range,distance);max_range=maxf(max_range,distance)
   var h=ray(world,eye,p+offset.normalized()*.03,1,body)
   if shelf:
    if owner(h)!=SHELF:
     print("ERROR eye first-hit ",mode," height=",height," target=",p," owner=",owner(h));return false
    var residual=Vector3(h.position).distance_to(p)
    if residual>.00003:
     print("ERROR eye target residual ",mode," target=",p," hit=",h.position," residual=",residual);return false
    max_error=maxf(max_error,residual);hits+=1
   else:
    if not h.is_empty():
     print("ERROR eye absent target ",mode," height=",height," target=",p," owner=",owner(h));return false
    clears+=1
   if j%8<5:top_count+=1
   else:front_count+=1
   checked+=1
 if checked!=120 or top_count!=75 or front_count!=45 or hits!=(120 if shelf else 0) or clears!=(0 if shelf else 120) or min_range<.97 or max_range>1.63:
  print("ERROR eye count/range ",checked," ",top_count," ",front_count," ",hits," ",clears," ",min_range," ",max_range);return false
 print("EYE mode=",mode," checked=",checked," top=",top_count," front=",front_count," shelf_hits=",hits," clear=",clears," min_range=",min_range," max_range=",max_range," max_target_error=",max_error)
 return true
func run():
 var mode=OS.get_cmdline_user_args()[0];var kit=mode!="core";var shelf=kit and mode!="omit_shelf";var piers=kit and mode!="omit_piers"
 var model=load("res://exterior.glb").instantiate();root.add_child(model);var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=524:print("ERROR exterior count");quit(2);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(534 if kit else 524):print("ERROR kit count");quit(2);return
 var omitted=0
 for m in meshes:
  var name="Native_"+str(m.name)
  if name==SHELF and not shelf or name.begins_with(PIER) and not piers:omitted+=1;continue
  var b=StaticBody3D.new();b.name=name;m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if name==FLOOR:b.collision_layer=9
  elif name==SHELF:b.collision_layer=5
  elif name.begins_with(PIER):b.collision_layer=3
 if omitted!=(1 if mode=="omit_shelf" else 2 if mode=="omit_piers" else 0):print("ERROR omitted ",omitted);quit(2);return
 var body=CharacterBody3D.new();root.add_child(body);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var c=CollisionShape3D.new();c.shape=cap;body.add_child(c);body.collision_layer=16;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 body.position=Vector3(9.95,1.096,-3.8);var target=-4.05;var leg=0;var checks=0;var path=0.0;var hcount=0;var attachments=0;var maxgap=0.0
 await physics_frame
 for tick in range(100):
  await physics_frame
  var p=body.position;var dz=target-p.z;body.velocity=Vector3(0,-.6,clampf(dz*120,-1.2,1.2));body.move_and_slide();var pos=body.position;var foot=pos.y-.895;var world=body.get_world_3d()
  var h=ray(world,Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,body)
  if owner(h)!=FLOOR or absf(h.position.y-.20)>.000005 or absf(foot-.20)>.005 or not body.is_on_floor():print("ERROR floor ",owner(h)," pos=",pos);quit(3);return
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i)
   if str(col.get_collider().name)!=FLOOR or col.get_normal().y<.95:print("ERROR contact ",col.get_collider().name);quit(4);return
  path+=absf(pos.z-p.z);checks+=1;maxgap=maxf(maxgap,absf(foot-.20))
  if absf(pos.z-target)<.001:
   if leg==0:
    for x in [9.45,9.95,10.40]:
     for y in [.72,.82,.92]:
      var from=Vector3(x,y,-4.10);var to=Vector3(x,y,-5.0);var want=SHELF if shelf and y==.82 else ""
      if not expect(world,from,to,1,body,want) or not expect(world,to,from,1,body,want):quit(5);return
      hcount+=2
    if not expect(world,Vector3(9.95,.4,-4.1),Vector3(9.95,.4,-5.0),1,body,""):quit(5);return
    hcount+=1
    for i in range(2):
     var x=9.02 if i==0 else 10.78;var pier=PIER if i==0 else PIER+"_001";var want=pier if piers else ""
     if not expect(world,Vector3(x,.4,-4.1),Vector3(x,.4,-5.0),1,body,want) or not expect(world,Vector3(x,.4,-5.0),Vector3(x,.4,-4.1),1,body,want):quit(6);return
     hcount+=2
     for dx in [-.06,0,.06]:
      for z in [-4.815,-4.735,-4.655]:
       var xx=x+dx
       if not expect(world,Vector3(xx,.25,z),Vector3(xx,.19,z),8,body,FLOOR,.20):quit(7);return
       if not expect(world,Vector3(xx,.75,z),Vector3(xx,.80,z),4,body,SHELF if shelf else "",.78 if shelf else INF):quit(7);return
       if not expect(world,Vector3(xx,.81,z),Vector3(xx,.70,z),2,body,want,.78 if piers else INF) or not expect(world,Vector3(xx,.18,z),Vector3(xx,.30,z),2,body,want,.20 if piers else INF):quit(7);return
       attachments+=4
    if not eye_focus(world,body,pos,mode,shelf):quit(10);return
    print("STANCE mode=",mode," body=",pos," horizontal_checks=",hcount," attachment_samples=",attachments);leg=1;target=-3.8
   else:
    if absf(path-.5)>.005 or hcount!=23 or attachments!=72:print("ERROR path or count ",path);quit(8);return
    print("PASS mode=",mode," support_checks=",checks," path_m=",path," max_foot=",maxgap," horizontal=",hcount," attachment=",attachments," omitted=",omitted);quit(0);return
 print("ERROR timeout");quit(9)
