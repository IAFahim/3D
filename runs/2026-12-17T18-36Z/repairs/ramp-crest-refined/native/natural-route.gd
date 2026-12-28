extends SceneTree
var variant=""
var mode=""
var actor:CharacterBody3D
var world:World3D
var shell:StaticBody3D
var counter:StaticBody3D
var ground:StaticBody3D
var moves=0
var checked=0
var removed=0
var maxgap=0.
var path=0.
var min_floor_normal=1.
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",variant," ",mode," ",reason," pos=",actor.position if actor else Vector3.ZERO," moves=",moves," support=",checked," path=",path," maxgap=",maxgap);quit(2)
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func load_scene(path:String):
 var doc=GLTFDocument.new();var state=GLTFState.new()
 if doc.append_from_file("res://"+path,state)!=OK:return null
 return doc.generate_scene(state)
func hit(x:float,z:float)->Dictionary:
 var excludes:Array[RID]=[]
 if actor:excludes.append(actor.get_rid())
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,.4,z),Vector3(x,-.015,z),1,excludes))
func h(z:float)->float:
 var ramp=.225*(3.58-z)/.99
 if z>3.58:return 0.
 if variant=="original":return (.2235 if z<2.59 else maxf(.2235,ramp)) if z<=2.75 else maxf(ramp,.186 if z<=2.765 else 0.)
 return .2235 if z<=2.5966 else maxf(ramp,.186 if z<=2.765 else 0.)
func surface():
 var lipmax=0.;var toerange=0.;var steps=0;var outside=0;var maxerr=0.
 for x in [-.45,-.25,0.,.25,.45]:
  for z in [3.57,3.40,3.20,3.0,2.90,2.80,2.77,2.767,2.763,2.751,2.749,2.70,2.65,2.598,2.595,2.591,2.588,2.55]:
   var r=hit(x,z)
   if r.is_empty() or r.collider!=shell:fail("surface ray");return
   var e=absf(r.position.y-h(z));maxerr=maxf(maxerr,e)
   if e>(.001 if z>2.76 and z<2.77 else .00025):fail("surface height "+str(z)+" "+str(r.position.y)+" expected "+str(h(z)));return
   if z>=2.8:toerange=maxf(toerange,e)
   steps+=1
  var a=hit(x,2.751);var b=hit(x,2.749);lipmax=maxf(lipmax,b.position.y-a.position.y)
 for x in [-3.,-.90,.90,3.]:
  for z in [2.749,2.70,2.65,2.59,2.55]:
   var r=hit(x,z)
   if r.is_empty() or r.collider!=shell or absf(r.position.y-.2235)>.00025:fail("outside preserved deck");return
   outside+=1
 if (variant=="candidate" and lipmax>.001) or (variant=="original" and lipmax<.034):fail("lip gate");return
 print("PASS surfaces ",variant," rays=",steps," outside=",outside," deck_jump_max=",lipmax," toe_max_error=",toerange," max_error=",maxerr);quit(0)
func support()->bool:
 var p=actor.position;var r=hit(p.x,p.z)
 if r.is_empty():
  if mode=="noramp" and p.z<3.58 and p.z>2.765:print("PASS missing ramp center support ",p," moves=",moves," prior=",checked," removed=",removed);quit(0);return false
  fail("center support lost");return false
 if r.collider!=shell and r.collider!=ground:fail("unexpected support "+str(r.collider.name));return false
 if not actor.is_on_floor():fail("native floor flag false");return false
 var gap=absf(p.y-.895-r.position.y)
 # Capsule on unchanged 1:4.4 slope has ~5.9mm center offset; allow ≤12mm (2×) on slope only.
 var limit=.012 if p.z>2.57 and p.z<3.72 else .003
 if gap>limit:fail("foot gap "+str(gap)+" at y="+str(r.position.y));return false
 if absf(r.position.y-h(p.z))>(.001 if p.z>2.76 and p.z<2.77 else .00025):fail("actual support height "+str(r.position.y));return false
 maxgap=maxf(maxgap,gap);checked+=1;return true
