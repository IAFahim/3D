extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func ray(w:World3D,a:Vector3,b:Vector3,mask:int,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func hit_y(h:Dictionary,name:String,y:float)->bool:return owner(h)==name and absf(h.position.y-y)<.000005
func run():
 var mode=OS.get_cmdline_user_args()[0];var cand=mode=="candidate";var model=load_glb("res://"+mode+".glb");root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=609:print("ERROR owner count");quit(2);return
 var bodies={}
 for m in meshes:
  var name=str(m.name).substr(0,3)
  var body=StaticBody3D.new();body.name="N_"+name;m.add_child(body);bodies[name]=body
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;body.add_child(c)
  if name=="000":body.collision_layer=17
  elif name=="283":body.collision_layer=5
 await physics_frame;await physics_frame
 var w=root.get_world_3d()
 var dup=0;var lobby=0;var omission=0;var preserved=0;var underside=0
 var no_deck:Array[RID]=[bodies["000"].get_rid()];var no_lobby:Array[RID]=[bodies["283"].get_rid()]
 for x in [11.35,11.40,11.45,11.50]:
  for z in [.1,.5,1.5,2.5,3.5,4.5,5.5,6.5,7.0]:
   var a=Vector3(x,.24,z);var b=Vector3(x,.15,z)
   var d=ray(w,a,b,16);var l=ray(w,a,b,4)
   if not hit_y(l,"N_283",.18) or (cand and not d.is_empty()) or (not cand and not hit_y(d,"N_000",.18)):print("ERROR dual top ",x," ",z," ",owner(d)," ",owner(l));quit(3);return
   if not d.is_empty():dup+=1
   lobby+=1
   if not hit_y(ray(w,a,b,20,no_deck),"N_283",.18):print("ERROR deck omission");quit(4);return
   var neg=ray(w,a,b,20,no_lobby)
   if (cand and not neg.is_empty()) or (not cand and not hit_y(neg,"N_000",.18)):print("ERROR lobby omission");quit(5);return
   omission+=2
   if not hit_y(ray(w,Vector3(x,-.06,z),Vector3(x,-.025,z),4),"N_283",-.04):print("ERROR protected lobby bottom");quit(6);return
   var embedded=ray(w,Vector3(x,-.03,z),Vector3(x,-.015,z),16)
   if (cand and not embedded.is_empty()) or (not cand and not hit_y(embedded,"N_000",-.02)):print("ERROR duplicate deck underside");quit(7);return
   underside+=1
 for x in [0.1,3.,7.,11.25]:
  for z in [.1,.5,1.5,2.5,3.5,4.5,5.5,6.5,7.0,7.2,8.7]:
   if not hit_y(ray(w,Vector3(x,.24,z),Vector3(x,.15,z),16),"N_000",.18) or not hit_y(ray(w,Vector3(x,-.03,z),Vector3(x,-.015,z),16),"N_000",-.02):print("ERROR protected deck ",x," ",z);quit(8);return
   preserved+=2
 for x in [11.35,11.40,11.45,11.50]:
  for z in [7.15,7.5,8.2,8.7]:
   if not hit_y(ray(w,Vector3(x,.24,z),Vector3(x,.15,z),16),"N_000",.18) or not hit_y(ray(w,Vector3(x,-.03,z),Vector3(x,-.015,z),16),"N_000",-.02):print("ERROR protected side deck ",x," ",z);quit(9);return
   preserved+=2
 print("PASS deck notch ",mode," top_duplicate=",dup," lobby=",lobby," omission=",omission," protected_deck_faces=",preserved," underside=",underside)
 quit(0)

func load_glb(path:String):
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 var err=doc.append_from_file(path,state)
 if err!=OK: print("ERROR GLTFDocument load ",err);quit(99);return null
 return doc.generate_scene(state)
