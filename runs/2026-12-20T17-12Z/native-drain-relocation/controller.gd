extends SceneTree
var body_by_name={}
var grate:MeshInstance3D
var selected:StaticBody3D
var base_pos:Vector3
var checks=0
var max_error=0.
var states=0
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func sync_physics():await physics_frame;await physics_frame
func cast(x:float,z:float):
 return grate.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,.3,z),Vector3(x,-.1,z),1))
func expect(x:float,z:float,name:String,y:float):
 var h=cast(x,z)
 if h.is_empty() or str(h.collider.name)!=("Native_"+name) or absf(h.position.y-y)>.00001:
  print("ERROR ray expected ",name," y=",y," at ",x," ",z," got=",h);return false
 max_error=maxf(max_error,absf(h.position.y-y));checks+=1;return true
func sample(stage:int):
 for i in range(18):
  var name="Lift-out street-drain grate"+("" if i==0 else "_%03d"%i)
  var y=.07
  if i==8:
   if stage==1:y=.17
   if stage>=2:name="Street drain bed";y=.025
  for z in [5.85,5.99,6.13]:
   if not expect(3.36+i*.166+.0215,z,name,y):return false
 for i in range(17):
  if not expect(3.36+i*.166+.1045,5.99,"Street drain bed",.025):return false
 for z in [6.85,6.99,7.13]:
  var name="Standalone street slice";var y=0.
  if stage==2 or stage==3:name="Lift-out street-drain grate_008";y=.17 if stage==2 else .046
  if not expect(4.7095,z,name,y):return false
 states+=1;return true
func run():
 var args=OS.get_cmdline_user_args();var kit=args[0]=="kit";var mode=args[1]
 var exterior=load("res://exterior.glb").instantiate();root.add_child(exterior)
 var meshes:Array[MeshInstance3D]=[];gather(exterior,meshes)
 if meshes.size()!=1335:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var inside=load("res://kit.glb").instantiate();root.add_child(inside);gather(inside,meshes)
 if meshes.size()!=(1410 if kit else 1335):print("ERROR kit count ",meshes.size());quit(2);return
 var other:MeshInstance3D
 for m in meshes:
  var shape=CollisionShape3D.new();shape.shape=m.mesh.create_trimesh_shape();shape.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(shape)
  if str(m.name)=="Lift-out street-drain grate_008":grate=m;selected=b
  if str(m.name)=="Lift-out street-drain grate_007":other=m
 if grate==null or other==null:print("ERROR named source owners");quit(3);return
 base_pos=grate.position
 await sync_physics()
 if not sample(0):quit(4);return
 if mode=="stale" or mode=="wrong":
  var old=selected.global_transform
  if mode=="stale":grate.position=base_pos+Vector3(0,.1,0);selected.global_transform=old
  else:other.position+=Vector3(0,.1,0)
  await sync_physics()
  var h=cast(4.7095,5.99)
  if h.is_empty() or h.collider!=selected or absf(h.position.y-.07)>.00001:print("ERROR negative not detected");quit(5);return
  print("BLOCK ",mode," selected still at old .07m native collision ",h.collider.name);quit(0);return
 for stage in [1,2,3,2,1,0]:
  var delta=Vector3(0,.1,0) if stage==1 else Vector3(0,.1,1) if stage==2 else Vector3(0,-.024,1) if stage==3 else Vector3.ZERO
  grate.position=base_pos+delta;await sync_physics()
  if not sample(stage):quit(6);return
 print("RELOCATION kit=",kit," states=",states," checks=",checks," max_error=",max_error," restore=",grate.position.distance_to(base_pos));quit(0)
