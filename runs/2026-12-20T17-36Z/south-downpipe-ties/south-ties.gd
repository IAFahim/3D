extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func ray(world:World3D,x:float,y:float,a:float,b:float,mask:int,exclude:Array[RID]=[])->Dictionary:
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y,a),Vector3(x,y,b),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 if args.size()!=2 or args[0] not in ["current","candidate"] or args[1] not in ["characterize","require-contact"]:print("ERROR args");quit(2);return
 var arm=args[0];var cand=arm=="candidate"
 var ext=load("res://"+arm+".glb").instantiate();root.add_child(ext);var meshes:Array[MeshInstance3D]=[];gather(ext,meshes)
 if meshes.size()!=(719 if cand else 716):print("ERROR owner count ",meshes.size());quit(2);return
 var furniture=load("res://kit.glb").instantiate();root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(797 if cand else 794):print("ERROR kit count ",meshes.size());quit(2);return
 var ties={}
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if str(m.name).begins_with("South downpipe visual wall tie "):b.collision_layer=2;ties[str(b.name)]=b
 if ties.size()!=(3 if cand else 0):print("ERROR tie count ",ties.size());quit(3);return
 await physics_frame;await physics_frame
 var w=root.get_world_3d();var gaps=0;var contact=0;var absence=0;var old=0;var min_embed=INF;var max_embed=0.0
 for i in [1,2,3]:
  var y0=1.2 if i==1 else (4.2 if i==2 else 4.8)
  var front=2.08 if i==1 else 2.02;var midpoint=(front+2.1545)*0.5
  var want="Native_Open undercroft rectangular pier_009" if i==1 else "Native_Upper gallery square column_003";var name="Native_South downpipe visual wall tie %d"%i
  for x in [14.872,14.88,14.888]:
   for dy in [-.012,0.,.012]:
    var y=y0+dy;var p=ray(w,x,y,midpoint,2.25,1);var b=ray(w,x,y,midpoint,front-.02,1)
    if owner(p)!="Native_Working rainwater visual downpipe" or owner(b)!=want or absf(p.position.z-2.1545)>.00002 or absf(b.position.z-front)>.00002:print("ERROR original pipe or support ",p," ",b);quit(4);return
    old+=2
    if not ray(w,x,y,front+.001,2.1535,1).is_empty() or not ray(w,x,y,2.1535,front+.001,1).is_empty():print("ERROR original clear interval");quit(5);return
    gaps+=1
    var low=ray(w,x,y,front-.02,2.25,2);var high=ray(w,x,y,2.25,front-.02,2)
    if cand:
     if owner(low)!=name or owner(high)!=name or absf(low.position.z-(front-.005))>.00002 or absf(high.position.z-2.1595)>.00002:print("ERROR candidate contact",low," ",high);quit(6);return
     var embed1=b.position.z-low.position.z;var embed2=high.position.z-p.position.z
     if embed1<.0049 or embed1>.0051 or embed2<.0049 or embed2>.0051:print("ERROR overlap",embed1," ",embed2);quit(6);return
     min_embed=minf(min_embed,minf(embed1,embed2));max_embed=maxf(max_embed,maxf(embed1,embed2));contact+=2
     var ex:Array[RID]=[ties[name].get_rid()]
     if not ray(w,x,y,front-.02,2.25,2,ex).is_empty() or not ray(w,x,y,2.25,front-.02,2,ex).is_empty():print("ERROR omission");quit(7);return
    elif not low.is_empty() or not high.is_empty():print("ERROR accidental stock ties");quit(7);return
    absence+=2
 print("CONTACT arm=",arm," original_surfaces=",old," clear_gap_samples=",gaps," tie_ends=",contact," omission_controls=",absence," min_max_embed=",min_embed,"/",max_embed)
 for body in ties.values():body.collision_layer=3
 await physics_frame
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 for floor in [0,1]:
  var foot=.15 if floor==0 else 2.76;var bytes=PackedByteArray();var blocked=0
  for ix in range(31):
   for iz in range(25):
    var x=14.15+.05*ix;var z=1.6+.05*iz;var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.transform=Transform3D(Basis.IDENTITY,Vector3(x,foot+.899,z));q.collision_mask=1;q.margin=0.0
    var overlap=not w.direct_space_state.intersect_shape(q,128).is_empty();bytes.append(1 if overlap else 0);if overlap:blocked+=1
  if blocked==0 or blocked==bytes.size():print("ERROR nondiscriminating mask ",blocked);quit(8);return
  var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(bytes);print("MASK floor=",floor," count=",bytes.size()," blocked=",blocked," sha=",h.finish().hex_encode())
 if args[1]=="require-contact" and contact!=54:print("FAIL required south tie contact ",contact,"/54");quit(10);return
 print("PASS ",arm," ",args[1]);quit(0)
