extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var a=OS.get_cmdline_user_args();var variant=a[0];var kit=a[1]=="kit"
 var model=load("res://"+variant+".glb").instantiate();root.add_child(model);var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR exterior count");quit(2);return
 if kit:
  var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(277 if kit else 252):print("ERROR kit count");quit(2);return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 await physics_frame;await physics_frame
 var world=root.get_world_3d();var ranges=[[7.485,7.675,-.56],[7.265,7.455,-.42],[7.045,7.235,-.28],[6.915,7.015,-.14],[6.3,6.7,0.0]];var checks=0;var maxerr=0.0
 for i in range(5):
  var name="Native_Arrival stair · tread %d"%(i+1) if i<4 else "Native_Walkable upper uthan with earth aggregate"
  for j in range(11):
   for k in range(11):
    var x=lerpf(-4.2,-2.7,float(j)/10);var z=lerpf(ranges[i][0],ranges[i][1],float(k)/10);var y:float=ranges[i][2]
    var h=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y+.08,z),Vector3(x,y-.08,z)))
    if h.is_empty() or str(h.collider.name)!=name or absf(h.position.y-y)>.000005:print("ERROR support ",name," actual=",h," xz=",x," ",z);quit(4);return
    maxerr=maxf(maxerr,absf(h.position.y-y));checks+=1
 print("PASS tops variant=",variant," kit=",kit," supported_samples=",checks," max_y_error=",maxerr);quit(0)
