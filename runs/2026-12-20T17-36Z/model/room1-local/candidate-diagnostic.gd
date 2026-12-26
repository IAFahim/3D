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
 proof[exclusion+"_owners"]={"source":source.size(),"colliders":source.size()-cut.size(),"omitted":cut,"original_west_rails":west,"original_east_rails":east,"original_treads":exact_treads,"open_room1_leaf":door_owner,"floor_ray_owners":floor_count}
 if west!=11 or east!=11 or exact_treads!=16 or door_owner!=1 or cut.size()!=(11 if exclusion=="west-guard" else 1 if exclusion=="tread-08" else 0):return false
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

# Distinct local head-clearance diagnosis, not a retune or replay of the
# original full-route motor. Exact same collision body and asset import.
func create_deck_body(at:Vector3)->void:
 if is_instance_valid(runner):
  runner.queue_free();await physics_frame
 phase.clear()
 stair_level=0
 ascent_settled.clear();descent_settled.clear()
 runner=CharacterBody3D.new()
 runner.name="LocalDoorwayCapsule"
 runner.collision_layer=2
 runner.collision_mask=SOLID
 runner.safe_margin=.0003
 var g:=CapsuleShape3D.new()
 g.radius=RADIUS;g.height=HEIGHT
 var c:=CollisionShape3D.new()
 c.shape=g;c.position.y=HEIGHT*.5
 runner.add_child(c);world.add_child(runner)
 runner.position=at
 await physics_frame

func details(k:KinematicCollision3D)->Dictionary:
 if not k:return {"hit":false}
 return {"hit":true,"owner":blocker(k),"normal":xyz(k.get_normal()),"point":xyz(k.get_position()),"travel":xyz(k.get_travel()),"remainder":xyz(k.get_remainder())}

func probe_lift(at:Vector3,lift:float,recover:bool)->Dictionary:
 var tf:=Transform3D(Basis.IDENTITY,at)
 var k:=KinematicCollision3D.new()
 var hit:=runner.test_move(tf,Vector3.UP*lift,k,.0003,recover)
 var ans:=details(k) if hit else {"hit":false}
 ans.pose=xyz(at);ans.lift_m=lift;ans.recovery_as_collision=recover
 return ans

func local_walk(target:Vector2)->Dictionary:
 var samples:Array=[]
 for i in 100:
  var old:=runner.position
  var diff:=target-flat(old)
  if diff.length()<=.0005:return {"success":true,"samples":samples,"arrival":xyz(old)}
  var delta:=diff.limit_length(STRIDE)
  var proposed:=flat(old)+delta
  var support_ray:=floor_at(proposed,old.y)
  if support_ray.is_empty() or support_ray.normal.y<.70:return {"success":false,"reason":"missing support ray","samples":samples}
  var step:=runner.move_and_collide(Vector3(delta.x,0,delta.y),false,.0003,false)
  if step:return {"success":false,"reason":"actual lateral collision","collision":details(step),"at":xyz(runner.position),"samples":samples}
  var k:=KinematicCollision3D.new()
  var has_support:=runner.test_move(runner.global_transform,Vector3.DOWN*.02,k,.0003,false)
  var support_collision:=details(k) if has_support else {"hit":false}
  var row={"actual":xyz(runner.position),"stride":flat(runner.position).distance_to(flat(old)),"ray_y":support_ray.position.y,"ray_owner":String(support_ray.collider.name),"support":support_collision}
  samples.append(row)
  if not has_support or k.get_normal().y<.65:return {"success":false,"reason":"no actual downward shape support","samples":samples}
  if absf(runner.position.y-support_ray.position.y)>.022:return {"success":false,"reason":"foot disagrees with support","samples":samples}
  if row.stride>.0302:return {"success":false,"reason":"movement bound exceeded","samples":samples}
 return {"success":false,"reason":"local step cap","samples":samples}

func run()->void:
 report_path=OS.get_cmdline_user_args()[0]
 if FileAccess.get_sha256("res://Chars-Exterior.glb")!=SOURCE_SHA:quit(3);return
 if not await configure("stock"):quit(4);return
 var old:=Vector3(1.12000000476837,2.75708961486816,-0.159999415278435)
 var start_xz:=flat(old)
 var target:=Vector2(1.12,-1.52)
 var ray:=floor_at(start_xz,old.y)
 if ray.is_empty():quit(5);return
 var floor_y:float=ray.position.y
 var needed:=maxf(0.,floor_y-old.y)+CLEAR
 proof.original_sha=SOURCE_SHA
 proof.engine=Engine.get_version_info().string
 proof.capsule=[2*RADIUS,HEIGHT];proof.old_foot=xyz(old);proof.floor_y=floor_y;proof.floor_owner=String(ray.collider.name);proof.old_gap_m=old.y-floor_y
 await create_deck_body(old)
 proof.old_up_no_recovery=probe_lift(old,needed,false)
 proof.old_up_recovery=probe_lift(old,needed,true)
 var positive:=Vector3(old.x,floor_y+.0003,old.z)
 proof.positive_up_no_recovery=probe_lift(positive,CLEAR,false)
 proof.positive_up_recovery=probe_lift(positive,CLEAR,true)
 # Separate positive route starts above the same actual support then settles
 # through ordinary native collision. Never relocate during the local trip.
 await create_deck_body(Vector3(old.x,floor_y+.017,old.z))
 var settled:=runner.move_and_collide(Vector3.DOWN*.032,false,.0003,false)
 proof.spawn_settle=details(settled);proof.spawn_foot=xyz(runner.position)
 if not settled or settled.get_normal().y<.65:
  proof.local_forward={"success":false,"reason":"initial settle failed"}
 else:
  proof.local_forward=await local_walk(target)
 if proof.local_forward.success:
  proof.local_return=await local_walk(start_xz)
 else:proof.local_return={"success":false,"reason":"local forward incomplete; no relocation"}
 out()
 print("CHAR_LOCAL_DOORWAY ",JSON.stringify({"old":proof.old_up_no_recovery,"positive":proof.positive_up_no_recovery,"local_forward":proof.local_forward.success,"local_return":proof.local_return.success}))
 world.free()
 quit(0)
