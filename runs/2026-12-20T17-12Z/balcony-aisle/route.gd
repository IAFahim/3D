extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func nodes(n:Node,name:String)->Node3D:
 if n is Node3D and str(n.name).begins_with(name) and str(n.name).ends_with("pivot"):return n
 for c in n.get_children():
  var result=nodes(c,name)
  if result!=null:return result
 return null
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var floor=int(args[1]);var closed=args[2]=="closed"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=1335:print("ERROR exterior count ",meshes.size());quit(2);return
 var pivot=nodes(model,"Balcony "+str(floor)+" privacy and rain door")
 if pivot==null:print("ERROR pivot missing");quit(2);return
 var expected_y=3.349 if floor==1 else 6.469
 if not pivot.global_position.is_equal_approx(Vector3(-3.458,expected_y,6.369)):print("ERROR pivot ",pivot.global_position);quit(2);return
 if not closed:pivot.global_basis=Basis(Vector3.UP,deg_to_rad(88.0))
 var kit=load("res://"+arm+".glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=1416:print("ERROR combined mesh count ",meshes.size());quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.28;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var y=3.352 if floor==1 else 6.472
 var points:Array[Vector2]=[Vector2(-1.10,1.4),Vector2(-1.10,5.05),Vector2(-3.97,5.05),Vector2(-3.97,6.96),Vector2(-3.97,5.05),Vector2(-1.10,5.05),Vector2(-1.10,1.4)]
 body.position=Vector3(points[0].x,y+.896,points[0].y)
 var leg=1;var checks=0;var max_foot=0.0;var path=0.0;var owners:Array[String]=[];var prev=body.position
 await physics_frame
 for tick in range(1900):
  await physics_frame
  var dl=points[leg]-Vector2(body.position.x,body.position.z)
  var dir=dl.normalized()*minf(1.2,dl.length()*120.0)
  body.velocity=Vector3(dir.x,-.6,dir.y);body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895;var space=body.get_world_3d().direct_space_state
  var h=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.04,pos.z),Vector3(pos.x,foot-.05,pos.z),1,[body.get_rid()]))
  var n="" if h.is_empty() else str(h.collider.name)
  var allowed=n.begins_with("Native_Lounge parquet finish") or n.begins_with("Native_Apartment bearing slab "+str(floor)) or n.begins_with("Native_Inset balcony deck")
  if not allowed or absf(h.position.y-y)>.0135 or absf(foot-h.position.y)>.0135 or not body.is_on_floor():print("ERROR floor ",n," ",pos," tick=",tick," onfloor=",body.is_on_floor());quit(3);return
  max_foot=maxf(max_foot,absf(foot-h.position.y));checks+=1
  if owners.is_empty() or owners.back()!=n:owners.append(n)
  path+=Vector2(pos.x-prev.x,pos.z-prev.z).length();prev=pos
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if col.get_normal().y>.9 and (name.begins_with("Native_Lounge parquet finish") or name.begins_with("Native_Apartment bearing slab "+str(floor)) or name.begins_with("Native_Inset balcony deck")):continue
   if arm=="original" and (name.begins_with("Native_Deep lounge seat") or name.begins_with("Native_Lounge arm") or name.begins_with("Native_Low lounge table") or name.begins_with("Native_Table wood foot") or name.begins_with("Native_Loose jute rug")):
    print("BLOCK actual original furniture ",name," floor=",floor," pos=",pos," checks=",checks);quit(0);return
   if closed and name.begins_with("Native_Balcony "+str(floor)+" privacy and rain door"):
    print("BLOCK actual closed door ",name," floor=",floor," pos=",pos," checks=",checks);quit(0);return
   print("ERROR unexpected contact ",name," normal=",col.get_normal()," pos=",pos);quit(4);return
  if Vector2(pos.x,pos.z).distance_to(points[leg])<.001:
   leg+=1
   if leg>=points.size():
    if arm!="candidate" or closed:print("ERROR negative crossed");quit(5);return
    if absf(path-16.86)>.03:print("ERROR distance ",path);quit(6);return
    print("PASS roundtrip floor=",floor," samples=",checks," path=",path," max_foot=",max_foot," end=",pos," owners=",owners);quit(0);return
 print("ERROR timeout ",body.position," leg=",leg);quit(7)
