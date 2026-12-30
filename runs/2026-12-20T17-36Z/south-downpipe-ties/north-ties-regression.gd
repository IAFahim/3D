extends SceneTree
const PIPE="Native_Working rainwater visual downpipe_001"
const PIER="Native_Open undercroft rectangular pier_002"
const MASONRY="Native_Room 1 north cross-vent bay masonry"
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(world:World3D,x:float,y:float,from:float,to:float,mask:int,exclude:Array[RID]=[])->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y,from),Vector3(x,y,to),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func run():
 var arm=OS.get_cmdline_user_args()[0];var cand=true
 var ext=load("res://"+arm+".glb").instantiate();root.add_child(ext);var meshes:Array[MeshInstance3D]=[];gather(ext,meshes)
 if meshes.size()!=(719 if arm=="candidate" else 716):print("ERROR exterior count",meshes.size());quit(2);return
 var f=load("res://kit.glb").instantiate();root.add_child(f);gather(f,meshes)
 if meshes.size()!=(797 if arm=="candidate" else 794):print("ERROR kit count",meshes.size());quit(2);return
 var ties={}
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if str(m.name).begins_with("North downpipe visual wall tie "):b.collision_layer=2;ties[b.name]=b
 if ties.size()!=(3 if cand else 0):print("ERROR tie count",ties.size());quit(2);return
 await physics_frame;await physics_frame
 var world=root.get_world_3d();var original=0;var gaps=0;var contact=0;var absent=0;var maxerr=0.0
 for i in [1,2,3]:
  var y=1.20 if i==1 else 3.70 if i==2 else 4.80;var wall=-7.85 if i==1 else -7.92;var expected=PIER if i==1 else MASONRY;var name="Native_North downpipe visual wall tie %d"%i
  for x in [.18,.20,.22]:
   for dy in [-.012,0,.012]:
    var yy=y+dy;var mid=(wall-7.9545)*.5;var low=ray(world,x,yy,mid,-7.961,1);var high=ray(world,x,yy,mid,wall+.006,1)
    if owner(low)!=PIPE or owner(high)!=expected or absf(low.position.z+7.9545)>.000006 or absf(high.position.z-wall)>.000006:print("ERROR original surfaces ",owner(low)," ",owner(high)," ",x," ",yy," ",low," ",high);quit(3);return
    original+=2
    if not ray(world,x,yy,-7.9535,wall-.001,1).is_empty() or not ray(world,x,yy,wall-.001,-7.9535,1).is_empty():print("ERROR middle gap original");quit(4);return
    gaps+=1
    var a=ray(world,x,yy,-7.963,wall+.010,2);var b=ray(world,x,yy,wall+.010,-7.963,2)
    if cand:
     if owner(a)!=name or owner(b)!=name or absf(a.position.z+7.9595)>.000006 or absf(b.position.z-(wall+.005))>.000006:print("ERROR contacts ",owner(a)," ",owner(b)," ",a," ",b);quit(5);return
     maxerr=maxf(maxerr,maxf(absf(a.position.z+7.9595),absf(b.position.z-(wall+.005))));contact+=2
     var ex:Array[RID]=[ties[name].get_rid()]
     if not ray(world,x,yy,-7.963,wall+.010,2,ex).is_empty() or not ray(world,x,yy,wall+.010,-7.963,2,ex).is_empty():print("ERROR omission control");quit(6);return
     absent+=2
    else:
     if not a.is_empty() or not b.is_empty():print("ERROR baseline contact");quit(6);return
     absent+=2
 print("PASS contact arm=",arm," original_surfaces=",original," clear_gap_samples=",gaps," tie_ends=",contact," absence_controls=",absent," max_error=",maxerr)
 for b in ties.values():b.collision_layer=3
 await physics_frame
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 for floor in [0,1]:
  var foot=0.15 if floor==0 else 2.76;var bytes=PackedByteArray();var blocked=0
  for ix in range(31):
   for iz in range(25):
    var x=-.55+.05*ix;var z=-8.65+.05*iz;var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.transform=Transform3D(Basis.IDENTITY,Vector3(x,foot+.899,z));q.collision_mask=1;q.margin=0.0
    var hit=not world.direct_space_state.intersect_shape(q,128).is_empty();bytes.append(1 if hit else 0);if hit:blocked+=1
  if blocked==0 or blocked==bytes.size():print("ERROR nondiscriminating mask",blocked);quit(7);return
  var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(bytes);print("MASK floor=",floor," count=",bytes.size()," blocked=",blocked," sha=",h.finish().hex_encode())
 quit(0)
