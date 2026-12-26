extends SceneTree

const SOLID := 1
const SUPPORT := 4
const RADIUS := .30
const HEIGHT := 1.80
const STRIDE := .030
const CLEAR := .012
const MAX_RISE := .190
const MAX_DROP := .198
const SOURCE_SHA := "7cf7a7ff80f3b08e96ca0b103abdec1b8ad5a438d142ad044099bedd128a772c"
var world:Node3D
var runner:CharacterBody3D
var proof:={"scope":"native headless game movement only","errors":[],"stock_meshes":711}
var wanted:Dictionary
var report_path:String
var include_kit:=false
var closed_leaf:=false
# Sole owner of the exact signed staircase transit. A phase is an ordinary
# physically swept game step, not support claimed under a lifted capsule.
const STEP_LEAD := RADIUS + .012
const STEP_TRAVEL_LIMIT := RADIUS + .039
const LOW_DELTA := .1725
const LANE_X := -2.100
var phase:Dictionary={}
var stair_level:=0
var ascent_settled:Array[int]=[]
var descent_settled:Array[int]=[]

func _initialize()->void: call_deferred("run")

func need(b:bool,s:String)->void:
 if not b:proof.errors.append(s)

func xyz(p:Vector3)->Array:return [p.x,p.y,p.z]
func flat(p:Vector3)->Vector2:return Vector2(p.x,p.z)
func name_of(n:Node)->String:return String(n.name).to_lower().replace("_"," ")
func floor_role(n:String)->bool:
 return n=="compact char grade" or n=="south path apron" or n=="west staircase arrival extension" or n=="continuous classroom and gallery structural deck" or n.begins_with("west stair solid tread ")
func out()->void:
 var f:=FileAccess.open(report_path,FileAccess.WRITE)
 if f:
  f.store_string(JSON.stringify(proof,"  ")+"\n");f.close()
func collect(n:Node,all:Array)->void:
 if n is MeshInstance3D and n.mesh:all.append(n)
 for child in n.get_children():collect(child,all)

func configure(exclusion:String)->bool:
 if is_instance_valid(world):
  world.queue_free()
  for i in 3:await physics_frame
 world=Node3D.new()
 root.add_child(world)
 var doc:=GLTFDocument.new()
 var st:=GLTFState.new()
 if doc.append_from_file(ProjectSettings.globalize_path("res://Chars-Exterior.glb"),st)!=OK:return false
 var asset:=doc.generate_scene(st)
 world.add_child(asset)
 var source:Array=[]
 collect(asset,source)
 if source.size()!=711:return false
 var cut:Array=[]
 var floor_count:=0
 var west:=0
 var east:=0
 var exact_treads:=0
 var door_owner:=0
 for n in source:
  var role:=name_of(n)
  var bound:AABB=n.global_transform*n.get_aabb()
  var left:bool=role.begins_with("independent west stair side rail") and bound.get_center().x< -2.
  var right:bool=role.begins_with("independent west stair side rail") and bound.get_center().x> -2.
  west+=int(left);east+=int(right)
  exact_treads+=int(role.begins_with("west stair solid tread "))
  door_owner+=int(role.begins_with("room 1 main opening operable leaf"))
  if (left and exclusion=="west-guard") or (role=="west stair solid tread 08" and exclusion=="tread-08"):
   cut.append(String(n.name))
   continue
  var b:=StaticBody3D.new()
  b.name=n.name
  b.collision_layer=SOLID|(SUPPORT if floor_role(role) else 0)
  b.collision_mask=0
  floor_count+=int(floor_role(role))
  var c:=CollisionShape3D.new()
  c.shape=n.mesh.create_trimesh_shape()
  c.shape.backface_collision=false
  b.add_child(c);world.add_child(b)
  b.global_transform=n.global_transform
  if closed_leaf and role.begins_with("room 1 main opening operable leaf"):
   var hinge=Vector3(.565,2.787,-.10)
   var rot=Basis(Vector3.UP,deg_to_rad(-100.0))
   b.global_transform=Transform3D(rot,hinge-rot*hinge)*b.global_transform
 proof[exclusion+"_owners"]={"source":source.size(),"colliders":source.size()-cut.size(),"omitted":cut,"original_west_rails":west,"original_east_rails":east,"original_treads":exact_treads,"open_room1_leaf":door_owner,"floor_ray_owners":floor_count}
 if west!=11 or east!=11 or exact_treads!=16 or door_owner!=1 or cut.size()!=(11 if exclusion=="west-guard" else 1 if exclusion=="tread-08" else 0):return false
 if include_kit:
  if FileAccess.get_sha256("res://Chars-Optional-Classroom.glb")!="e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58":return false
  var kd:=GLTFDocument.new()
  var ks:=GLTFState.new()
  if kd.append_from_file(ProjectSettings.globalize_path("res://Chars-Optional-Classroom.glb"),ks)!=OK:return false
  var ka:=kd.generate_scene(ks)
  world.add_child(ka)
  var kit:Array=[]
  collect(ka,kit)
  if kit.size()!=78:return false
  for kn in kit:
   var kb:=StaticBody3D.new()
   kb.name=kn.name;kb.collision_layer=SOLID;kb.collision_mask=0
   var kc:=CollisionShape3D.new();kc.shape=kn.mesh.create_trimesh_shape();kc.shape.backface_collision=false
   kb.add_child(kc);world.add_child(kb);kb.global_transform=kn.global_transform
  proof.optional_owners=kit.size()
 else:proof.optional_owners=0
 proof.closed_leaf_static_control=closed_leaf
 for i in 3:await physics_frame
 return true

