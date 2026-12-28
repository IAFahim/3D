extends SceneTree
func gather(n:Node,a:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:a.append(n)
 for c in n.get_children():gather(c,a)
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0];var core=args[1]=="core"
 var model=load_glb("res://"+arm+".glb");root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=609:print("ERROR mesh count");quit(2);return
 var opt={}
 for n in JSON.parse_string(FileAccess.get_file_as_string("res://optional.json")):opt[str(n).substr(0,3)]=true
 for m in meshes:
  var id=str(m.name).substr(0,3);var b=StaticBody3D.new();b.name="N_"+id;m.add_child(b)
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
  if core and opt.has(id):b.collision_layer=2
 var actor=CharacterBody3D.new();actor.collision_layer=4;actor.collision_mask=1;actor.safe_margin=.0005;actor.floor_snap_length=.02;root.add_child(actor)
 var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79;var cs=CollisionShape3D.new();cs.shape=cap;actor.add_child(cs);actor.position=Vector3(10.7,1.076,6.6)
 await physics_frame;await physics_frame;var world=root.get_world_3d()
 var checks=0;var moves=0;var path=0.;var maxerr=0.;var owners={}
 for target in [10.7,12.1,10.7]:
  var initial=target==10.7 and moves==0
  while initial or absf(target-actor.position.x)>.00015:
   await physics_frame
   var old=actor.position;var v=clampf(target-old.x,-.01,.01);actor.velocity=Vector3(v*120.,-.24,0);actor.move_and_slide()
   if not initial:moves+=1;path+=absf(actor.position.x-old.x)
   initial=false
   if not actor.is_on_floor():print("ERROR floor state ",actor.position);quit(3);return
   for i in range(actor.get_slide_collision_count()):
    var h=actor.get_slide_collision(i)
    if str(h.get_collider().name) not in ["N_000","N_283","N_288"] or h.get_normal().y<.99:print("ERROR route collision ",h.get_collider().name," ",actor.position);quit(4);return
   var pos=actor.position;var foot=pos.y-.895
   var hit=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(pos.x,foot+.03,pos.z),Vector3(pos.x,foot-.03,pos.z),1,[actor.get_rid()]))
   if hit.is_empty() or str(hit.collider.name) not in ["N_000","N_283","N_288"] or absf(hit.position.y-.18)>.000005 or absf(foot-.18)>.003:print("ERROR ray ",hit);quit(5);return
   var name=str(hit.collider.name)
   if arm=="candidate" and pos.x>11.32001 and pos.x<11.51999 and name!="N_283":print("ERROR candidate owner ",name," ",pos);quit(5);return
   if pos.x>11.52001 and name!="N_288":print("ERROR landing owner ",name," ",pos);quit(5);return
   if pos.x<11.31999 and name!="N_000":print("ERROR lobby owner ",name);quit(5);return
   if absf(pos.z-6.6)>.001:print("ERROR drift");quit(6);return
   owners[name]=owners.get(name,0)+1;checks+=1;maxerr=maxf(maxerr,absf(foot-.18))
 if absf(path-2.8)>.01 or checks!=moves+1:print("ERROR path ",path);quit(7);return
 print("PASS deck crossing ",arm," ",args[1]," moves=",moves," support=",checks," path=",path," owners=",owners," max_foot=",maxerr," end=",actor.position);quit(0)

func load_glb(path:String):
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 var err=doc.append_from_file(path,state)
 if err!=OK: print("ERROR GLTFDocument load ",err);quit(99);return null
 return doc.generate_scene(state)
