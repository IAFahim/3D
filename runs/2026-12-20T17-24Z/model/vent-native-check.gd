extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D: meshes.append(n)
 for c in n.get_children(): gather(c,meshes)
func _initialize(): call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 var omit=args[0]=="omit";var kit=args[1]=="kit"
 var model=load("res://exterior.glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=524:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(534 if kit else 524):print("ERROR kit count");quit(2);return
 var omitted=0
 for m in meshes:
  var name=str(m.name)
  if name.begins_with("West vent fixed iron grille") and omit:omitted+=1;continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(c)
 if omitted!=(5 if omit else 0):print("ERROR omitted count ",omitted);quit(3);return
 await physics_frame
 await physics_frame
 var space=model.get_world_3d().direct_space_state
 var rays=[]
 var bars=[-2.29,-2.46,-2.63,-2.8,-2.97]
 var gaps=[-2.235,-2.375,-2.545,-2.715,-2.885,-3.025]
 for y in [1.95,2.23,2.52]:
  for i in range(5):rays.append([y,bars[i],"bar",i])
  for z in gaps:rays.append([y,z,"clear",-1])
 for p in [[1.65,-2.63,2],[2.83,-2.63,3],[2.23,-2.08,0],[2.23,-3.18,1]]:rays.append([p[0],p[1],"wall",p[2]])
 var totals={"bar":0,"wall":0,"clear":0}
 for dir in [1,-1]:
  for r in rays:
   var result=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(dir*.6,r[0],r[1]),Vector3(-dir*.6,r[0],r[1]),1))
   var expect="clear" if omit and r[2]=="bar" else r[2]
   if expect=="clear":
    if not result.is_empty():print("ERROR clear ",r," ",result.collider.name," ",result.position);quit(4);return
   else:
    if result.is_empty():print("ERROR absent hit ",r);quit(5);return
    var nm=str(result.collider.name)
    var prefix="Native_West vent fixed iron grille" if expect=="bar" else "Native_West vent shell"
    var suffix="" if r[3]==0 else ("%03d" % r[3]);var exact=nm==prefix if suffix=="" else (nm.begins_with(prefix) and nm.ends_with(suffix))
    var want=dir*(.017 if expect=="bar" else .16)
    if not exact or abs(result.position.x-want)>.001:print("ERROR hit ",r," ",nm," ",result.position," expected X ",want);quit(6);return
   totals[expect]+=1
 print("PASS mode=",args[0]," kit=",kit," meshes=",meshes.size()," omitted=",omitted," rays=",rays.size()*2," totals=",totals);quit(0)