func floor_at(x:Vector2,y:float,above:float=.30,under:float=.32)->Dictionary:
 var a:=Vector3(x.x,y+above,x.y)
 var b:=Vector3(x.x,y-under,x.y)
 var q:=PhysicsRayQueryParameters3D.create(a,b,SUPPORT)
 return world.get_world_3d().direct_space_state.intersect_ray(q)

func spawn(x:Vector2)->bool:
 if is_instance_valid(runner):
  runner.queue_free();await physics_frame
 phase.clear()
 stair_level=0
 ascent_settled.clear();descent_settled.clear()
 runner=CharacterBody3D.new()
 runner.name="TrustedRouteCapsule"
 runner.collision_layer=2
 runner.collision_mask=SOLID
 runner.safe_margin=.0003
 var g:=CapsuleShape3D.new()
 g.radius=RADIUS
 g.height=HEIGHT
 var c:=CollisionShape3D.new()
 c.shape=g
 c.position.y=HEIGHT*.5
 runner.add_child(c);world.add_child(runner)
 var hit:=floor_at(x,0.)
 if hit.is_empty():return false
 runner.position=Vector3(x.x,hit.position.y+.017,x.y)
 await physics_frame
 var settle:=runner.move_and_collide(Vector3.DOWN*.032,false,.0003,false)
 return settle!=null and settle.get_normal().y>.65

func blocker(k:KinematicCollision3D)->String:
 return String(k.get_collider().name) if k!=null and is_instance_valid(k.get_collider()) else ""

func tread(n: String)->int:
 var t:=n.to_lower().replace("_"," ")
 return int(t.get_slice(" ",t.get_slice_count(" ")-1)) if t.begins_with("west stair solid tread ") else -1

func is_lane(at:Vector3,d:Vector2)->bool:
 return absf(at.x-LANE_X)<.006 and absf(d.x)<.0005 and at.z>=2.17 and at.z<=7.76

func failed(why:String, near:Array, extra:Dictionary={})->Dictionary:
 var out={"ok":false,"why":why,"near":near,"stair_level":stair_level}
 out.merge(extra)
 return out

