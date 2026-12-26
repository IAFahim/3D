extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 var mode=args[0];var lane=float(args[1]);var kit=args[2]=="kit"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=524:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var furniture=load("res://kit.glb").instantiate();root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(534 if kit else 524):print("ERROR kit count");quit(2);return
 var omitted=0
 for m in meshes:
  var name=str(m.name)
  if mode=="missing" and name.begins_with("Former cool room floor"):omitted+=1;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(c)
 if omitted!=(1 if mode=="missing" else 0):print("ERROR omitted count ",omitted);quit(3);return
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var shape=CollisionShape3D.new();shape.shape=cap
 var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
 body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 body.position=Vector3(6.16 if mode=="edge" else 5.8,1.096,lane)
 var first=0;var second=0;var dome=0;var order:Array[int]=[];var checks=0;var max_foot=0.0;var max_z=0.0;var leg=0;var dir=1.0
 await physics_frame
 for tick in range(1900):
  await physics_frame
  body.velocity=Vector3(dir*1.2,-.6,0);body.move_and_slide()
  var pos=body.position;var foot=pos.y-.895
  max_foot=max(max_foot,abs(foot-.20));max_z=max(max_z,abs(pos.z-lane))
  var ray=PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()])
  var hit=body.get_world_3d().direct_space_state.intersect_ray(ray)
  var owner="" if hit.is_empty() else str(hit.collider.name)
  var is_dome=owner.begins_with("Native_Dome bath bearing brick floor")
  var is_first=owner.begins_with("Native_Former cool room floor")
  var is_second=owner.begins_with("Native_Service courtyard east paving")
  if not (is_dome or is_first or is_second) or abs(foot-.20)>.005:
   if mode=="missing" and pos.x>=6.84 and checks>0:
    print("BLOCK missing cool-floor lane=",lane," kit=",kit," tick=",tick," pos=",pos," prior_support=",checks," ray=",owner);quit(0);return
   print("ERROR floor ",owner," ",pos," tick=",tick);quit(4);return
  checks+=1
  var state=0 if is_dome else 1 if is_first else 2
  if order.is_empty() or order.back()!=state:order.append(state)
  if is_dome:dome+=1
  if is_first:first+=1
  if is_second:second+=1
  for i in range(body.get_slide_collision_count()):
   var col=body.get_slide_collision(i);var name=str(col.get_collider().name)
   if col.get_normal().y>.95 and (name.begins_with("Native_Dome bath bearing brick floor") or name.begins_with("Native_Former cool room floor") or name.begins_with("Native_Service courtyard east paving")):continue
   if mode=="edge" and name.begins_with("Native_East connecting arched bay") and "jamb" in name and pos.x<6.515:
    print("BLOCK jamb lane=",lane," kit=",kit," tick=",tick," pos=",pos," owner=",name," support=",checks);quit(0);return
   print("ERROR unexpected contact ",name," at ",pos," normal=",col.get_normal());quit(5);return
  if max_z>.005:print("ERROR lateral ",max_z);quit(6);return
  if leg==0 and pos.x>=13.9:
   if mode!="full" or first==0 or second==0 or dome==0:print("ERROR crossed negative or missing floor ownership");quit(7);return
   print("TURN ",pos," tick=",tick);leg=1;dir=-1.0
  elif leg==1 and pos.x<=5.81:
   if order!=[0,1,2,1,0]:print("ERROR owner order ",order);quit(9);return
   print("ROUNDTRIP order=",order," dome=",dome," lane=",lane," kit=",kit," ticks=",tick+1," checks=",checks," cool=",first," paving=",second," max_foot=",max_foot," max_z=",max_z," end=",pos);quit(0);return
 print("ERROR not completed");quit(8)
