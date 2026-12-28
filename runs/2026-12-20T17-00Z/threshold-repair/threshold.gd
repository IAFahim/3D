extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func hit(p:Vector3,q:Vector3,mask:int,w:World3D)->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,mask))
func run():
 var mode=OS.get_cmdline_user_args()[0];var model=load("res://"+mode+".glb").instantiate();root.add_child(model)
 var m:Array[MeshInstance3D]=[];gather(model,m)
 if m.size()!=252:print("ERROR owner count");quit(2);return
 var plinths:Array[MeshInstance3D]=[];var caps:Array[MeshInstance3D]=[]
 for x in m:
  var n=str(x.name)
  if not n.ends_with("brick plinth") and not n.ends_with("finished threshold floor"):continue
  var c=CollisionShape3D.new();c.shape=x.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name=n;b.collision_layer=1 if n.ends_with("brick plinth") else 2;x.add_child(b);b.add_child(c)
  if n.ends_with("brick plinth"):plinths.append(x)
  else:caps.append(x)
 if plinths.size()!=3 or caps.size()!=3:print("ERROR pair counts");quit(3);return
 await physics_frame
 await physics_frame
 var world=root.get_world_3d()
 var duplicate=0;var inner=0;var outer=0;var full=0;var max_y=0.0
 for p in plinths:
  var pair:MeshInstance3D=null
  for c in caps:
   if c.global_transform.is_equal_approx(p.global_transform):pair=c
  if pair==null:print("ERROR missing cap pair");quit(3);return
  var box=pair.get_aabb()
  if absf(box.end.y-.24)>.00001:print("ERROR cap top");quit(3);return
  var t=p.global_transform
  for a in [0.15,.35,.65,.85]:
   for b in [0.15,.35,.65,.85]:
    var x=lerpf(box.position.x,box.end.x,a);var z=lerpf(box.position.z,box.end.z,b)
    var from=t*Vector3(x,.4,z);var to=t*Vector3(x,.1,z)
    var q=hit(from,to,1,world);var r=hit(from,to,2,world)
    if q.is_empty() or r.is_empty():print("ERROR interior rays");quit(4);return
    if absf(r.position.y-.24)>.00001 or absf(q.position.y-(.22 if mode=="candidate" else .24))>.00001:print("ERROR interior y ",q.position," ",r.position);quit(4);return
    if absf(q.position.y-r.position.y)<.000001:duplicate+=1
    inner+=1
  var edge:Array[Vector2]=[]
  for a in [.25,.75]:
   edge.append(Vector2(box.position.x-.01,lerpf(box.position.z,box.end.z,a)))
   edge.append(Vector2(box.end.x+.01,lerpf(box.position.z,box.end.z,a)))
   edge.append(Vector2(lerpf(box.position.x,box.end.x,a),box.position.z-.01))
   edge.append(Vector2(lerpf(box.position.x,box.end.x,a),box.end.z+.01))
  for e in edge:
   var from=t*Vector3(e.x,.4,e.y);var to=t*Vector3(e.x,.1,e.y)
   var q=hit(from,to,1,world);var r=hit(from,to,2,world)
   if q.is_empty() or not r.is_empty() or absf(q.position.y-.24)>.00001:print("ERROR ring ",e);quit(5);return
   outer+=1
  var bb=p.get_aabb()
  for i in range(31):
   for j in range(31):
    var x=lerpf(bb.position.x+.0005,bb.end.x-.0005,float(i)/30.0)
    var z=lerpf(bb.position.z+.0005,bb.end.z-.0005,float(j)/30.0)
    var from=t*Vector3(x,.4,z);var to=t*Vector3(x,.1,z)
    var q=hit(from,to,3,world)
    if q.is_empty() or absf(q.position.y-.24)>.00001:print("ERROR combined exposed walking top ",x,z," ",q);quit(6);return
    max_y=maxf(max_y,absf(q.position.y-.24));full+=1
 print("PASS mode=",mode," pairs=3 duplicate=",duplicate," interior=",inner," ring=",outer," combined=",full," max_y_error=",max_y)
 if duplicate!=(0 if mode=="candidate" else 48):quit(7);return
 quit(0)