func clear_sweep(motion:Vector3,stage:String)->Dictionary:
 var k:=runner.move_and_collide(motion,false,.0003,false)
 return {} if not k else failed("actual "+stage+" collision",[blocker(k)],{"normal":xyz(k.get_normal())})

func evidenced_next(next:Vector2,d:Vector2,y:float,n:int)->Dictionary:
 # Every ray hit must be the exact next authored owner, and the difference
 # must be a single original low rise. The maximum lead is capsule radius + 12 mm.
 for i in 17:
  var lead:=minf(STEP_LEAD,float(i)*.0195)
  var f:=floor_at(next+d*lead,y)
  if not f.is_empty() and f.normal.y>.70 and tread(String(f.collider.name))==n and absf(float(f.position.y)-float(n)*LOW_DELTA)<.003:
   return {"owner":String(f.collider.name),"y":f.position.y,"lead_m":lead,"projected":xyz(f.position)}
 return {}

func settle_now(m:Vector3,semantic:String)->Dictionary:
 var k:=runner.move_and_collide(m,false,.0003,false)
 if not k or k.get_normal().y<.68:return failed("actual "+semantic+" is not upward floor support",[blocker(k)],{"normal":xyz(k.get_normal()) if k else []})
 return {"ok":true,"support":blocker(k),"normal":xyz(k.get_normal())}

func finish_record(initial:Transform3D, ray:Dictionary, owner:String, lift:float, grounded:bool, description:String, event:Dictionary={})->Dictionary:
 var actual:=runner.position
 var at:={"ok":true,"grounded":grounded,"support":owner,"ray_owner":String(ray.collider.name) if not ray.is_empty() else "",
  "actual":xyz(actual),"stride":flat(actual).distance_to(flat(initial.origin)),"lift":lift,
  "foot_disagreement_m":actual.y-float(ray.position.y) if not ray.is_empty() else null,
  "phase":description,"level":stair_level}
 at.merge(event)
 return at

func conditional_phase(initial:Transform3D, side:Vector3, ray:Dictionary, begin_lift:float=0.)->Dictionary:
 var at:=initial.origin
 var delta:=Vector2(side.x,side.z)
 var q:Dictionary=phase
 var target_y:float=q.y
 var dest:int=q.dest
 var direction:int=q.direction
 var sign_ok:=is_lane(at,delta) and delta.y*float(direction)>.00001
 if not sign_ok:
  return failed("step direction/centerline changed while lifted",[q.owner])
 var horizontal_test:=KinematicCollision3D.new()
 if runner.test_move(runner.global_transform,side,horizontal_test,.0003,false):
  return failed("phase physical lateral obstruction",[blocker(horizontal_test),q.owner],
   {"normal":xyz(horizontal_test.get_normal()),"phase":q.kind})
 var swept:=clear_sweep(side,"phase lateral")
 if not swept.is_empty():return swept
 q.travel+=delta.length()
 if q.travel>STEP_TRAVEL_LIMIT:
  return failed("bounded phase exhausted before actual tread support",[q.owner],{"travel_m":q.travel})
 var live_tread:bool=not ray.is_empty() and (tread(String(ray.collider.name))==dest or (dest==0 and String(ray.collider.name)=="Compact char grade"))
 var to_lower:=Vector3.DOWN*(MAX_DROP+CLEAR+.008)
 var down_test:=KinematicCollision3D.new()
 var has_floor:=runner.test_move(runner.global_transform,to_lower,down_test,.0003,false)
 var down_owner:=blocker(down_test)
 var correct_owner:bool=down_owner==q.owner
 if live_tread and has_floor and down_test.get_normal().y>=.68 and correct_owner:
  var k:=settle_now(to_lower,"same-owner phase settle")
  if not k.ok:return k
  if absf(runner.position.y-target_y)>.008:
   return failed("phase settled at wrong authored height",[k.support,q.owner],{"settle_y":runner.position.y,"intended_y":target_y})
  stair_level=dest
  if direction<0:ascent_settled.append(dest)
  else:descent_settled.append(dest)
  var event={"settled_tread":dest,"phase_travel_m":q.travel,"phase_start":q.start,
   "phase_direction":direction,"target_owner":q.owner,"target_y":target_y,"admission_lead_m":q.admission_lead_m}
  phase.clear()
  return finish_record(initial,ray,k.support,begin_lift,true,"landed certified tread",event)
 if direction<0 and (not ray.is_empty()) and tread(String(ray.collider.name))>dest:
  return failed("ascent skipped intended tread center",[q.owner,String(ray.collider.name)])
 if direction>0 and not ray.is_empty():
  var seen:=tread(String(ray.collider.name))
  if dest>0 and (seen<dest and seen>=0 or seen<0 and float(ray.position.y)<target_y-.020):
   return failed("descent passed expected lower tread without upward support",[q.owner,String(ray.collider.name)])
 return finish_record(initial,ray,"",begin_lift,false,"bounded fully swept transfer",
  {"pending_tread":dest,"phase_travel_m":q.travel,"target_owner":q.owner,"phase_direction":direction})

