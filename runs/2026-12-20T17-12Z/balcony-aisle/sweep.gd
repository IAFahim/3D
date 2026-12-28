extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var arm=OS.get_cmdline_user_args()[0]
 var m=load("res://"+arm+".glb").instantiate();root.add_child(m)
 var meshes:Array[MeshInstance3D]=[];gather(m,meshes)
 if meshes.size()!=81:print("ERROR kit count");quit(2);return
 for x in meshes:
  var c=CollisionShape3D.new();c.shape=x.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(x.name);b.collision_layer=1;x.add_child(b);b.add_child(c)
 await physics_frame;await physics_frame
 var leaf=BoxShape3D.new();leaf.size=Vector3(.979,2.156,.05)
 var handle=BoxShape3D.new();handle.size=Vector3(.1,.06,.066)
 var world=root.get_world_3d()
 for floor in [1,2]:
  var pivot=Vector3(-3.458,3.349 if floor==1 else 6.469,6.369)
  var blocked=0;var leafblocked=0;var handleblocked=0;var names={}
  for k in range(185):
   var angle=88.0+.5*k;var t=Transform3D(Basis(Vector3.UP,deg_to_rad(angle)),pivot)
   var seen=false
   for qidx in [0,1]:
    var q=PhysicsShapeQueryParameters3D.new();q.shape=leaf if qidx==0 else handle
    q.transform=t*Transform3D(Basis.IDENTITY,Vector3(.4895,1.084,0) if qidx==0 else Vector3(.869,1.0,.045))
    q.collision_mask=1;q.margin=0.0
    var overlaps=world.direct_space_state.intersect_shape(q,128)
    if not overlaps.is_empty():
     if qidx==0:leafblocked+=1
     else:handleblocked+=1
     seen=true
     for h in overlaps:names[str(h.collider.name)]=true
   if seen:blocked+=1
  if arm=="candidate" and blocked!=0:print("ERROR candidate hits",names);quit(3);return
  if arm=="original" and blocked==0:print("ERROR missing baseline collision");quit(4);return
  print("PASS arm=",arm," floor=",floor," poses=185 any=",blocked," leaf=",leafblocked," handle=",handleblocked," names=",names.keys())
 quit(0)
