extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var kit=args[1]=="kit";var mode=args[2];var x=-1.4 if mode=="wide" else -.82
 var model=load("res://"+arm+".glb").instantiate();root.add_child(model);var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR exterior ",meshes.size());quit(1);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(265 if kit else 252):print("ERROR kit ",meshes.size());quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var capsule=CapsuleShape3D.new();capsule.radius=.23;capsule.height=1.79
 var body=CharacterBody3D.new();root.add_child(body);var c=CollisionShape3D.new();c.shape=capsule;body.add_child(c);body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var expected_floor="Native_Walkable upper uthan with earth aggregate";var negative=mode=="front" or mode=="inner"
 var start=Vector2(-1.4 if mode=="front" else -3.,5.8)
 var waypoints:Array[Vector2]=[]
 if negative:waypoints.append(Vector2(start.x,2.65))
 else:waypoints.assign([Vector2(-3.,4.35),Vector2(x,4.35),Vector2(x,2.65),Vector2(x,4.35),Vector2(-3.,4.35),start])
 body.position=Vector3(start.x,.896,start.y);var segment=0;var checks=0;var max_foot=0.;var max_lateral=0.;var total=0.;var expected_screen="Native_South front privacy screen" if mode=="front" else "Native_Inner offset privacy return"
 await physics_frame;await physics_frame
 for tick in range(1600):
  await physics_frame
  var old=body.position;var p=Vector2(old.x,old.z);var target=waypoints[segment];var delta=target-p;var v=delta*120.
  if v.length()>1.2:v=v.normalized()*1.2
  body.velocity=Vector3(v.x,-.6,v.y);body.move_and_slide();var pos=body.position;var foot=pos.y-.895;var hit=body.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()]))
  if hit.is_empty() or str(hit.collider.name)!=expected_floor or absf(foot)>.005:print("ERROR floor ",pos," ","" if hit.is_empty() else hit.collider.name);quit(3);return
  checks+=1;max_foot=maxf(max_foot,absf(foot));total+=Vector2(pos.x-old.x,pos.z-old.z).length()
  var prev=start if segment==0 else waypoints[segment-1];var nearest=Geometry2D.get_closest_point_to_segment(Vector2(pos.x,pos.z),prev,target);max_lateral=maxf(max_lateral,Vector2(pos.x,pos.z).distance_to(nearest))
  if max_lateral>.005:print("ERROR lateral ",max_lateral);quit(4);return
  for j in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(j);var nm=str(col.get_collider().name)
   if col.get_normal().y>.95 and nm==expected_floor:continue
   if negative and nm.begins_with(expected_screen) and pos.z>target.y+.23:print("BLOCK arm=",arm," kit=",kit," mode=",mode," owner=",nm," steps=",checks," pos=",pos," distance=",total);quit(0);return
   print("ERROR contact ",nm," ",pos);quit(5);return
  if Vector2(pos.x,pos.z).distance_to(target)<.001:
   if negative:print("ERROR negative reached destination");quit(6);return
   segment+=1
   if segment==waypoints.size():
    print("PASS arm=",arm," kit=",kit," mode=",mode," steps=",checks," waypoints=",segment," distance=",total," max_foot=",max_foot," max_lateral=",max_lateral," end=",pos);quit(0);return
 print("ERROR timeout ",body.position," segment=",segment);quit(7)
