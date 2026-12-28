extends SceneTree
var body: CharacterBody3D
var owners: Array[String] = []
var checks=0
var moved=0
func gather(n:Node, meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D: meshes.append(n)
 for c in n.get_children(): gather(c,meshes)
func fail(why:String):
 print("FAIL ",why," at ",body.position if is_instance_valid(body) else Vector3.ZERO)
 quit(2)
func _initialize(): call_deferred("run")
func ray_at(p:Vector3,top:float,depth:float):
 var q=PhysicsRayQueryParameters3D.create(Vector3(p.x,top,p.z),Vector3(p.x,top-depth,p.z),1,[body.get_rid()])
 return body.get_world_3d().direct_space_state.intersect_ray(q)
func supported(expected:String,y:float) -> bool:
 var p=body.position
 var hit=ray_at(p,y+0.04,0.08)
 if hit.is_empty(): return false
 if not str(hit.collider.name).begins_with("Native_"+expected+" "): return false
 if abs(hit.position.y-y)>0.002 or abs(p.y-0.895-y)>0.006:return false
 checks+=1
 return true
func move_checked(delta:Vector3) -> bool:
 var p=body.position
 var hit=body.move_and_collide(delta,false,0.0005,true)
 moved+=1
 if hit!=null:
  if hit.get_normal().y>0.95 and abs(delta.y)<0.000001 and (body.position-p-delta).length()<0.002:return true
  print("COLLISION ",hit.get_collider().name," normal=",hit.get_normal()," delta=",delta," travel=",body.position-p)
  return false
 return (body.position-p-delta).length()<0.002
func go(a:Vector3,b:Vector3,mode:String) -> bool:
 var dy=b.y-a.y
 if dy>0 and mode!="flat":
  if not move_checked(Vector3(0,dy+0.004,0)):return false
 var delta=b.z-body.position.z
 while abs(delta)>0.006:
  await physics_frame
  if not move_checked(Vector3(0,0,clamp(delta,-0.012,0.012))):return false
  delta=b.z-body.position.z
 if not move_checked(Vector3(0,0,delta)):return false
 var gap=body.position.y-0.895-b.y
 if gap>0.001:
  var hit=body.move_and_collide(Vector3(0,-gap-0.003,0),false,0.0005,true);moved+=1
  if hit==null:return false
  if hit.get_normal().y<0.95:return false
 return true
func run():
 var mode=OS.get_cmdline_user_args()[0]
 var model=load("res://"+OS.get_cmdline_user_args()[-1]+".glb").instantiate(); root.add_child(model)
 var meshes:Array[MeshInstance3D]=[]; gather(model,meshes)
 if meshes.size()!=609:fail("mesh count "+str(meshes.size()));return
 var omitted=0
 for m in meshes:
  var name=str(m.name)
  if mode=="missing" and name.begins_with("314 up front tread"):
   omitted+=1;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name
  m.add_child(b);b.add_child(c)
 if omitted!=(1 if mode=="missing" else 0): fail("omitted count");return
 var cap=CapsuleShape3D.new();cap.radius=0.23;cap.height=1.79
 var cs=CollisionShape3D.new();cs.shape=cap
 body=CharacterBody3D.new();body.collision_layer=2;body.collision_mask=1
 root.add_child(body);body.add_child(cs)
 var pts:Array[Vector3]=[Vector3(14.21,1.71,10.36)]
 owners.append("292")
 for i in range(9):
  pts.append(Vector3(14.21,1.88+i*0.17,9.58-i*0.28));owners.append(str(298+i*4))
 pts.append(Vector3(14.21,3.24,6.36));owners.append("341")
 body.position=pts[0]+Vector3(0,0.896,0)
 await physics_frame;await physics_frame
 if not supported(owners[0],pts[0].y):fail("initial support");return
 for pass_index in range(2):
  for j in range(1,pts.size()):
   var i=j if pass_index==0 else pts.size()-1-j
   var past=i-1 if pass_index==0 else i+1
   var ok=await go(pts[past],pts[i],mode)
   if not ok or not supported(owners[i],pts[i].y):
    print("BLOCK mode=",mode," target=",owners[i]," pass=",pass_index," support_checks=",checks," moves=",moved)
    if mode=="flat" and i==1 and pass_index==0:quit(0);return
    if mode=="missing" and i==5 and pass_index==0:quit(0);return
    fail("unexpected stop");return
   print("SUPPORT ",owners[i]," pass=",pass_index," position=",body.position)
 if mode!="full":fail("negative control crossed");return
 print("ROUNDTRIP core only checks=",checks," moves=",moved," end=",body.position)
 quit(0)
