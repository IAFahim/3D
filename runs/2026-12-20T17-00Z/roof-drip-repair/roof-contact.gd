extends SceneTree
const PREFIXES=["North two-room sleeping range","East grandparents wing","West detached kitchen"]
var rails:Array[StaticBody3D]=[]
var roofs:Array[StaticBody3D]=[]
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(world:World3D,x:float,z:float,mask:int,reverse:bool=false,exclude:Array[RID]=[])->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,1.8 if reverse else 4.5,z),Vector3(x,4.5 if reverse else 1.8,z),mask,exclude))
func run():
 var variant=OS.get_cmdline_user_args()[0]
 var candidate=variant=="candidate"
 var model=load("res://"+variant+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR owners ",meshes.size());quit(2);return
 for p in PREFIXES:
  for suffix in [" · court corrugated pitch"," · drip-edge rail"]:
   var name=p+suffix
   var match_nodes=meshes.filter(func(m):return str(m.name)==name)
   if match_nodes.size()!=1:print("ERROR missing ",name);quit(3);return
   var m=match_nodes[0]
   var b=StaticBody3D.new();b.name="Native_"+name;b.collision_layer=1 if suffix.ends_with("pitch") else 2;m.add_child(b)
   var s=CollisionShape3D.new();s.shape=m.mesh.create_trimesh_shape();s.shape.backface_collision=true;b.add_child(s)
   if b.collision_layer==1:roofs.append(b)
   else:rails.append(b)
 await physics_frame;await physics_frame
 var world=root.get_world_3d()
 var probes=[[-5.3,-4,-3,-2,-.65,1,2,3,4],[-2.3,-1,0,1.14,2,3,4,4.4,4.6],[-2,-1.5,-1,0,.29,1,1.5,2,2.5]]
 var count=0;var margin=100.0
 for i in range(3):
  for v in probes[i]:
   var x=float(v) if i==0 else (4.362 if i==1 else -4.662)
   var z=-3.642 if i==0 else float(v)
   var h=ray(world,x,z,1)
   if h.is_empty() or h.collider!=roofs[i]:print("ERROR roof ",i," ",x," ",z," ",h);quit(4);return
   var a=ray(world,x,z,2)
   var b=ray(world,x,z,2,true)
   if candidate:
    if a.is_empty() or b.is_empty() or a.collider!=rails[i] or b.collider!=rails[i]:print("ERROR rail ",i," ",x," ",z);quit(5);return
    var m=minf(a.position.y-h.position.y,h.position.y-b.position.y)
    if m<.003:print("ERROR margin ",m);quit(6);return
    margin=minf(margin,m)
    var excluded:Array[RID]=[rails[i].get_rid()]
    if not ray(world,x,z,2,false,excluded).is_empty():print("ERROR omit");quit(7);return
   elif not a.is_empty() or not b.is_empty():print("ERROR original touched ",i," ",x," ",z);quit(8);return
   count+=1
   print("PAIR ",i," ",x," ",z," roof=",h.position.y," rail_low=",b.position.y if not b.is_empty() else "none"," rail_high=",a.position.y if not a.is_empty() else "none")
 for p in [Vector2(-7,-3.642),Vector2(4.362,6),Vector2(-4.662,6)]:
  if not ray(world,p.x,p.y,2).is_empty():print("ERROR remote control ",p);quit(9);return
 print("PASS ",variant," roof=",count," rail_contact=",count if candidate else 0," omit=",count if candidate else 0," remote=3 margin_m=",margin if candidate else 0);quit(0)
