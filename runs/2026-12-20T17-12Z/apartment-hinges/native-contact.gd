extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func fail(text):
 print("FAIL ",text);quit(1)
func run():
 var args=OS.get_cmdline_user_args();var file=args[0];var arm=args[1]
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file(file,state)!=OK:fail("GLB import");return
 var model=doc.generate_scene(state);root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=1335:fail("mesh count "+str(meshes.size()));return
 var hinge=[];var walls=[]
 for m in meshes:
  var name=str(m.name)
  var is_hinge=name.begins_with("Apartment ") and name.contains("rain-lane door") and (name.ends_with("low hinge") or name.ends_with("high hinge"))
  var is_wall=name.begins_with("Private courtyard-facing wall ") and (name.ends_with("2_0") or name.ends_with("2.0"))
  if not is_hinge and not is_wall:continue
  var b=StaticBody3D.new();b.name="Native_"+name;b.collision_layer=2 if is_hinge else 4;b.collision_mask=0;m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if is_hinge:hinge.append([m,b])
  else:walls.append([m,b])
 if hinge.size()!=6 or walls.size()!=3:
  print("targets ",hinge.size()," ",walls.size());for m in meshes:
   if str(m.name).contains("courtyard-facing wall") or str(m.name).contains("rain-lane door"):print(str(m.name))
  fail("target count");return
 await physics_frame;await physics_frame
 var space=model.get_world_3d().direct_space_state
 var gaplo=1000.0;var gaphi=-1000.0;var n=0;var ray_count=0
 for pair in hinge:
  var m=pair[0];var hb=pair[1];var box=m.mesh.get_aabb();var origin=m.to_global(box.position);var end=m.to_global(box.end)
  if absf(origin.x-1.442)>.001 or absf(end.x-1.494)>.001:fail("box transform "+str(origin)+" "+str(end));return
  for ax in [.2,.5,.8]:
   for ay in [.2,.5,.8]:
    var x=lerpf(origin.x,end.x,ax);var y=lerpf(origin.y,end.y,ay)
    var from=Vector3(x,y,2.50);var to=Vector3(x,y,2.70)
    var q1=PhysicsRayQueryParameters3D.create(from,to,2);var q2=PhysicsRayQueryParameters3D.create(to,from,2);var q3=PhysicsRayQueryParameters3D.create(from,to,4)
    q1.hit_back_faces=true;q2.hit_back_faces=true;q3.hit_back_faces=true
    var h1=space.intersect_ray(q1);var h2=space.intersect_ray(q2);var wall=space.intersect_ray(q3);ray_count+=3
    if h1.is_empty() or h2.is_empty() or wall.is_empty() or h1.collider!=hb or h2.collider!=hb:fail("actual triangle target miss "+str(m.name));return
    var gap=(wall.position.z-h2.position.z)*1000
    gaplo=minf(gaplo,gap);gaphi=maxf(gaphi,gap);n+=1
    var expect=9.0 if arm=="stock" else -5.0
    if absf(gap-expect)>.02 or absf(h1.position.z-2.559)>.0001:fail("wrong gap "+str(gap));return
 # Negative control: remove all six hinge bodies from query layer. Wall bodies and exact rays remain.
 for pair in hinge:pair[1].collision_layer=0
 await physics_frame;await physics_frame
 var negatives=0
 for pair in hinge:
  var m=pair[0];var box=m.mesh.get_aabb();var origin=m.to_global(box.position);var end=m.to_global(box.end)
  for ax in [.2,.5,.8]:
   for ay in [.2,.5,.8]:
    var x=lerpf(origin.x,end.x,ax);var y=lerpf(origin.y,end.y,ay);var from=Vector3(x,y,2.50);var to=Vector3(x,y,2.70)
    for v in [[from,to],[to,from]]:
     var q=PhysicsRayQueryParameters3D.create(v[0],v[1],2);q.hit_back_faces=true
     if not space.intersect_ray(q).is_empty():fail("negative hinge hit");return
     negatives+=1
 print("PASS ",arm," meshes=",meshes.size()," hinge=",hinge.size()," walls=",walls.size()," native_samples=",n," rays=",ray_count," gap_mm_range=",gaplo,"..",gaphi," negative_rays=",negatives);quit(0)
