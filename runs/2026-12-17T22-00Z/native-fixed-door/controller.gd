extends SceneTree

func gather(n:Node, meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():
 call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 var angle=float(args[0]);var lane=float(args[1]);var expected_open=angle==-103.0
 var model=load("res://atchala.glb").instantiate()
 root.add_child(model)
 var meshes:Array[MeshInstance3D]=[]
 gather(model,meshes)
 var floor_count=0;var door_count=0
 for m in meshes:
  var name=str(m.name)
  if name.begins_with("Entrance_Hinge_Right"):
   m.rotation.y=deg_to_rad(angle);door_count+=1
  if name.begins_with("Plinth brick and walking deck"):floor_count+=1
  var shape=m.mesh.create_trimesh_shape()
  shape.backface_collision=true
  var c=CollisionShape3D.new()
  c.shape=shape
  var b=StaticBody3D.new()
  b.name="Native_"+name
  m.add_child(b);b.add_child(c)
 if meshes.size()!=26||door_count!=1||floor_count!=1:
  print("ERROR source ",meshes.size()," ",door_count," ",floor_count);quit(2);return
 var capsule=CapsuleShape3D.new()
 capsule.radius=0.23;capsule.height=1.79
 var shape=CollisionShape3D.new();shape.shape=capsule
 var body=CharacterBody3D.new()
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=0.025;body.safe_margin=0.0005
 root.add_child(body);body.add_child(shape)
 body.position=Vector3(lane,0.12+0.895+0.001,3.10)
 var max_x=0.0;var max_foot=0.0;var floor_checks=0;var contacts=[]
 await physics_frame
 var leg=0
 var dir=-1.0
 for tick in range(700):
  await physics_frame
  body.velocity=Vector3(0,-0.6,dir*1.2)
  body.move_and_slide()
  var p=body.global_position
  var foot=p.y-0.895
  max_x=max(max_x,abs(p.x-lane));max_foot=max(max_foot,abs(foot-0.12))
  var ray=PhysicsRayQueryParameters3D.create(Vector3(p.x,foot+0.03,p.z),Vector3(p.x,foot-0.04,p.z),1,[body.get_rid()])
  var hit=body.get_world_3d().direct_space_state.intersect_ray(ray)
  if hit.is_empty()||!str(hit.collider.name).begins_with("Native_Plinth brick and walking deck")||abs(foot-0.12)>0.005:
   print("ERROR floor tick ",tick," ",p," ",hit);quit(3);return
  floor_checks+=1
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if !name.begins_with("Native_Plinth brick and walking deck"):
    contacts.append(name)
    if !expected_open&&name.begins_with("Native_Entrance_Hinge_Right"):
     if p.z<=0.82:print("ERROR target crossed");quit(4);return
     print("BLOCK angle=",angle," lane=",lane," tick=",tick," pos=",p," owner=",name," supports=",floor_checks)
     quit(0);return
    else:
     print("ERROR unexpected obstacle ",name," ",p);quit(5);return
  if expected_open&&max_x>0.005:
   print("ERROR lateral drift ",max_x);quit(6);return
  if leg==0&&p.z<=0.81:
   if !expected_open:print("ERROR blocked state reached target ",p);quit(7);return
   leg=1;dir=1.0
   print("ENTRY ",p," tick=",tick)
  elif leg==1&&p.z>=3.09:
   print("ROUNDTRIP angle=",angle," lane=",lane," end=",p," ticks=",tick+1," floor_checks=",floor_checks," max_x=",max_x," max_foot=",max_foot)
   quit(0);return
 print("ERROR exhausted without verified result")
 quit(8)
