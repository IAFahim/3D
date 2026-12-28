extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func ray(w:World3D,x:float,z:float,y0:float,y1:float,mask:int,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y0,z),Vector3(x,y1,z),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func run():
 var mode=OS.get_cmdline_user_args()[0]
 var recessed=mode=="candidate";var cand=true;var model=load("res://"+mode+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=609:print("ERROR mesh count");quit(2);return
 var fins={};var options={}
 for name in JSON.parse_string(FileAccess.get_file_as_string("res://optional.json")):options[str(name).substr(0,3)]=true
 for m in meshes:
  var id=str(m.name).substr(0,3);var b=StaticBody3D.new();b.name="N_"+id;m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if id in ["289","290","291"]:b.collision_layer=2;fins[id]=b
  elif id=="288":b.collision_layer=5
  elif id=="283":b.collision_layer=9
 if fins.size()!=3:print("ERROR fin count");quit(3);return
 await physics_frame;await physics_frame
 var w=root.get_world_3d();var original_planes=0;var fin_ends=0;var overlap=0;var omission=0;var maxerr=0.
 for i in range(3):
  var id=str(289+i);var label="N_"+id;var cz=5.835+.45*i
  for x in [15.02,15.08,15.14]:
   for dz in [-.03,0.,.03]:
    var z=cz+dz
    var low=ray(w,x,z,.35,.15,4);var lobby=ray(w,x,z,.35,-.01,8);var high=ray(w,x,z,2.70,3.10,1)
    if owner(low)!="N_288" or absf(low.position.y-.18)>.000005 or owner(lobby)!="N_283" or absf(lobby.position.y-(0. if recessed else .18))>.000005 or owner(high)!="N_341" or absf(high.position.y-3.06)>.000005:print("ERROR landing surface ",owner(low)," ",owner(high));quit(4);return
    original_planes+=3
    var bottom=ray(w,x,z,.17,.45,2);var top=ray(w,x,z,2.70,2.55,2);var expected=.179 if cand else .4
    if owner(bottom)!=label or owner(top)!=label or absf(bottom.position.y-expected)>.000005 or absf(top.position.y-2.63)>.000005:print("ERROR fin surface ",owner(bottom)," ",owner(top));quit(5);return
    fin_ends+=2;maxerr=maxf(maxerr,maxf(absf(bottom.position.y-expected),absf(top.position.y-2.63)))
    if cand:
     if low.position.y-bottom.position.y<.00099 or low.position.y-bottom.position.y>.00101:print("ERROR embed");quit(6);return
     overlap+=1
    elif bottom.position.y-low.position.y<.21999 or bottom.position.y-low.position.y>.22001:print("ERROR original gap");quit(6);return
    var ex:Array[RID]=[fins[id].get_rid()]
    if not ray(w,x,z,.17,.45,2,ex).is_empty() or not ray(w,x,z,2.70,2.55,2,ex).is_empty():print("ERROR omission");quit(7);return
    omission+=2
 print("PASS contacts mode=",mode," landing_planes=",original_planes," fin_ends=",fin_ends," contacts=",overlap," omission=",omission," max_err=",maxerr)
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
    var q=PhysicsShapeQueryParameters3D.new();q.shape=cap;q.transform=Transform3D(Basis.IDENTITY,Vector3(x,.18+.899,z));q.collision_mask=1;q.margin=0.
    var hit=not w.direct_space_state.intersect_shape(q,128).is_empty();bits.append(1 if hit else 0);if hit:blocked+=1
  if blocked==0 or blocked==bits.size():print("ERROR mask discrimination");quit(8);return
  var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(bits)
  print("MASK ",kind," count=",bits.size()," blocked=",blocked," sha=",h.finish().hex_encode())
 quit(0)
