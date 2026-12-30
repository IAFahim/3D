extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func ray(world:World3D,x:float,y:float,a:float,b:float)->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y,a),Vector3(x,y,b),1))
func _initialize():call_deferred("run")
func run():
 var ext=load("res://current.glb").instantiate();root.add_child(ext);var meshes:Array[MeshInstance3D]=[];gather(ext,meshes)
 if meshes.size()!=716:print("ERROR owner count ",meshes.size());quit(2);return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if str(m.name).begins_with("South downpipe visual wall tie"):print("ERROR existing tie ",m.name);quit(3);return
 await physics_frame;await physics_frame
 var world=root.get_world_3d();var counts=0;var min_gap=INF; var max_gap=0.0
 for y0 in [1.2,4.2,4.8]:
  var front=2.08 if y0==1.2 else 2.02;var midpoint=(front+2.1545)*0.5;var want="Native_Open undercroft rectangular pier_009" if y0==1.2 else "Native_Upper gallery square column_003"
  for x in [14.872,14.88,14.888]:
   for dy in [-0.012,0.0,0.012]:
    var p=ray(world,x,y0+dy,midpoint,2.25);var w=ray(world,x,y0+dy,midpoint,front-.02)
    if p.is_empty() or w.is_empty():print("ERROR missing surface ",x," ",y0+dy," ",p," ",w);quit(4);return
    var gap=float(p.position.z)-float(w.position.z)
    print("ROW ",x,",",y0+dy,",",p.collider.name,",",p.position.z,",",w.collider.name,",",w.position.z,",",gap)
    if str(p.collider.name)!="Native_Working rainwater visual downpipe" or str(w.collider.name)!=want or absf(w.position.z-front)>.00002 or gap<.06:print("ERROR surfaces ",want);quit(5);return
    if not ray(world,x,y0+dy,w.position.z+.001,p.position.z-.001).is_empty() or not ray(world,x,y0+dy,p.position.z-.001,w.position.z+.001).is_empty():print("ERROR not clear midgap");quit(6);return
    min_gap=minf(min_gap,gap);max_gap=maxf(max_gap,gap);counts+=1
 print("PASS stock native ",counts," matched pipe-to-structure air gaps; minimum/maximum m ",min_gap," ",max_gap,"; actual clear both directions")
 quit(0)
