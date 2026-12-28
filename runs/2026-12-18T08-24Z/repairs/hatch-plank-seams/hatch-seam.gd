extends SceneTree
var variant=""
var world:World3D
func _initialize():call_deferred("run")
func fail(reason):print("FAIL ",variant," ",reason);quit(2)
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func load_glb(path:String):
 var doc=GLTFDocument.new();var state=GLTFState.new()
 var err=doc.append_from_file("res://"+path,state)
 if err!=OK:fail("load "+path+" "+str(err));return null
 return doc.generate_scene(state)
func attach(m:MeshInstance3D,label:String,layer:int)->StaticBody3D:
 var b=StaticBody3D.new();b.name=label;b.collision_layer=layer;m.add_child(b)
 var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
 return b
func ray(leaf:Node3D,x:float,y:float,mask:int,ex:Array[RID]=[]):
 var a=leaf.to_global(Vector3(x,y,.05));var b=leaf.to_global(Vector3(x,y,-.03))
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,mask,ex))
func id(h):return "" if h.is_empty() else String(h.collider.name)
func collision_children(n:Node)->int:
 var c=1 if n is CollisionObject3D else 0
 for a in n.get_children():c+=collision_children(a)
 return c
func run():
 variant=OS.get_cmdline_user_args()[0];var candidate=variant=="candidate"
 var model=load_glb(variant+".glb");var proxy=load_glb("collision-proxy.glb")
 if model==null or proxy==null:return
 root.add_child(model);root.add_child(proxy);world=root.get_world_3d()
 var nodes:Array[MeshInstance3D]=[];gather(model,nodes)
 var prox:Array[MeshInstance3D]=[];gather(proxy,prox)
 if nodes.size()!=(20 if candidate else 19) or prox.size()!=17:fail("owner count");return
 var leaf:MeshInstance3D=null;var seam:MeshInstance3D=null;var physical:MeshInstance3D=null
 for m in nodes:
  if "storage hatch" in String(m.name) and "independent outward left hinge" in String(m.name):leaf=m
  if String(m.name).begins_with("H1 visual-only plank seam marks"):seam=m
 for m in prox:
  if String(m.name)=="H1_Leaf":physical=m
 if leaf==null or physical==null or (candidate and seam==null) or (not candidate and seam!=null):fail("leaf or seam");return
 if collision_children(model)!=0 or collision_children(proxy)!=0:fail("unexpected embedded physics");return
 if candidate and (seam.get_parent()!=leaf or not seam.transform.is_equal_approx(Transform3D.IDENTITY) or collision_children(seam)!=0):fail("child hierarchy/physics");return
 var pivot=Vector3(1.275,.993,.024)
 if not leaf.position.is_equal_approx(pivot) or not physical.position.is_equal_approx(pivot):fail("pivot");return
 var lv=attach(leaf,"Native_visual_leaf",1)
 var lp=attach(physical,"Native_proxy_leaf",2)
 # Temporary diagnostic ray body only; never exported or part of physical collision layer.
 var sv:StaticBody3D=null
 var ex:Array[RID]=[]
 if candidate:sv=attach(seam,"Native_seam_visual_diagnostic",4);ex.append(sv.get_rid())
 await physics_frame;await physics_frame
 var center=0;var omit=0;var adjacent=0;var handle=0;var pose_checks=0;var proxy_checks=0;var max_transform=0.0;var max_ray=0.0
 for deg in [0.,-45.,-90.]:
  leaf.basis=Basis(Vector3.UP,deg_to_rad(deg));physical.basis=Basis(Vector3.UP,deg_to_rad(deg))
  await physics_frame;await physics_frame
  if not leaf.global_transform.is_equal_approx(physical.global_transform):fail("visual/proxy world pose "+str(deg));return
  if candidate and (not seam.global_transform.is_equal_approx(leaf.global_transform) or not seam.transform.is_equal_approx(Transform3D.IDENTITY)):fail("child pose "+str(deg));return
  for x in [.227,.454,.681]:
   for y in [.12,.45,.80]:
    var expected=Vector3(x,y,.0065 if candidate else .006)
    var hit=ray(leaf,x,y,5)
    if id(hit)!=("Native_seam_visual_diagnostic" if candidate else "Native_visual_leaf"):fail("visual first "+str([deg,x,y,hit]));return
    var e=leaf.to_local(hit.position).distance_to(expected);max_ray=maxf(max_ray,e)
    if e>.0001:fail("visual local location "+str(e));return
    var p=ray(leaf,x,y,2)
    if id(p)!="Native_proxy_leaf" or physical.to_local(p.position).distance_to(Vector3(x,y,.006))>.0001:fail("physical leaf "+str(p));return
    proxy_checks+=1
    if candidate:
     var h=ray(leaf,x,y,5,ex)
     if id(h)!="Native_visual_leaf" or leaf.to_local(h.position).distance_to(Vector3(x,y,.006))>.0001:fail("omit visual "+str(h));return
     omit+=1
     var global_err=seam.to_global(expected).distance_to(leaf.to_global(expected));max_transform=maxf(max_transform,global_err)
     if global_err>.00001:fail("visual child parent drift");return
    center+=1
    for dx in [-.02,.02]:
     var q=ray(leaf,x+dx,y,5)
     if id(q)!="Native_visual_leaf" or leaf.to_local(q.position).distance_to(Vector3(x+dx,y,.006))>.0001:fail("adjacent "+str(q));return
     var pr=ray(leaf,x+dx,y,2)
     if id(pr)!="Native_proxy_leaf" or physical.to_local(pr.position).distance_to(Vector3(x+dx,y,.006))>.0001:fail("adjacent proxy");return
     adjacent+=1;proxy_checks+=1
  var hh=ray(leaf,.8525,.4465,5);var hp=ray(leaf,.8525,.4465,2)
  if id(hh)!="Native_visual_leaf" or id(hp)!="Native_proxy_leaf" or leaf.to_local(hh.position).distance_to(Vector3(.8525,.4465,.008))>.0001 or physical.to_local(hp.position).distance_to(Vector3(.8525,.4465,.008))>.0001:fail("handle");return
  handle+=1;proxy_checks+=1;pose_checks+=1
  print("POSE ",deg," pivot=",leaf.global_position," visual_proxy_match=true"," child_match=",candidate)
 # Remove diagnostic-only child body; true imported visual child retains zero collision nodes.
 if candidate:
  seam.remove_child(sv);sv.queue_free()
  if collision_children(seam)!=0:fail("unexpected child collider");return
 leaf.basis=Basis.IDENTITY;physical.basis=Basis.IDENTITY
 await physics_frame;await physics_frame
 if candidate:
  leaf.hide()
  if seam.is_visible_in_tree():fail("visual detach hide inheritance");return
  leaf.show()
  if not seam.is_visible_in_tree():fail("visual reset inheritance");return
 # Actual parent removal preserves child and excludes existing physical proxy in detached state.
 var lparent=leaf.get_parent();var pparent=physical.get_parent()
 var pose=leaf.global_transform
 lparent.remove_child(leaf);pparent.remove_child(physical)
 await physics_frame;await physics_frame
 if candidate and seam.is_inside_tree():fail("child remains in detached scene");return
 var absent=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(pose*Vector3(.227,.45,.05),pose*Vector3(.227,.45,-.03),3))
 if not absent.is_empty():fail("detached leaf ray still hit");return
 lparent.add_child(leaf);pparent.add_child(physical)
 await physics_frame;await physics_frame
 if candidate and (not seam.is_inside_tree() or not seam.global_transform.is_equal_approx(leaf.global_transform) or collision_children(seam)!=0):fail("reset child");return
 if id(ray(leaf,.227,.45,3)) not in ["Native_visual_leaf","Native_proxy_leaf"] or not leaf.global_transform.is_equal_approx(physical.global_transform):fail("reset leaf");return
 print("PASS ",variant," poses=",pose_checks," center_visual=",center," visual_omissions=",omit," adjacent=",adjacent," handle=",handle," proxy_rays=",proxy_checks," max_child_pose_error=",max_transform," max_visual_ray_error=",max_ray," detached_reset=1"," child_collision_nodes=0")
 quit(0)
