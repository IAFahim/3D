extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func ray(w:World3D,a:Vector3,b:Vector3,mask:int,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func roof(z:float)->float:
 return 4.92+.9*(z+3.6)/3.92 if z<-3.6 else 4.92-.9*(z+3.6)/3.89
func run():
 var arm=OS.get_cmdline_user_args()[0];var cand=arm=="candidate";var model=load("res://"+arm+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=284:print("ERROR mesh count");quit(2);return
 var targets=JSON.parse_string(FileAccess.get_file_as_string("res://targets.json"));var names={}
 for q in targets:names[q.id]=true
 if names.size()!=68:print("ERROR target count");quit(2);return
 var bodies={}
 for m in meshes:
  var id=str(m.name).split(" ")[0];var b=StaticBody3D.new();b.name="N_"+id;m.add_child(b);bodies[id]=b
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if id in ["S08","S09"]:b.collision_layer=3
  elif names.has(id):b.collision_layer=5
 await physics_frame;await physics_frame
 var w=root.get_world_3d();var slit=0;var hits=0;var vent=0;var bottom=0;var omitted=0;var min_gap=INF;var max_gap=-INF;var maxerr=0.
 for q in targets:
  var id="N_"+str(q.id);var x=-.4 if q.west else 11.20;var to=.20 if q.west else 10.60;var xc=.09 if q.west else 10.71
  if q.vent:
   var z=(q.lo+q.hi)*.5
   var h=ray(w,Vector3(x,4.35,z),Vector3(to,4.35,z),1)
   if not h.is_empty():print("ERROR true vent ",id," ",owner(h));quit(3);return
   vent+=1
   var cap=ray(w,Vector3(x,4.25,z),Vector3(to,4.25,z),1)
   if owner(cap)!=id:print("ERROR lower vent control ",id," ",owner(cap));quit(4);return
   bottom+=1;continue
  for z in [q.lo+.02,(q.lo+q.hi)*.5,q.hi-.02]:
   var ry=roof(z);var test=(ry+q.top)*.5
   var h=ray(w,Vector3(x,test,z),Vector3(to,test,z),1)
   if (cand and owner(h)!=id) or (not cand and not h.is_empty()):print("ERROR slit ",id," ",z," hit=",owner(h)," y=",test);quit(5);return
   if not h.is_empty():hits+=1
   slit+=1
   var ex:Array[RID]=[bodies[q.id].get_rid()]
   if not ray(w,Vector3(x,test,z),Vector3(to,test,z),1,ex).is_empty():print("ERROR omit slit ",id);quit(6);return
   omitted+=1
   var roof_hit=ray(w,Vector3(xc,ry-.06,z),Vector3(xc,ry+.06,z),2)
   var expected_top=ry+.001 if cand else q.top
   var board_hit=ray(w,Vector3(xc,expected_top+.04,z),Vector3(xc,expected_top-.04,z),4)
   var roofid="N_S09" if z<-3.6 else "N_S08"
   if owner(roof_hit)!=roofid or owner(board_hit)!=id or absf(roof_hit.position.y-ry)>.000005:print("ERROR roof/board plane ",id," ",owner(roof_hit)," ",owner(board_hit));quit(7);return
   var gap=roof_hit.position.y-board_hit.position.y
   min_gap=minf(min_gap,gap);max_gap=maxf(max_gap,gap)
   var expected=-.001 if cand else ry-q.top;maxerr=maxf(maxerr,absf(gap-expected))
   if absf(gap-expected)>.00020 or (cand and gap>=-.00075):print("ERROR gap ",id," ",gap," expected ",expected);quit(7);return
   var base=ray(w,Vector3(xc,q.bottom-.01,z),Vector3(xc,q.bottom+.025,z),4)
   if owner(base)!=id or absf(base.position.y-q.bottom)>.00020:print("ERROR bottom ",id," ",owner(base));quit(8);return
   bottom+=1
 print("PASS gable ",arm," slit_samples=",slit," first_hits=",hits," omission=",omitted," vent=",vent," bottom=",bottom," gap_range=",min_gap,"..",max_gap," max_error=",maxerr);quit(0)
