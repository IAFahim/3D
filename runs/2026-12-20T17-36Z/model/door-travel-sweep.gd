extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var use_kit=args[1]=="kit"
 var root_model=load("res://"+arm+".glb").instantiate();root.add_child(root_model)
 var meshes:Array[MeshInstance3D]=[];gather(root_model,meshes)
 if meshes.size()!=711:print("ERROR exterior mesh count ",meshes.size());quit(1);return
 if use_kit:
  var kit=load("res://kit.glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(789 if use_kit else 711):print("ERROR kit count ",meshes.size());quit(2);return
 var doors:Array[MeshInstance3D]=[]
 for m in meshes:
  var name=str(m.name)
  if "main opening operable leaf" in name:
   doors.append(m);continue
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+name;m.add_child(b);b.add_child(c)
 if doors.size()!=3:print("ERROR door count ",doors.size());quit(3);return
 await physics_frame;await physics_frame
 var space=root_model.get_world_3d().direct_space_state
 var bad_total=0
 for door in doors:
  var hull=door.mesh.create_convex_shape(true,false)
  var query=PhysicsShapeQueryParameters3D.new();query.shape=hull;query.collision_mask=1;query.margin=0.0
  var name=str(door.name);var room=name.substr(0,6)
  var hits_total=0;var frame_total=0;var bad_names={};var named_angles={}
  for step in range(2101):
   var degree=step*.05
   query.transform=Transform3D(Basis(Vector3.UP,deg_to_rad(degree)),door.global_position)
   var hits=space.intersect_shape(query,64)
   var bad=[];var frames=[]
   for hit in hits:
    var owner=str(hit.collider.name)
    if owner.begins_with("Native_"+room+" main opening side frame"):frames.append(owner)
    else:bad.append(owner);bad_names[owner]=bad_names.get(owner,0)+1
   if not bad.is_empty():hits_total+=1
   if not frames.is_empty():frame_total+=1
   if step in [0,1900,1980,2000,2100]:named_angles[str(degree)]={"nonframe":bad,"frame":frames}
  print("DOOR ",room," samples=2101 nonframe_hits=",hits_total," own_frame_hits=",frame_total," owners=",JSON.stringify(bad_names)," checkpoints=",JSON.stringify(named_angles))
  bad_total+=hits_total
 print("SWEEP ",arm," kit=",use_kit," nonframe=",bad_total," samples=6303")
 if arm=="candidate" and bad_total!=0:quit(4);return
 if arm=="stock" and bad_total==0:quit(5);return
 quit(0)