func advance(delta:Vector2)->Dictionary:
 var initial:=runner.global_transform
 var pos:=initial.origin
 var y:=pos.y
 var next:=flat(pos)+delta
 var ray:=floor_at(next,y)
 var side:=Vector3(delta.x,0,delta.y)
 if not phase.is_empty():
  return conditional_phase(initial,side,ray)
 if ray.is_empty() or ray.normal.y<.70:
  return failed("missing walkable ray support",[],{"target":[next.x,next.y]})
 var support_y:float=ray.position.y
 var support_name:=String(ray.collider.name)
 var gain:=support_y-y
 var lift:=maxf(0.,gain)+CLEAR
 var probe:=KinematicCollision3D.new()
 var aligned:=is_lane(pos,delta)
 # During a descent hold the elevated, fully collision-checked body until
 # the lower tread offers an upward native shape contact. Never land on a
 # glancing edge, never let the center skip the lower signed support.
 if aligned and delta.y>0.0 and stair_level>0 and gain<-.080:
  var n:=stair_level-1
  if (tread(support_name)!=n and not (n==0 and support_name=="Compact char grade")) or absf(support_y-float(n)*LOW_DELTA)>.006 or gain< -MAX_DROP-.001:
   return failed("descending center ray did not find consecutive lower tread",[support_name],{"gain_m":gain})
  if runner.test_move(initial,Vector3.UP*CLEAR,probe,.0003,false):
   return failed("physical head clearance starting descent",[blocker(probe),support_name])
  var lifted:=clear_sweep(Vector3.UP*CLEAR,"descent clearance")
  if not lifted.is_empty():return lifted
  phase={"kind":"descent","direction":1,"dest":n,"owner":support_name,"y":support_y,"start":xyz(pos),"travel":0.,"admission_lead_m":0.}
  return conditional_phase(initial,side,ray,CLEAR)
 if gain>MAX_RISE+.001 or gain< -MAX_DROP-.001:
  return failed("unsupported height between authored treads",[support_name],{"rise":gain})
 var pre:=initial.translated(Vector3.UP*lift)
 var lat:=runner.test_move(pre,side,probe,.0003,false)
 var lat_owner:=blocker(probe) if lat else ""
 var down_q:=KinematicCollision3D.new()
 var down_contact:=runner.test_move(pre.translated(side),Vector3.DOWN*(lift+MAX_DROP+CLEAR),down_q,.0003,false) if not lat else false
 var down_owner:=blocker(down_q) if down_contact else ""
 var exact_next:=stair_level+1
 var low_contact:=down_contact and down_q.get_normal().y<.68 and tread(down_owner)==exact_next
 var expected_step:=tread(support_name)==exact_next and gain>.085
 var side_step:=lat and tread(lat_owner)==exact_next
 if aligned and delta.y<0.0 and exact_next<=16 and (low_contact or expected_step or side_step):
  var h:=evidenced_next(next,delta.normalized(),y,exact_next)
  if h.is_empty():
   return failed("radius-aware probe found no next single authored tread",[lat_owner,down_owner,support_name],{"expected_tread":exact_next,"lead_bound_m":STEP_LEAD})
  var rise:float=h.y-y
  if rise<.070 or rise>MAX_RISE+.001:
   return failed("next authored surface not a single low rise",[h.owner],{"measured_rise":rise})
  lift=rise+CLEAR
  if runner.test_move(initial,Vector3.UP*lift,probe,.0003,false):
   return failed("physical head clearance on real step-up",[blocker(probe),h.owner])
  var raised:=clear_sweep(Vector3.UP*lift,"phase rise")
  if not raised.is_empty():return raised
  phase={"kind":"ascent","direction":-1,"dest":exact_next,"owner":h.owner,"y":h.y,"start":xyz(pos),"travel":0.,"admission_lead_m":h.lead_m}
  return conditional_phase(initial,side,ray,lift)
 if lat:
  return failed("physical lateral obstruction",[lat_owner],{"normal":xyz(probe.get_normal()),"target":[next.x,next.y]})
 if not down_contact or down_q.get_normal().y<.68:
  return failed("ordinary path lacks upward floor support",[down_owner,support_name],{"support_y":support_y})
 if runner.test_move(initial,Vector3.UP*lift,probe,.0003,false):
  return failed("physical head clearance",[blocker(probe)])
 var up:=clear_sweep(Vector3.UP*lift,"flat lift")
 if not up.is_empty():return up
 var hori:=clear_sweep(side,"flat lateral")
 if not hori.is_empty():return hori
 var down:=settle_now(Vector3.DOWN*(lift+MAX_DROP+CLEAR),"ordinary settle")
 if not down.ok:return down
 if absf(runner.position.y-support_y)>.022:return failed("ordinary foot and center-ray floor disagree",[down.support,support_name],{"error_m":runner.position.y-support_y})
 return finish_record(initial,ray,down.support,lift,true,"settled ordinary route")

