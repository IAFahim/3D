extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func hit(p:Vector3,q:Vector3,mask:int,w:World3D)->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,mask))
func run():
 var arm=OS.get_cmdline_user_args()[0]
 var model=load("res://"+arm+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=(712 if arm=="candidate" else 711):print("ERROR owner count ",meshes.size());quit(2);return
 var names={"Drip gutter and insulated fascia_001":1,"Working rainwater visual downpipe_001":2,"North gutter visual connector":4,"Drip gutter and insulated fascia":8,"Working rainwater visual downpipe":16}
 var found=0
 for m in meshes:
  var n=str(m.name)
  if "gutter" in n or "downpipe" in n:print("TARGET NAME ",n)
  if not names.has(n):continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name=n;b.collision_layer=int(names[n]);m.add_child(b);b.add_child(c);found+=1
 if found!=(5 if arm=="candidate" else 4):print("ERROR target count ",found);quit(3);return
 await physics_frame
 await physics_frame
 var world=root.get_world_3d()
 var min_gap=INF;var max_gap=-INF;var min_embed=INF;var max_embed=0.0
 for x in [.17,.20,.23]:
  for y in [5.581,5.588,5.595]:
   var center=Vector3(x,y,-8.06575)
   var a=hit(center,Vector3(x,y,-8.32),1,world)
   var b=hit(center,Vector3(x,y,-7.8),2,world)
   if a.is_empty() or b.is_empty():print("ERROR north original surfaces ",x,y);quit(4);return
   var gap=b.position.z-a.position.z
   if abs(gap-.0405)>.00002:print("ERROR north gap ",gap);quit(4);return
   min_gap=min(min_gap,gap);max_gap=max(max_gap,gap)
   var c=hit(Vector3(x,y,-8.2),Vector3(x,y,-7.9),4,world)
   var d=hit(Vector3(x,y,-7.9),Vector3(x,y,-8.2),4,world)
   if arm=="candidate":
    if c.is_empty() or d.is_empty():print("ERROR missing connector surfaces ",x,y);quit(5);return
    var left=a.position.z-c.position.z;var right=d.position.z-b.position.z
    if left<.0059 or left>.0061 or right<.0059 or right>.0061:print("ERROR overlap ",left,right);quit(5);return
    min_embed=min(min_embed,min(left,right));max_embed=max(max_embed,max(left,right))
    var neg=hit(center,Vector3(x,y,-8.32),1,world)
    if neg.is_empty() or neg.position!=a.position:print("ERROR removed connector control");quit(5);return
   elif not c.is_empty() or not d.is_empty():print("ERROR spurious connector");quit(5);return
 var smin=INF;var smax=-INF
 for x in [14.87,14.9,14.93]:
  for y in [5.598,5.609,5.619]:
   var center=Vector3(x,y,2.28575)
   var a=hit(center,Vector3(x,y,2.6),8,world)
   var b=hit(center,Vector3(x,y,2.05),16,world)
   if a.is_empty() or b.is_empty():print("ERROR south original surfaces ",x,y);quit(6);return
   var gap=a.position.z-b.position.z
   if abs(gap-.0805)>.00002:print("ERROR south gap ",gap);quit(6);return
   if not hit(Vector3(x,y,2.05),Vector3(x,y,2.6),4,world).is_empty():print("ERROR south connector");quit(6);return
   smin=min(smin,gap);smax=max(smax,gap)
 print("PASS arm=",arm," meshes=",meshes.size()," north=9 samples gap ",min_gap,"..",max_gap," embed=",min_embed,"..",max_embed," south=9 samples gap ",smin,"..",smax)
 quit(0)
