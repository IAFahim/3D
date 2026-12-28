extends SceneTree
const DECK="Native_Raised continuous pedestrian concourse"
const GLYPH="Native_Platform wayfinding raised numerals"
const PANEL="Native_Suspended numbered platform navigation panel"
const BAYS=[[-12.6,"",[[0,-12.6,3.248],[2,-12.6,3.363],[4,-12.6,3.478],[6,-12.6,3.593],[8,-12.6,3.708]]],[0.0,"_002",[[20,-.112,3.708],[22,0,3.708],[24,.112,3.708],[26,.112,3.593],[28,.112,3.478],[30,0,3.478],[32,-.112,3.478],[34,-.112,3.363],[36,-.112,3.248],[38,0,3.248],[40,.112,3.248]]],[12.6,"_004",[[64,12.488,3.708],[66,12.6,3.708],[68,12.712,3.708],[70,12.712,3.593],[72,12.712,3.478],[74,12.6,3.478],[76,12.712,3.363],[78,12.712,3.248],[80,12.6,3.248],[82,12.488,3.248]]]]
func glyph_name(index:int)->String:
 return GLYPH+("" if index==0 else "_%03d"%index)
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func cast(body:CharacterBody3D,p:Vector3,q:Vector3)->Dictionary:
 return body.get_world_3d().direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,1,[body.get_rid()]))
func owner(h:Dictionary)->String:
 return "" if h.is_empty() else str(h.collider.name)
func run():
 var args=OS.get_cmdline_user_args();var kit=args[0]=="kit";var omitted=args[1]=="removed"
 var model=load_glb(args[2]+".glb");root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=780:print("ERROR exterior count ",meshes.size());quit(2);return
 if kit:
  var furniture=load_glb("kit.glb");root.add_child(furniture);gather(furniture,meshes)
 if meshes.size()!=(910 if kit else 780):print("ERROR kit count");quit(2);return
 var glyphs={};var panels={}
 for bay in BAYS:
  panels[PANEL+bay[1]]=false
  for g in bay[2]:glyphs[glyph_name(g[0])]=false
 var dropped=0
 for m in meshes:
  var n="Native_"+str(m.name)
  if glyphs.has(n):
   if glyphs[n]:print("ERROR duplicate glyph",n);quit(3);return
   glyphs[n]=true
   if omitted:dropped+=1;continue
  if panels.has(n):panels[n]=true
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name=n;m.add_child(b);b.add_child(c)
 if glyphs.size()!=26 or glyphs.values().has(false) or panels.values().has(false) or dropped!=(26 if omitted else 0):print("ERROR identities ",glyphs," ",panels," dropped ",dropped);quit(3);return
 var total_checks=0;var hits=0
 for bay in BAYS:
  var lane:float=bay[0];var cap=CapsuleShape3D.new();cap.radius=.23;cap.height=1.79
  var shape=CollisionShape3D.new();shape.shape=cap
  var body=CharacterBody3D.new();root.add_child(body);body.add_child(shape)
  body.collision_layer=2;body.collision_mask=1;body.floor_snap_length=.025;body.safe_margin=.0005
  body.position=Vector3(lane,1.076,-5.5)
  var targets=[-5.5,-6.0,-6.3,-5.5];var leg=0;var checks=0;var bay_hits=0;var distance=0.0;var max_foot=0.0
  await physics_frame
  for tick in range(200):
   await physics_frame
   var prev=body.position;var target:float=targets[leg]
   body.velocity=Vector3(0,-.6,clampf((target-prev.z)*120.0,-1.2,1.2));body.move_and_slide()
   var p=body.position;var foot=p.y-.895;var h=cast(body,Vector3(p.x,foot+.03,p.z),Vector3(p.x,foot-.04,p.z))
   if owner(h)!=DECK or not body.is_on_floor() or absf(foot-.18)>.005 or absf(p.x-lane)>.005:print("ERROR support ",owner(h)," pos=",p);quit(4);return
   for i in range(body.get_slide_collision_count()):
    var col=body.get_slide_collision(i)
    if str(col.get_collider().name)!=DECK or col.get_normal().y<.95:print("ERROR body collision ",col.get_collider().name);quit(5);return
   checks+=1;max_foot=maxf(max_foot,absf(foot-.18));distance+=absf(p.z-prev.z)
   if absf(p.z-target)<.001:
    if leg<3:
     var eye=Vector3(p.x,foot+1.55,p.z)
     for g in bay[2]:
      var hit=cast(body,eye,Vector3(g[1],g[2],-9.109));var expected=PANEL+bay[1] if omitted else glyph_name(g[0])
      if owner(hit)!=expected:print("ERROR focus lane=",lane," z=",p.z," glyph=",g[0]," actual=",owner(hit)," expected=",expected);quit(6);return
      if hit.position.z> -9.05 or hit.position.z< -9.110:print("ERROR depth ",hit.position);quit(6);return
      bay_hits+=1
     print("STANCE x=",lane," eye=",eye," glyphs=",bay[2].size()," removed=",omitted)
    leg+=1
    if leg==4:break
  if leg!=4 or bay_hits!=3*bay[2].size() or absf(distance-1.6)>.02:print("ERROR roundtrip ",leg," distance=",distance);quit(7);return
  print("ROUNDTRIP x=",lane," checks=",checks," metres=",distance," max_foot=",max_foot," hits=",bay_hits);total_checks+=checks;hits+=bay_hits
  body.queue_free();await physics_frame
 if hits!=78:print("ERROR total ",hits);quit(8);return
 print("PASS kit=",kit," removed=",omitted," floor_checks=",total_checks," firsthits=",hits," omitted_colliders=",dropped);quit(0)

func load_glb(path:String):
 var doc=GLTFDocument.new()
 var state=GLTFState.new()
 var err=doc.append_from_file("res://"+path,state)
 if err!=OK: print("ERROR GLTFDocument load ",err);quit(99);return null
 return doc.generate_scene(state)
