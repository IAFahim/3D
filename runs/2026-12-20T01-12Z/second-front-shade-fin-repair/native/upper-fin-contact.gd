extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func ray(w:World3D,x:float,z:float,y0:float,y1:float,mask:int,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y0,z),Vector3(x,y1,z),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func run():
 var args=OS.get_cmdline_user_args()
 if args.size()!=2 or args[0] not in ["original","candidate"] or args[1] not in ["characterize","require-contact"]:print("ERROR arguments");quit(2);return
 var mode=args[0];var cand=mode=="candidate"
 var model=load("res://"+mode+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=609:print("ERROR mesh count");quit(3);return
 var fins={};var supports={};var options={}
 for name in JSON.parse_string(FileAccess.get_file_as_string("res://optional.json")):options[str(name).substr(0,3)]=true
 for m in meshes:
  var id=str(m.name).substr(0,3);var b=StaticBody3D.new();b.name="N_"+id;m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if id in ["342","343","344"]:b.collision_layer=2;fins[id]=b
  elif id=="341":b.collision_layer=5;supports[id]=b
  elif id=="394":b.collision_layer=9;supports[id]=b
 if fins.size()!=3 or supports.size()!=2:print("ERROR target count");quit(4);return
 await physics_frame;await physics_frame
 var w=root.get_world_3d();var planes=0;var ends=0;var contacts=0;var omission=0;var maxerr=0.
 for i in range(3):
  var id=str(342+i);var label="N_"+id;var cz=5.835+.45*i
  for x in [15.02,15.08,15.14]:
   for dz in [-.03,0.,.03]:
    var z=cz+dz
    var low=ray(w,x,z,3.42,3.20,4);var high=ray(w,x,z,5.75,6.16,8)
    if owner(low)!="N_341" or absf(low.position.y-3.24)>.000005 or owner(high)!="N_394" or absf(high.position.y-6.12)>.000005:print("ERROR landing planes ",owner(low)," ",owner(high));quit(5);return
    planes+=2
    var bottom=ray(w,x,z,3.20,3.52,2);var top=ray(w,x,z,5.75,5.60,2);var expected=3.239 if cand else 3.46
    if owner(bottom)!=label or owner(top)!=label or absf(bottom.position.y-expected)>.000005 or absf(top.position.y-5.69)>.000005:print("ERROR fin ends ",owner(bottom)," ",owner(top));quit(6);return
    ends+=2
    var embed=low.position.y-bottom.position.y
    if cand:
     if embed<.00099 or embed>.00101:print("ERROR candidate embed ",embed);quit(7);return
     contacts+=1
    elif absf(embed+.22)>.000005:print("ERROR original gap ",embed);quit(7);return
    if absf(high.position.y-top.position.y-.43)>.000005:print("ERROR upper gap");quit(7);return
    maxerr=maxf(maxerr,maxf(absf(bottom.position.y-expected),absf(top.position.y-5.69)))
    var ex:Array[RID]=[fins[id].get_rid()]
    var omit_low:Array[RID]=[supports["341"].get_rid()]
    var omit_high:Array[RID]=[supports["394"].get_rid()]
    if not ray(w,x,z,3.20,3.52,2,ex).is_empty() or not ray(w,x,z,5.75,5.60,2,ex).is_empty() or not ray(w,x,z,3.42,3.20,4,omit_low).is_empty() or not ray(w,x,z,5.75,6.16,8,omit_high).is_empty():print("ERROR omission");quit(8);return
    omission+=4
 print("CONTACTS mode=",mode," planes=",planes," fin_ends=",ends," contacts=",contacts," omission=",omission," maxerr=",maxerr)
 for f in fins.values():f.collision_layer=1
 await physics_frame
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
 for kind in ["core","kit"]:
  for m in meshes:
   var id=str(m.name).substr(0,3)
   if options.has(id):m.get_node("N_"+id).collision_layer=2 if kind=="core" else 1
  await physics_frame
  var bits=PackedByteArray();var blocked=0
  for ix in range(37):
   for iz in range(65):
    var x=13.4+ix*.05;var z=4.6+iz*.05
    var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.transform=Transform3D(Basis.IDENTITY,Vector3(x,3.24+.899,z));q.collision_mask=1;q.margin=0.
    var hit=not w.direct_space_state.intersect_shape(q,128).is_empty();bits.append(1 if hit else 0);if hit:blocked+=1
  if blocked==0 or blocked==bits.size():print("ERROR mask discrimination");quit(9);return
  var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(bits)
  print("MASK ",kind," count=",bits.size()," blocked=",blocked," sha=",h.finish().hex_encode())
 if args[1]=="require-contact" and contacts!=27:print("FAIL required contact ",contacts,"/27");quit(10);return
 print("PASS ",mode," ",args[1]);quit(0)