func walk(points:Array,tag:String)->Dictionary:
 var seq:Array=[]
 var land:Array=[]
 var error:={}
 var total:=0.
 var peak:=0.
 var max_lift:=0.
 var max_height:=0.0
 var contacted:={}
 var grounded:=0
 var airborne:=0
 var landings:Array=[]
 for target_raw in points:
  var target:=Vector2(target_raw[0],target_raw[1])
  var reached:=false
  for i in 800:
   var diff:=target-flat(runner.position)
   if diff.length()<=.001:
    reached=true
    break
   await physics_frame
   var b:=advance(diff.limit_length(STRIDE))
   if not b.ok:
    error=b;error.at=xyz(runner.position);error.wanted=[target.x,target.y];break
   seq.append(b)
   if b.grounded:
    grounded+=1
    contacted[b.support]=contacted.get(b.support,0)+1
   else:airborne+=1
   if b.has("settled_tread"):landings.append(b)
   total+=b.stride
   peak=maxf(peak,b.stride)
   max_lift=maxf(max_lift,b.lift)
   max_height=maxf(max_height,runner.position.y)
   if b.stride<.0002:
    error={"why":"continuous mover stalled","at":xyz(runner.position),"near":[]};break
  if reached and not phase.is_empty():
   reached=false
   error={"why":"waypoint ended during unsettled body phase","near":[phase.owner],"at":xyz(runner.position)}
  land.append({"target":[target.x,target.y],"arrival":xyz(runner.position),"reached":reached})
  if not reached: break
 return {"scope":tag,"error":error,"target_count":points.size(),"arrivals":land,
  "samples":seq,"contacts":contacted,"count":seq.size(),"grounded":grounded,"airborne_bounded":airborne,"landings":landings,"total_m":total,"max_move_m":peak,"max_lift_m":max_lift,"max_foot_height_m":max_height,
  "success":error.is_empty() and land.size()==points.size() and land.back().reached}

