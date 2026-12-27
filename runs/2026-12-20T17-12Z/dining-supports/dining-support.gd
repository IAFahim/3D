extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var fixed=arm=="candidate";var model=load("res://exterior.glb").instantiate();root.add_child(model);var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=1335:print("ERROR exterior count ",meshes.size());quit(1);return
 var kit=load("res://"+arm+"-kit.glb").instantiate();root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(1416 if fixed else 1410):print("ERROR kit count ",meshes.size());quit(2);return
 for m in meshes:
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);b.add_child(c)
 await physics_frame;await physics_frame
 var space=model.get_world_3d().direct_space_state;var rays=0;var ray_hits=0;var masks=[];var occupied=0;var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 var sq=PhysicsShapeQueryParameters3D.new();sq.shape=cap;sq.collision_mask=1;sq.margin=0
 for level in range(3):
  var floor=.232+3.12*level
  for side in range(2):
   var x=-4.50 if side==0 else -3.75
   for y in [floor+.004,floor+.394]:
    for z in [.95,1.21,1.47]:
     for dir in [1,-1]:
      var hit=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x+dir*.08,y,z),Vector3(x-dir*.08,y,z),1));rays+=1
      if fixed:
       var expected="Native_Dining bench trestle L"+str(level+1)+"-"+str(side+1)
       if hit.is_empty() or str(hit.collider.name)!=expected or absf(hit.position.x-(x+dir*.05))>.001:print("ERROR support hit ",expected," ","" if hit.is_empty() else hit.collider.name);quit(3);return
       ray_hits+=1
      elif not hit.is_empty():print("ERROR original support expected empty ",hit.collider.name);quit(4);return
  var mask=""
  for ix in range(79):
   for iz in range(75):
    sq.transform=Transform3D(Basis.IDENTITY,Vector3(-5.1+ix*.025,floor+.896,.28+iz*.025));var h=space.intersect_shape(sq,1);var bit="0" if h.is_empty() else "1";mask+=bit
    if bit=="1":occupied+=1
  masks.append(mask)
 var path=args[1];var file=FileAccess.open(path,FileAccess.WRITE);if file==null:print("ERROR output");quit(5);return
 for mask in masks:file.store_line(mask)
 file.close()
 var body=CharacterBody3D.new();root.add_child(body);var bs=CollisionShape3D.new();bs.shape=cap;body.add_child(bs);body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
 var steps=0;var max_foot=0.;var max_x=0.
 for level in range(3):
  var floor=.232+3.12*level;body.position=Vector3(-3.15,floor+.896,.36);var target=2.08;var leg=0;var done=false
  await physics_frame;await physics_frame
  for tick in range(450):
   await physics_frame
   body.velocity=Vector3(0,-.6,clampf((target-body.position.z)*120,-1.2,1.2));body.move_and_slide();var pos=body.position;var foot=pos.y-.895
   var h=space.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.04,pos.z),1,[body.get_rid()]));var expected="Native_Lounge parquet finish"+("" if level==0 else "_%03d"%level)
   if h.is_empty() or str(h.collider.name)!=expected or absf(foot-floor)>.005 or absf(pos.x+3.15)>.005:print("ERROR route floor ",pos," ","" if h.is_empty() else h.collider.name);quit(6);return
   for j in range(body.get_slide_collision_count()):
    var col=body.get_slide_collision(j)
    if col.get_normal().y<.95 or str(col.get_collider().name)!=expected:print("ERROR route contact ",col.get_collider().name," ",pos);quit(7);return
   steps+=1;max_foot=maxf(max_foot,absf(foot-floor));max_x=maxf(max_x,absf(pos.x+3.15))
   if absf(target-pos.z)<.001:
    if leg==0:leg=1;target=.36
    else:done=true;break
  if not done:print("ERROR route timeout level",level);quit(8);return
 print("PASS arm=",arm," meshes=",meshes.size()," rays=",rays," support_hits=",ray_hits," masks=",3*79*75," occupied=",occupied," route_steps=",steps," max_foot=",max_foot," max_x=",max_x);quit(0)
