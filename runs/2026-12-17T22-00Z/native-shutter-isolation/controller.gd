extends SceneTree
const NAMES=["Front_Shutter_1_Left","Front_Shutter_1_Right","Front_Shutter_2_Left","Front_Shutter_2_Right","Right_Shutter_Left","Right_Shutter_Right"]
const ANGLES=[-103.,103.,-103.,103.,-103.,103.]
const HEIGHTS=[1.16,1.46,1.78]
const FRONT_X=[-2.01,-1.53,1.53,2.01]
const RIGHT_Z=[.185,-.325]
var leaves=[]
var bodies=[]
var baseline=[]
var checks=0
var hits=0
var clears=0
var max_error=0.
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func make_instance(j:int):
 var m=load("res://atchala.glb").instantiate();root.add_child(m);m.position.x=j*20.
 var meshes:Array[MeshInstance3D]=[];gather(m,meshes)
 if meshes.size()!=26:return false
 var l=[];var b=[]
 for k in range(6):l.append(null);b.append(null)
 for mesh in meshes:
  var shape=CollisionShape3D.new();shape.shape=mesh.mesh.create_trimesh_shape();shape.shape.backface_collision=true
  var collider=StaticBody3D.new();collider.name="Native_"+str(mesh.name);mesh.add_child(collider);collider.add_child(shape)
  var i=NAMES.find(str(mesh.name))
  if i>=0:l[i]=mesh;b[i]=collider
 if l.has(null):return false
 leaves.append(l);bodies.append(b);return true
func ray(j:int,k:int,y:float):
 var a:Vector3;var b:Vector3
 if k<4:
  a=Vector3(j*20+FRONT_X[k],y,3.10);b=Vector3(j*20+FRONT_X[k],y,1.60)
 else:
  a=Vector3(j*20+4.15,y,RIGHT_Z[k-4]);b=Vector3(j*20+2.70,y,RIGHT_Z[k-4])
 return leaves[j][k].get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,1))
func sample(open_masks:Array,record=false):
 for j in range(2):
  for k in range(6):
   for h in range(3):
    var result=ray(j,k,HEIGHTS[h]);var open=(int(open_masks[j])&(1<<k))!=0
    checks+=1
    if open:
     if not result.is_empty():print("ERROR expected clear ",j," ",k," ",h," ",result.collider.name);return false
     clears+=1
    else:
     if result.is_empty() or result.collider!=bodies[j][k]:print("ERROR expected owner ",j," ",k," ",h," ",result);return false
     hits+=1
     if record:baseline.append(result.position)
     else:
      var err=result.position.distance_to(baseline[j*18+k*3+h]);max_error=maxf(max_error,err)
      if err>.000001:print("ERROR stale other owner hit ",j," ",k," ",h," ",err);return false
 return true
func set_mask(j:int,mask:int):
 for k in range(6):leaves[j][k].rotation.y=deg_to_rad(ANGLES[k] if (mask&(1<<k))!=0 else 0.)
func sync_physics():
 await physics_frame
 await physics_frame
func run():
 var mode=OS.get_cmdline_user_args()[0]
 if not make_instance(0) or not make_instance(1):print("ERROR source owners");quit(2);return
 await sync_physics()
 if not sample([0,0],true):quit(3);return
 if mode=="stale" or mode=="wrong":
  var old=bodies[0][0].global_transform
  set_mask(0,1 if mode=="stale" else 2)
  if mode=="stale":bodies[0][0].global_transform=old
  await sync_physics()
  var selected=ray(0,0,1.46);var other=ray(0,1,1.46)
  if selected.is_empty() or selected.collider!=bodies[0][0]:print("ERROR negative not detected");quit(4);return
  if mode=="wrong" and not other.is_empty():print("ERROR wrong leaf not open");quit(5);return
  if mode=="stale" and leaves[0][0].rotation.y==0.:print("ERROR no visual change");quit(6);return
  print("BLOCK ",mode," selected still hits ",selected.collider.name," other_clear=",other.is_empty()," baseline=",checks);quit(0);return
 for j in range(2):
  for k in range(6):
   set_mask(j,1<<k);await sync_physics()
   if not sample([1<<k,0] if j==0 else [0,1<<k]):quit(7);return
   set_mask(j,0);await sync_physics()
   if not sample([0,0]):quit(8);return
  set_mask(j,63);await sync_physics()
  if not sample([63,0] if j==0 else [0,63]):quit(9);return
  set_mask(j,0);await sync_physics()
  if not sample([0,0]):quit(10);return
 print("ISOLATION states=29 checks=",checks," hits=",hits," clears=",clears," max_hit_error=",max_error);quit(0)