func walk(t:Vector2,negative:bool=false)->bool:
 while Vector2(actor.position.x,actor.position.z).distance_to(t)>.00015:
  await physics_frame
  var p=Vector2(actor.position.x,actor.position.z);var delta=t-p;var v=delta.limit_length(.01)
  actor.velocity=Vector3(v.x*120.,-.24,v.y*120.);actor.move_and_slide();moves+=1
  for i in range(actor.get_slide_collision_count()):
   var contact=actor.get_slide_collision(i);var n=contact.get_normal()
   if contact.get_collider()==counter and negative:print("PASS actual counter block ",variant," pos=",actor.position," moves=",moves," support=",checked);quit(0);return false
   if contact.get_collider() not in [shell,ground] or n.y<cos(actor.floor_max_angle):
    fail("actual nonfloor collision "+str(contact.get_collider().name)+" normal="+str(n)+" contact="+str(contact.get_position())+" shape="+str(contact.get_collider_shape_index()));return false
   min_floor_normal=minf(min_floor_normal,n.y)
  var now=Vector2(actor.position.x,actor.position.z);var adv=now-p;path+=adv.length()
  if not support():return false
  if adv.length()>.0107 or adv.dot(delta.normalized())<minf(.00002,delta.length()*.1):
   for j in range(actor.get_slide_collision_count()):
    var c=actor.get_slide_collision(j);print("CONTACT on progress failure ",c.get_collider().name," ",c.get_position()," normal=",c.get_normal())
   if negative:
    var probe=KinematicCollision3D.new()
    if actor.test_move(actor.global_transform,Vector3(v.x,0.,v.y),probe,.0002):
     print("DIAGNOSTIC next swept blocker ",probe.get_collider().name," ",probe.get_position()," normal=",probe.get_normal())
   fail("horizontal progress "+str(adv));return false
 if negative:fail("counter did not block");return false
 return true
func run():
 var args=OS.get_cmdline_user_args();variant=args[0];mode=args[1]
 var model=load_scene(variant+".glb");if model==null:fail("load shell");return
 root.add_child(model);world=root.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=8:fail("core count");return
 if mode in ["kit","kitcounter"]:
  var kit=load_scene("Trading.glb");if kit==null:fail("load kit");return
  root.add_child(kit);gather(kit,meshes)
 if meshes.size()!=(9 if mode in ["kit","kitcounter"] else 8):fail("total count");return
 for m in meshes:
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var sh=ConcavePolygonShape3D.new();sh.backface_collision=true;var raw=m.mesh.get_faces()
  if str(m.name).begins_with("Structural shell"):
   shell=b
   if mode=="noramp":
    var keep=PackedVector3Array();var lo=1992 if variant=="original" else 2008;var hi=1999 if variant=="original" else 2015
    for i in range(0,raw.size(),3):
     if i/3>=lo and i/3<=hi:
      for j in range(3):
       var q=m.global_transform*raw[i+j]
       if absf(absf(q.x)-.74)>.0002 or minf(absf(q.z-2.59),minf(absf(q.z-3.58),absf(q.z-2.5966)))>.0002 or minf(absf(q.y),minf(absf(q.y-.225),absf(q.y-.2235)))>.0002:fail("bad removed triangle "+str(i/3));return
      removed+=1
     else:keep.append(raw[i]);keep.append(raw[i+1]);keep.append(raw[i+2])
    raw=keep
  if str(m.name).begins_with("Two counters"):counter=b
  sh.set_faces(raw);var c=CollisionShape3D.new();c.shape=sh;b.add_child(c)
 if shell==null or (mode=="noramp" and removed!=(8 if variant=="original" else 8)):fail("ramp count");return
 if mode=="surface":
  await physics_frame;await physics_frame;surface();return
 if mode!="nograde":
  ground=StaticBody3D.new();ground.name="External_Grade";root.add_child(ground);ground.position=Vector3(0,-.05,3.91)
  var g=BoxShape3D.new();g.size=Vector3(2,.1,.68);var gc=CollisionShape3D.new();gc.shape=g;ground.add_child(gc)
 actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0002;actor.floor_snap_length=.025;root.add_child(actor);var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var c=CollisionShape3D.new();c.shape=cap;actor.add_child(c);actor.position=Vector3(0,.896,3.95)
 await physics_frame;await physics_frame
 actor.velocity=Vector3(0,-.25,0);actor.move_and_slide()
 if mode=="nograde":
  if not actor.is_on_floor():print("PASS no grade ",variant);quit(0);return
  fail("unexpected grade");return
 if not support():return
 if not await walk(Vector2(0,1.15)):return
 if not await walk(Vector2(2.5,1.15)):return
 if mode in ["kitcounter","corecounter"]:
  if not await walk(Vector2(2.5,.25),mode=="kitcounter"):return
  print("PASS corecounter crossing ",variant," moves=",moves," supports=",checked);quit(0);return
 if not await walk(Vector2(0,1.15)):return
 if not await walk(Vector2(0,3.95)):return
 print("PASS natural roundtrip ",variant," ",mode," moves=",moves," support=",checked," path=",path," maxgap=",maxgap," minnormal=",min_floor_normal," end=",actor.position);quit(0)
