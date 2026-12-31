extends SceneTree
const UPPER := "Entry upper half riser"
const DECK := "Rain lane clear deck 0"
const PLINTH := "Lightwell plinth"
var arm:String
var space:PhysicsDirectSpaceState3D
var capsule := CapsuleShape3D.new()
var report:Dictionary
var failed:=false
func check(ok:bool, label:String):
 if not ok:
  failed=true
  push_error("ENTRY_PROOF "+label)
  quit(11)
  assert(ok,label)
func gather(n:Node, meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D: meshes.append(n)
 for c in n.get_children(): gather(c,meshes)
func load_glb(path:String)->Node:
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 check(doc.append_from_file(path,state)==OK,"actual glTF load "+path)
 var scene=doc.generate_scene(state)
 check(scene!=null,"actual glTF scene generation")
 root.add_child(scene)
 return scene
func ray_y(x:float,z:float,mask:int)->Dictionary:
 var q=PhysicsRayQueryParameters3D.create(Vector3(x,.7,z),Vector3(x,-.08,z),mask)
 q.hit_back_faces=true
 var h=space.intersect_ray(q)
 if h.is_empty():return {}
 return {"owner":String(h.collider.get_meta("owner")),"y":float(h.position.y),"normal_y":float(h.normal.y)}
func center(x:float,y:float,z:float)->Vector3:
 return Vector3(x,y+.896,z)
func query(p:Vector3,motion:Vector3=Vector3.ZERO)->PhysicsShapeQueryParameters3D:
 var q=PhysicsShapeQueryParameters3D.new()
 q.shape=capsule
 q.collision_mask=15
 q.margin=.0005
 q.transform=Transform3D(Basis.IDENTITY,p)
 q.motion=motion
 return q
func overlaps(p:Vector3)->bool:
 return not space.intersect_shape(query(p),32).is_empty()
func _initialize():call_deferred("run")
func run():
 var args=OS.get_cmdline_user_args()
 check(args.size()==1 and args[0] in ["stock","corrected"],"one arm")
 arm=args[0]
 var base=ProjectSettings.globalize_path("res://")
 var candidate_dir=base.path_join("..").simplify_path()
 var original_dir=candidate_dir.path_join("..").simplify_path()
 var path=(original_dir if arm=="stock" else candidate_dir).path_join("Aftabnagar-Exterior.glb")
 var kitpath=original_dir.path_join("Aftabnagar-Optional-Core.glb")
 var model=load_glb(path)
 var meshes:Array[MeshInstance3D]=[]
 gather(model,meshes)
 check(meshes.size()==1335,"exact exterior mesh count")
 var kit=load_glb(kitpath)
 gather(kit,meshes)
 check(meshes.size()==1424,"exact assembled mesh count")
 var selected_counts={UPPER:0,DECK:0,PLINTH:0}
 for m in meshes:
  var own=String(m.name)
  var c=CollisionShape3D.new()
  c.shape=m.mesh.create_trimesh_shape()
  check(c.shape!=null,"native actual triangle mesh "+own)
  c.shape.backface_collision=true
  var b=StaticBody3D.new()
  b.name="EntryProofCollider"
  b.set_meta("owner",own)
  b.collision_layer=2 if own==UPPER else (4 if own==DECK else (8 if own==PLINTH else 1))
  if own in selected_counts:selected_counts[own]+=1
  b.collision_mask=0
  m.add_child(b)
  b.add_child(c)
 check(selected_counts[UPPER]==1 and selected_counts[DECK]==1 and selected_counts[PLINTH]==1,"unique selected and protected plinth collider owners")
 capsule.radius=.28
 capsule.height=1.79
 await physics_frame
 await physics_frame
 space=root.get_world_3d().direct_space_state
 report={"arm":arm,"godot":Engine.get_version_info(),"source":path,"kit":kitpath,
  "exterior_owners":1335,"assembled_owners":meshes.size(),"selected_counts":selected_counts,
  "capsule":{"radius":.28,"height":1.79,"foot_gap":.001,"margin":.0005},"owner_rays":[],"grid":[],"route":[]}
 var samples:Array[Vector2]=[]
 for x in [1.55,1.9,2.35,2.8,3.18]:
  for z in [6.41,6.55,6.75,6.95,7.02]: samples.append(Vector2(x,z))
 for p in [Vector2(1.5,6.75),Vector2(3.21,6.75),Vector2(2.35,6.38),Vector2(2.35,7.035),Vector2(2.35,7.55)]:samples.append(p)
 for i in range(samples.size()):
  var p=samples[i]
  var a=ray_y(p.x,p.y,2)
  var d=ray_y(p.x,p.y,4)
  var expect_a=i<25 or i==28
  var expect_d=(i<25 and arm=="stock") or i in [25,26,27]
  check((not a.is_empty())==expect_a and (not d.is_empty())==expect_d,"owner ray membership "+str(i)+" actual="+str(a)+" "+str(d))
  if not a.is_empty():check(a.owner==UPPER and absf(a.y-.22)<=.000001,"upper step height")
  if not d.is_empty():check(d.owner==DECK and absf(d.y-.22)<=.000001,"concrete return height")
  report.owner_rays.append({"x":p.x,"z":p.y,"upper":a,"deck":d})
 # Dense local support and sampled capsule clearance, including both sides of
 # each step and the deck notch. Interior duplicate owner is not a distinct floor level.
 var clears=0
 var blocks=0
 var missing=0
 for ix in range(35):
  var x=1.50+ix*.05
  for iz in range(77):
   var z=6.15+iz*.025
   var h=ray_y(x,z,15)
   if h.is_empty():
    missing+=1
    report.grid.append([ix,iz,null,null])
    continue
   var blocked=overlaps(center(x,h.y,z))
   if blocked:blocks+=1
   else:clears+=1
   report.grid.append([ix,iz,h.y,blocked])
 check(clears>0 and blocks>0,"real clear and blocked capsule controls")
 report["grid_counts"]={"clear":clears,"blocked":blocks,"missing":missing}
 # Same local 2-step ingress/egress with explicit 110mm step lifts.
 # Unlike the existing 89-checkpoint controller, these are shape casts and
 # floor support at named standing waypoints, not walk/slide/controller proof.
 var way:Array[Vector3]=[center(2.35,0.,8.05),center(2.35,0.,7.99),
  center(2.35,.11,7.99),center(2.35,.11,7.40),center(2.35,.22,7.40),center(2.35,.22,6.10)]
 var endpoint_deck=ray_y(2.35,6.10,4)
 var endpoint_plinth=ray_y(2.35,6.10,8)
 check(not endpoint_deck.is_empty() and not endpoint_plinth.is_empty(),"retained endpoint exact two-owner support")
 check(endpoint_deck.owner==DECK and endpoint_plinth.owner==PLINTH and absf(endpoint_deck.y-.22)<=.000001 and absf(endpoint_plinth.y-.22)<=.000001 and endpoint_deck.normal_y>.999999 and endpoint_plinth.normal_y>.999999,"isolated endpoint owner height and normal")
 report["endpoint_exact_owner_pair"]={"deck":endpoint_deck,"plinth":endpoint_plinth}
 var supports=[0,1,3,5]
 for i in supports:
  var p=way[i]
  var h=ray_y(p.x,p.z,15)
  var expected=["Standalone street slice"] if i in [0,1] else (["Entry first half riser"] if i==3 else [DECK,PLINTH])
  check(not h.is_empty() and h.owner in expected and absf(h.y-(p.y-.896))<=.000001 and h.normal_y>.999999,"exact route support "+str(i)+" "+str(h))
  check(not overlaps(p),"route clear stand "+str(i))
  report.route.append({"type":"standing","waypoint":i,"position":[p.x,p.y,p.z],"support_y":h.y,"owner":h.owner})
 var n=0
 for backwards in [false,true]:
  for j in range(way.size()-1):
   var i=(way.size()-1-j) if backwards else j
   var k=i-1 if backwards else i+1
   var p=way[i]
   var to=way[k]
   check(not overlaps(p) and not overlaps(to),"sweep endpoints clear "+str(i)+" "+str(k))
   var cast=space.cast_motion(query(p,to-p))
   check(cast.size()==2 and cast[0]>.99999 and cast[1]>.99999,"local capsule sweep "+str(i)+" "+str(k)+" "+str(cast))
   report.route.append({"type":"cast","from":i,"to":k,"safe":float(cast[0]),"unsafe":float(cast[1])})
   n+=1
 check(n==10,"complete both directions")
 report["scope"]="Native Godot actual GLTFDocument scene and mesh triangle shape; 30 owner ray controls, dense local support and capsule-overlap masks, supported waypoint and explicit stepped capsule casts. No full dynamic walk/door/structural/lighting/performance claim."
 var out=FileAccess.open("res://"+arm+".json",FileAccess.WRITE)
 check(out!=null,"receipt output")
 out.store_string(JSON.stringify(report,"  ")+"\n")
 out.close()
 if failed:
  print("ENTRY_NATIVE_HOLD ",arm)
  quit(11)
  return
 print("ENTRY_NATIVE_PASS ",arm," owners=",meshes.size()," owner_rays=",samples.size()," grid=",report.grid_counts," route=",n," standing=",supports.size())
 quit(0)
