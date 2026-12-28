extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(world:World3D,x:float,z:float,from:float,to:float,mask:int,exclude:Array[RID]=[])->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,from,z),Vector3(x,to,z),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func run():
 var arm=OS.get_cmdline_user_args()[0];var cand=arm=="candidate"
 var exterior=load("res://exterior.glb").instantiate();root.add_child(exterior);var ext:Array[MeshInstance3D]=[];gather(exterior,ext)
 if ext.size()!=1335:print("ERROR exterior count",ext.size());quit(2);return
 var f=load("res://"+arm+".glb").instantiate();root.add_child(f);var kit:Array[MeshInstance3D]=[];gather(f,kit)
 if kit.size()!=(89 if cand else 81):print("ERROR kit count",kit.size());quit(2);return
 var feet={}
 for m in ext+kit:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if str(m.name).begins_with("Upper lounge sofa foot "):b.collision_layer=2;feet[b.name]=b
  elif m in kit and not str(m.name).begins_with("Lounge parquet finish"):b.collision_layer=5
 if feet.size()!=(8 if cand else 0):print("ERROR foot cap count",feet.size());quit(3);return
 await physics_frame;await physics_frame
 var world=root.get_world_3d();var floor_checks=0;var foot_checks=0;var absent_checks=0;var maxerr=0.0
 for floor in [1,2]:
  var fy=3.352 if floor==1 else 6.472;var sy=fy+.168;var id=0;var suffix="_00%d"%floor
  for x in [-4.60,-3.76]:
   for z in [2.53,4.60]:
    id+=1;var name="Native_Upper lounge sofa foot L%d %d"%[floor,id]
    for xy in [Vector2.ZERO,Vector2(.025,0),Vector2(-.025,0),Vector2(0,.025),Vector2(0,-.025)]:
     var px=x+xy.x;var pz=z+xy.y;var mid=(fy+sy)*.5
     var low=ray(world,px,pz,mid,fy-.006,1);var high=ray(world,px,pz,mid,sy+.006,1)
     if owner(low)!="Native_Lounge parquet finish"+suffix or owner(high)!="Native_Deep lounge seat"+suffix or absf(low.position.y-fy)>.000005 or absf(high.position.y-sy)>.000005:print("ERROR floor/seat ",owner(low)," ",owner(high)," ",px," ",pz);quit(4);return
     floor_checks+=2
     var up=ray(world,px,pz,fy-.005,sy+.005,2);var down=ray(world,px,pz,sy+.005,fy-.005,2)
     if cand:
      if owner(up)!=name or owner(down)!=name or absf(up.position.y-(fy-.001))>.000005 or absf(down.position.y-(sy+.001))>.000005:print("ERROR foot ",owner(up)," ",owner(down)," expected ",name);quit(5);return
      maxerr=maxf(maxerr,maxf(absf(up.position.y-(fy-.001)),absf(down.position.y-(sy+.001))));foot_checks+=2
      var ex:Array[RID]=[feet[name].get_rid()]
      if not ray(world,px,pz,fy-.005,sy+.005,2,ex).is_empty() or not ray(world,px,pz,sy+.005,fy-.005,2,ex).is_empty():print("ERROR removed-foot negative");quit(6);return
      absent_checks+=2
     else:
      if not up.is_empty() or not down.is_empty():print("ERROR baseline support exists");quit(6);return
      absent_checks+=2
 print("PASS contacts arm=",arm," floor_sofa=",floor_checks," support_ends=",foot_checks," absent_controls=",absent_checks," max_error=",maxerr)
 for b in feet.values():b.collision_layer=6
 await physics_frame
 var cap=CapsuleShape3D.new();cap.radius=.28;cap.height=1.79
 for floor in [1,2]:
  var fy=3.352 if floor==1 else 6.472;var bits=PackedByteArray();var blocked=0
  for ix in range(39):
   for iz in range(69):
    var x=-5.10+.05*ix;var z=2.0+.05*iz
    var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.transform=Transform3D(Basis.IDENTITY,Vector3(x,fy+.899,z));q.collision_mask=4;q.margin=0.0
    var hit=not world.direct_space_state.intersect_shape(q,128).is_empty();bits.append(1 if hit else 0);if hit:blocked+=1
  if blocked==0 or blocked==bits.size():print("ERROR non-discriminating standing mask ",blocked);quit(7);return
  var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(bits);print("MASK floor=",floor," count=",bits.size()," blocked=",blocked," sha=",h.finish().hex_encode())
 quit(0)
