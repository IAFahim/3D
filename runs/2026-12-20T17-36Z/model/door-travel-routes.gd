extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var use_kit=args[1]=="kit";var room=int(args[2]);var angle=float(args[3])
 var model=load("res://"+arm+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=711:print("ERROR exterior count");quit(1);return
 if use_kit:
  var kit=load("res://kit.glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(789 if use_kit else 711):print("ERROR kit count");quit(2);return
 var door_count=0;var prefix="Room "+str(room)+" main opening operable leaf"
 for m in meshes:
  var name=str(m.name)
  if name.begins_with(prefix):m.rotation.y=deg_to_rad(angle);door_count+=1
  var shape=CollisionShape3D.new();shape.shape=m.mesh.create_trimesh_shape();shape.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(shape)
 if door_count!=1:print("ERROR selected door count");quit(3);return
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var c=CollisionShape3D.new();c.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(c);body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var x=1.1375+5*(room-1);body.position=Vector3(x,2.76+.896,.9)
 var checks=0;var max_foot=0.0;var max_x=0.0;var leg=0;var dir=-1.0
 await physics_frame
 for tick in range(450):
  await physics_frame
  body.velocity=Vector3(0,-.6,dir*1.2);body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  max_foot=max(max_foot,abs(foot-2.76));max_x=max(max_x,abs(pos.x-x))
  var ray=PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()])
  var hit=body.get_world_3d().direct_space_state.intersect_ray(ray)
  if hit.is_empty() or not str(hit.collider.name).begins_with("Native_Continuous classroom and gallery structural deck") or abs(foot-2.76)>.005:
   print("ERROR floor ",pos," ",hit);quit(4);return
  checks+=1
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var owner=str(col.get_collider().name)
   if col.get_normal().y>.95 and owner.begins_with("Native_Continuous classroom and gallery structural deck"):continue
   if angle==0 and owner.begins_with("Native_"+prefix) and pos.z>-.1:
    print("BLOCK arm=",arm," kit=",use_kit," room=",room," pos=",pos," owner=",owner," checks=",checks);quit(0);return
   print("ERROR contact ",owner," ",pos);quit(5);return
  if max_x>.005:print("ERROR lateral ",max_x);quit(6);return
  if leg==0 and pos.z<=-1.0:
   if angle==0:print("ERROR closed crossed");quit(7);return
   leg=1;dir=1.0
  elif leg==1 and pos.z>=.89:
   print("ROUNDTRIP arm=",arm," kit=",use_kit," room=",room," angle=",angle," checks=",checks," foot=",max_foot," max_x=",max_x," end=",pos);quit(0);return
 print("ERROR timeout");quit(8)
