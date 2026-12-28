extends SceneTree
var world:World3D
var variant=""
func _initialize():call_deferred("run")
func fail(s):print("FAIL ",variant," ",s);quit(2)
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func load_glb(path:String):
 var doc=GLTFDocument.new();var state=GLTFState.new();var err=doc.append_from_file("res://"+path,state)
 if err!=OK:fail("load "+path);return null
 return doc.generate_scene(state)
func ray(x:float,z:float,y0:float,y1:float,mask:int,ex:Array[RID]=[]):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y0,z),Vector3(x,y1,z),mask,ex))
func id(h):return "" if h.is_empty() else String(h.collider.name)
func hit(h,name,height):return id(h)==name and absf(h.position.y-height)<.00002
func run():
 variant=OS.get_cmdline_user_args()[0];var candidate=variant=="candidate"
 var model=load_glb(variant+".glb");if model==null:return
 root.add_child(model);world=model.get_world_3d()
 var ms:Array[MeshInstance3D]=[];gather(model,ms)
 if ms.size()!=780:fail("mesh count");return
 var bodies={}
 for m in ms:
  var name=String(m.name);var key=""
  if name.begins_with("Raised continuous pedestrian concourse"):key="floor"
  if name.begins_with("Street-side wide terrace step 1"):key="upper_e" if name.ends_with("001") else "upper_w"
  if name.begins_with("Street-side wide terrace step 0"):key="lower_e" if name.ends_with("001") else "lower_w"
  if name.begins_with("Public accessible entry approach"):key="ramp"
  if key=="":continue
  var b=StaticBody3D.new();b.name="N_"+key;b.collision_layer=2 if key=="floor" else (4 if key.begins_with("upper") else (8 if key.begins_with("lower") else 16));m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c);bodies[key]=b
 if bodies.size()!=6:fail("owner map "+str(bodies.keys()));return
 await physics_frame;await physics_frame
 var dup=0;var support=0;var omit=0;var outside=0;var lower=0;var underside=0;var ramp=0
 for side in [-1,1]:
  var key="upper_w" if side<0 else "upper_e";var lowkey="lower_w" if side<0 else "lower_e";var label="N_"+key
  for x0 in [2.5,5.,10.,15.,18.5]:
   var x=side*x0
   for z in [9.391,9.395,9.399]:
    var f=ray(x,z,.30,.10,2);var s=ray(x,z,.30,.10,4)
    if not hit(f,"N_floor",.18) or (candidate and not s.is_empty()) or (not candidate and not hit(s,label,.18)):fail("duplicate "+str([x,z,f,s]));return
    if not s.is_empty():dup+=1
    support+=1
    var ex1:Array[RID]=[bodies[key].get_rid()];var ex2:Array[RID]=[bodies.floor.get_rid()]
    if not hit(ray(x,z,.3,.1,6,ex1),"N_floor",.18):fail("step omitted");return
    var neg=ray(x,z,.3,.1,6,ex2)
    if (candidate and not neg.is_empty()) or (not candidate and not hit(neg,label,.18)):fail("floor omitted");return
    omit+=2
    var bottom=ray(x,z,-.06,.015,2);var stepbottom=ray(x,z,-.015,.015,4)
    if not hit(bottom,"N_floor",-.03) or (candidate and not stepbottom.is_empty()) or (not candidate and not hit(stepbottom,label,0.)):fail("underside overlap");return
    underside+=1
   if not hit(ray(x,9.385,.30,.10,2),"N_floor",.18) or not ray(x,9.385,.30,.10,4).is_empty():fail("inside control");return
   if not ray(x,9.41,.30,.10,2).is_empty() or not hit(ray(x,9.41,.30,.10,4),label,.18):fail("outside control");return
   outside+=2
   if not hit(ray(x,9.90,.20,.05,8),"N_"+lowkey,.09):fail("lower step");return
   lower+=1
 # Actual central ramp top has slope. Verify ray identity and height, compare against baseline/candidate log.
 for z in [9.5,10.,10.5,11.,11.5]:
  var h=ray(0,z,.3,-.02,16)
  if id(h)!="N_ramp":fail("central ramp");return
  print("RAMP ",z," ",h.position.y);ramp+=1
 print("PASS ",variant," duplicate=",dup," floor=",support," omissions=",omit," outside=",outside," lower=",lower," underside=",underside," ramp=",ramp)
 quit(0)