# New bounded integration only. Original exact stair mover preserved.
# A single runner is handed from stair policy to grounded native flat travel
# and back. No pose assignment after original spawn.
func hit_rows()->Array:
 var hits=[]
 for n in runner.get_slide_collision_count():
  var k:=runner.get_slide_collision(n)
  hits.append({"owner":blocker(k),"normal":xyz(k.get_normal()),"point":xyz(k.get_position())})
 return hits

func acquire_floor()->Dictionary:
 var start:=runner.position
 var seq:Array=[]
 for i in 5:
  await physics_frame
  runner.velocity=Vector3(0,-.5,0)
  runner.move_and_slide()
  var ray:=floor_at(flat(runner.position),runner.position.y)
  var row={"pos":xyz(runner.position),"floor":runner.is_on_floor(),"hits":hit_rows(),"ray_owner":String(ray.collider.name) if not ray.is_empty() else ""}
  seq.append(row)
  if flat(start).distance_to(flat(runner.position))>.0005:return {"success":false,"why":"planar movement during support acquisition","samples":seq}
  for hit in row.hits:
   if hit.normal[1]<.65:return {"success":false,"why":"nonfloor hit during acquisition","samples":seq}
  if runner.is_on_floor() and not ray.is_empty() and ray.normal.y>.70:
   if runner.position.y<ray.position.y-.0003:return {"success":false,"why":"foot below support after acquisition","samples":seq}
   return {"success":true,"samples":seq}
 return {"success":false,"why":"native grounding unavailable","samples":seq}

func move_local(target:Vector2)->Dictionary:
 var seq:Array=[]
 for step in 250:
  var before:=runner.position
  var planar:=target-flat(before)
  if planar.length()<=.0005:return {"success":true,"samples":seq,"arrival":xyz(before)}
  var direction:=planar.limit_length(STRIDE)*60.0
  runner.velocity=Vector3(direction.x,-.5,direction.y)
  runner.move_and_slide()
  var support:=floor_at(flat(runner.position),runner.position.y)
  var row={"pos":xyz(runner.position),"stride":flat(runner.position).distance_to(flat(before)),"vertical":runner.position.y-before.y,"floor":runner.is_on_floor(),"hits":hit_rows(),"ray_owner":String(support.collider.name) if not support.is_empty() else "","ray_y":support.position.y if not support.is_empty() else -999.}
  seq.append(row)
  if row.stride>.0302 or row.stride<.0001:return {"success":false,"reason":"movement bound or stall","samples":seq}
  if support.is_empty() or support.normal.y<.70 or not runner.is_on_floor():return {"success":false,"reason":"unsupported motion","samples":seq}
  if absf(runner.position.y-support.position.y)>.022:return {"success":false,"reason":"foot disagrees with support","samples":seq}
  for hit in row.hits:
   if hit.normal[1]<.65:return {"success":false,"reason":"nonfloor collision","samples":seq}
  await physics_frame
 return {"success":false,"reason":"local step cap","samples":seq}

func stop_join(why:String)->void:
 proof.joined_success=false
 proof.joined_failure=why
 proof.final_position=xyz(runner.position) if is_instance_valid(runner) else []
 out()
 print("CHAR_JOINED_HOLD ",why)
 quit(11)

