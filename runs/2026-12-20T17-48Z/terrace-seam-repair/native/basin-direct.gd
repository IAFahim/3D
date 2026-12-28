extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 var kit=args[0]=="kit";var east=args[1]=="east";var variant=args[2];var expected_count=780
 var lane=18.495 if east else 16.23
 var own_x=18.6 if east else 16.4
 var other_x=16.4 if east else 18.6
 var model=load_glb(variant+".glb");root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=expected_count:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var furniture=load_glb("kit.glb");root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=((expected_count+130) if kit else expected_count):print("ERROR kit count ",meshes.size());quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 body.position=Vector3(lane,1.076,1.4)
 var checks=0;var max_foot=0.0;var max_x=0.0;var leg=0;var target=-1.75
 await physics_frame
 for tick in range(700):
  await physics_frame
  var zdelta=target-body.position.z
  body.velocity=Vector3(0,-.6,clampf(zdelta*120.0,-1.2,1.2));body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  var space=body.get_world_3d().direct_space_state
  var ray=PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()])
  var hit=space.intersect_ray(ray);var owner="" if hit.is_empty() else str(hit.collider.name)
  max_foot=maxf(max_foot,absf(foot-.18));max_x=maxf(max_x,absf(pos.x-lane))
  if not owner.begins_with("Native_Raised continuous pedestrian concourse") or absf(foot-.18)>.005:
   print("ERROR floor ",owner," ",pos," tick=",tick);quit(4);return
  checks+=1
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if col.get_normal().y>.95 and name.begins_with("Native_Raised continuous pedestrian concourse"):continue
   print("ERROR unexpected contact ",name," ",pos);quit(5);return
  if max_x>.005:print("ERROR lateral ",max_x);quit(6);return
  if absf(pos.z-target)<.001:
   if leg==0:
    var eye=Vector3(pos.x,1.45,pos.z)
    var own=space.intersect_ray(PhysicsRayQueryParameters3D.create(eye,Vector3(own_x,1.03,-2.35),1,[body.get_rid()]))
    var cross=space.intersect_ray(PhysicsRayQueryParameters3D.create(eye,Vector3(other_x,1.03,-2.35),1,[body.get_rid()]))
    var own_name="" if own.is_empty() else str(own.collider.name)
    var cross_name="" if cross.is_empty() else str(cross.collider.name)
    var expected="Native_Separate service ceramic basin_001" if east else "Native_Separate service ceramic basin"
    if own_name!=(expected if kit else "") or not cross_name.begins_with("Native_Service pod solid partition") or not cross_name.ends_with("001"):
     print("ERROR ray own=",own_name," cross=",cross_name," stance=",pos);quit(7);return
    print("STANCE east=",east," kit=",kit," pos=",pos," own=",own_name," own_point=",null if own.is_empty() else own.position," cross=",cross_name," cross_point=",cross.position)
    leg=1;target=1.4
   else:
    print("ROUNDTRIP east=",east," kit=",kit," checks=",checks," max_foot=",max_foot," max_lateral=",max_x," end=",pos);quit(0);return
 print("ERROR timeout");quit(8)

func load_glb(path:String):
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 var err=doc.append_from_file("res://"+path,state)
 if err!=OK: print("ERROR GLTFDocument load ",err);quit(99);return null
 return doc.generate_scene(state)
