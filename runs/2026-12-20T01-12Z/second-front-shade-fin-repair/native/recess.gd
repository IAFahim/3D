extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func ray(w:World3D,a:Vector3,b:Vector3,mask:int,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func hit_y(h:Dictionary,name:String,y:float)->bool:return owner(h)==name and absf(h.position.y-y)<.000005
func hit_z(h:Dictionary,name:String,z:float)->bool:return owner(h)==name and absf(h.position.z-z)<.000005
func run():
 var mode=OS.get_cmdline_user_args()[0];var cand=mode=="candidate";var model=load("res://"+mode+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=609:print("ERROR mesh count");quit(2);return
 var bodies={};var options={}
 for n in JSON.parse_string(FileAccess.get_file_as_string("res://optional.json")):options[str(n).substr(0,3)]=true
 for m in meshes:
  var id=str(m.name).substr(0,3);var b=StaticBody3D.new();b.name="N_"+id;m.add_child(b);bodies[id]=b
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if id=="283":b.collision_layer=5
  elif id=="288":b.collision_layer=9
 await physics_frame;await physics_frame;var w=root.get_world_3d()
 var topdup=0;var reardup=0;var floorchecks=0;var underside=0;var omission=0
 for i in range(13):
  for j in range(9):
   var x=lerpf(11.57,15.13,float(i)/12.);var z=lerpf(5.67,7.05,float(j)/8.)
   var a=Vector3(x,.24,z);var b=Vector3(x,.15,z)
   var old=ray(w,a,b,4);var step=ray(w,a,b,8)
   if not hit_y(step,"N_288",.18) or (cand and not old.is_empty()) or (not cand and not hit_y(old,"N_283",.18)):print("ERROR top duplicate ",x," ",z," ",owner(old)," ",owner(step));quit(3);return
   if not old.is_empty():topdup+=1
   var recess=ray(w,a,Vector3(x,-.01,z),4)
   if not hit_y(recess,"N_283",0. if cand else .18):print("ERROR recess height ",recess);quit(4);return
   var bot=ray(w,Vector3(x,-.06,z),Vector3(x,-.02,z),4)
   if not hit_y(bot,"N_283",-.04):print("ERROR lower plane ",bot);quit(4);return
   underside+=1
   var ex1:Array[RID]=[bodies["288"].get_rid()];var ex2:Array[RID]=[bodies["283"].get_rid()]
   var omitstep=ray(w,a,b,12,ex1);var omitlobby=ray(w,a,b,12,ex2)
   if (cand and not omitstep.is_empty()) or (not cand and not hit_y(omitstep,"N_283",.18)) or not hit_y(omitlobby,"N_288",.18):print("ERROR omission");quit(5);return
   omission+=2;floorchecks+=1
 for i in range(13):
  var x=lerpf(11.57,15.13,float(i)/12.)
  for y in [.025,.075,.125,.175]:
   var a=Vector3(x,y,7.15);var b=Vector3(x,y,7.05)
   var lobby=ray(w,a,b,4);var step=ray(w,a,b,8)
   if not hit_z(step,"N_288",7.1) or (cand and not lobby.is_empty()) or (not cand and not hit_z(lobby,"N_283",7.1)):print("ERROR rear ",x," ",y," ",owner(lobby)," ",owner(step));quit(6);return
   if not lobby.is_empty():reardup+=1
  if not hit_z(ray(w,Vector3(x,-.02,7.15),Vector3(x,-.02,7.05),4),"N_283",7.1):print("ERROR lower rear");quit(6);return
 var outside=0
 for i in range(13):
  var x=lerpf(11.35,15.16,float(i)/12.)
  for z in [-.7,0.5,2.,4.,5.57]:
   if not hit_y(ray(w,Vector3(x,.24,z),Vector3(x,.15,z),4),"N_283",.18):print("ERROR protected lobby ");quit(7);return
   outside+=1
 for x in [11.35,11.43,11.50,15.185]:
  for z in [5.67,6.35,7.05]:
   if not hit_y(ray(w,Vector3(x,.24,z),Vector3(x,.15,z),4),"N_283",.18):print("ERROR protected side strip ",x," ",z);quit(7);return
   outside+=1
 print("PASS recess ",mode," top_duplicate=",topdup," rear_duplicate=",reardup," landing=",floorchecks," lobby_outside=",outside," bottom=",underside," omission=",omission," lower_rear=13")
 quit(0)