func run()->void:
 var args=OS.get_cmdline_user_args()
 report_path=args[0]
 include_kit=args.size()>1 and args[1] in ["kit","closed-kit"]
 closed_leaf=args.size()>1 and args[1]=="closed-kit"
 if FileAccess.get_sha256("res://Chars-Exterior.glb")!=SOURCE_SHA:quit(3);return
 wanted=JSON.parse_string(FileAccess.get_file_as_string("res://west-route.json"))
 proof.original_sha=SOURCE_SHA;proof.engine=Engine.get_version_info().string
 proof.capsule=[2*RADIUS,HEIGHT]
 if not await configure("stock"):quit(4);return
 var p:Array=wanted.forward
 var a:=Vector2(p[0][0],p[0][1])
 if not await spawn(a):quit(5);return
 var id=runner.get_instance_id()
 var start:=runner.position
 proof.initial=xyz(start)
 proof.ascent=await walk(p.slice(1,5),"exact calibrated ascent through fourth waypoint")
 proof.ascent_treads=ascent_settled.duplicate()
 proof.handoff_from_stair=xyz(runner.position)
 if not proof.ascent.success or stair_level!=16 or ascent_settled.size()!=16 or not phase.is_empty():
  stop_join("ascent gate");return
 for i in 16:
  if ascent_settled[i]!=i+1:stop_join("ascent tread order");return
 var snap:=runner.floor_snap_length
 runner.floor_snap_length=.05
 proof.flat_acquisition=await acquire_floor()
 if not proof.flat_acquisition.success or runner.get_instance_id()!=id:
  stop_join("flat native support acquisition");return
 var targets:Array=[Vector2(p[5][0],p[5][1]),Vector2(p[4][0],p[4][1]),Vector2(p[3][0],p[3][1]),Vector2(-2.1,2.25)]
 proof.flat_routes=[]
 for v in targets:
  var flat_result=await move_local(v)
  proof.flat_routes.append(flat_result)
  if not flat_result.success or runner.get_instance_id()!=id:
   stop_join("flat route interrupted");return
 var ray:=floor_at(flat(runner.position),runner.position.y)
 var last=proof.flat_routes.back().samples.back()
 proof.descent_handoff={"pose":xyz(runner.position),"ray_owner":String(ray.collider.name) if not ray.is_empty() else "","on_floor":runner.is_on_floor(),"level":stair_level,"ascent":ascent_settled.duplicate(),"descent":descent_settled.duplicate(),"contacts":last.hits,"phase_empty":phase.is_empty()}
 var contact_t16=false
 for hit in last.hits:
  if tread(hit.owner)==16 and hit.normal[1]>.65:contact_t16=true
 if ray.is_empty() or tread(String(ray.collider.name))!=16 or not contact_t16 or not runner.is_on_floor() or stair_level!=16 or not descent_settled.is_empty() or not phase.is_empty() or absf(runner.position.x-LANE_X)>=.006 or runner.position.y<ray.position.y-.0003:
  stop_join("descent handoff requires certified tread16 support");return
 runner.floor_snap_length=snap
 runner.velocity=Vector3.ZERO
 var probe:=KinematicCollision3D.new()
 if runner.test_move(runner.global_transform,Vector3.UP*CLEAR,probe,.0003,false):
  proof.descent_up_block={"owner":blocker(probe),"normal":xyz(probe.get_normal())}
  stop_join("original descent lift gate blocked");return
 proof.descent=await walk([p[2],p[1],p[0]],"exact original descent policy to starting grade")
 proof.descent_treads=descent_settled.duplicate()
 proof.same_body=runner.get_instance_id()==id
 proof.final_position=xyz(runner.position)
 proof.return_error_m=runner.position.distance_to(start)
 var expected=[]
 for v in range(15,-1,-1):expected.append(v)
 if not proof.descent.success or not proof.same_body or descent_settled!=expected or proof.return_error_m>=.002 or proof.descent.max_move_m>.0302:
  stop_join("descent or same-body return incomplete");return
 proof.joined_success=true
 out()
 print("CHAR_JOINED_PASS ",JSON.stringify({"ascent":proof.ascent_treads,"descent":proof.descent_treads,"return_m":proof.return_error_m}))
 world.free()
 quit(0)
