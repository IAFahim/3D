extends SceneTree
var variant=""
var world:World3D
var owners:Dictionary={}
func _initialize():call_deferred("run")
func fail(reason):
 print("FAIL ",variant," ",reason);quit(2)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D and n.mesh:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func ray(a:Vector3,b:Vector3,mask:int,exclude:Array[RID]=[]):
 return world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(a,b,mask,exclude))
func run():
 variant=OS.get_cmdline_user_args()[0]
 var candidate=variant=="candidate"
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 var err=doc.append_from_file("res://"+variant+".glb",state)
 if err!=OK:fail("GLTFDocument load "+str(err));return
 var model=doc.generate_scene(state)
 if model==null:fail("GLTFDocument scene");return
 root.add_child(model);world=model.get_world_3d()
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=(19 if candidate else 18):fail("mesh count "+str(meshes.size()));return
 var labels={"Right raised woven gable 1":"gable1","Right raised woven gable 2":"gable2","Sealed raised plank floor":"floor","Continuous double-pitch bundled thatch structure":"roof","Right central gable timber batten":"batten"}
 for m in meshes:
  for key in labels:
   if String(m.name).begins_with(key):
    var kind=labels[key]
    var body=StaticBody3D.new();body.name="Native_"+kind;body.collision_layer=1 if kind.begins_with("gable") else (2 if kind=="batten" else (4 if kind=="roof" else 8));m.add_child(body)
    var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;body.add_child(c);owners[kind]=body
 if owners.size()!=(5 if candidate else 4):fail("owner mapping "+str(owners.keys()));return
 await physics_frame;await physics_frame
 var exclude:Array[RID]=[]
 if candidate:exclude.append(owners.batten.get_rid())
 var central=0;var side=0;var omitted=0
 for y in [1.0,1.5,2.0,2.5,2.90]:
  # Sample both halves of the seam, not the exact shared edge.
  for z in [-1.37,-1.33]:
   var a=Vector3(3.75,y,z);var b=Vector3(3.45,y,z);var expected=owners.gable2 if z<-1.35 else owners.gable1
   var h=ray(a,b,3)
   if h.is_empty() or h.collider!=(owners.batten if candidate else expected):fail("center "+str([y,z,h]));return
   if absf(h.position.x-(3.616 if candidate else 3.60))>.0001:fail("center x "+str(h.position));return
   central+=1
   if candidate:
    var old=ray(a,b,3,exclude)
    if old.is_empty() or old.collider!=expected or absf(old.position.x-3.6)>.0001:fail("omission "+str(old));return
    omitted+=1
  for z in [-1.415,-1.285]:
   var a=Vector3(3.75,y,z);var b=Vector3(3.45,y,z);var expected=owners.gable2 if z<-1.35 else owners.gable1
   var h=ray(a,b,3)
   if h.is_empty() or h.collider!=expected or absf(h.position.x-3.6)>.0001:fail("side "+str([y,z,h]));return
   side+=1
 var floor_hits=0;var roof_hits=0;var floor_embed=10.0;var roof_embed=10.0
 for x in [3.586,3.594,3.608]:
  for z in [-1.38,-1.365,-1.35,-1.335,-1.32]:
   var lo=Vector3(x,2.8,z);var hi=Vector3(x,3.2,z)
   var roof=ray(lo,hi,4)
   if roof.is_empty() or roof.collider!=owners.roof:fail("roof underside "+str([x,z,roof]));return
   var top=ray(hi,lo,2)
   if candidate:
    if top.is_empty() or top.collider!=owners.batten:fail("post top "+str([x,z,top]));return
    var gap=top.position.y-roof.position.y
    if gap<.0008 or gap>.0012:fail("roof embed "+str([x,z,gap]));return
    roof_embed=minf(roof_embed,gap)
    if not ray(hi,lo,2,exclude).is_empty():fail("roof omission");return
   elif not top.is_empty():fail("base false positive roof");return
   roof_hits+=1
   if x<3.6:
    lo=Vector3(x,.7,z);hi=Vector3(x,1.0,z)
    var floor=ray(hi,lo,8)
    if floor.is_empty() or floor.collider!=owners.floor or absf(floor.position.y-.824)>.0001:fail("floor "+str([x,z,floor]));return
    var bot=ray(lo,hi,2)
    if candidate:
     if bot.is_empty() or bot.collider!=owners.batten:fail("post bot");return
     var gap=floor.position.y-bot.position.y
     if gap<.0038 or gap>.0042:fail("floor embed "+str([x,z,gap]));return
     floor_embed=minf(floor_embed,gap)
     if not ray(lo,hi,2,exclude).is_empty():fail("floor omission");return
    elif not bot.is_empty():fail("base false positive floor");return
    floor_hits+=1
 print("PASS ",variant," mesh owners=",meshes.size()," central=",central," adjacent=",side," center omission=",omitted," roof=",roof_hits," floor=",floor_hits," roof embed m=",roof_embed if candidate else 0.0," floor embed m=",floor_embed if candidate else 0.0," contact omissions=",roof_hits+floor_hits if candidate else 0)
 quit(0)
