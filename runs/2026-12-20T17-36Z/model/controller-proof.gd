extends SceneTree
var bodies={}
var world3d: World3D
var parent: Node3D
var failed=false
func check(ok: bool,msg:String) -> bool:
    if not ok:
        push_error(msg)
        failed=true
        quit(1)
    return ok
func _initialize():
    call_deferred("run")
func gather(n:Node, layer:int):
    if n is MeshInstance3D and n.mesh!=null:
        var id=String(n.name)
        if not check(not bodies.has(id),"duplicate mesh "+id):return
        var body=StaticBody3D.new()
        body.name="Fixture_"+str(bodies.size())
        body.set_meta("source_name",id)
        body.collision_layer=layer
        body.collision_mask=0
        parent.add_child(body)
        body.global_transform=n.global_transform
        var c=CollisionShape3D.new()
        c.shape=n.mesh.create_trimesh_shape()
        if not check(c.shape!=null,"missing mesh shape "+id):return
        if c.shape is ConcavePolygonShape3D:c.shape.backface_collision=true
        body.add_child(c)
        bodies[id]=body
    for ch in n.get_children():gather(ch,layer)
func import_file(path:String,layer:int) -> bool:
    var d=GLTFDocument.new()
    var s=GLTFState.new()
    if not check(d.append_from_file(path,s)==OK,"GLB import failed"):return false
    var scene=d.generate_scene(s)
    if not check(scene!=null,"scene missing"): return false
    parent.add_child(scene)
    gather(scene,layer)
    return not failed
func idof(n:String) -> String:
    if bodies.has(n):return n
    var x=n.validate_node_name()
    if bodies.has(x):return x
    for id in bodies:
        if id.replace("_",".")==n:return id
    check(false,"missing actual mesh "+n)
    return ""
func ray(only:String,from:Vector3,to:Vector3) -> Dictionary:
    var ex:Array[RID]=[]
    for id in bodies:
        if id!=only:ex.append(bodies[id].get_rid())
    var q=PhysicsRayQueryParameters3D.create(from,to,3,ex)
    q.hit_back_faces=true
    return world3d.direct_space_state.intersect_ray(q)
func overlaps(x:float,y:float,z:float,mask:int) -> Array:
    var shape=CapsuleShape3D.new()
    shape.radius=0.23
    shape.height=1.79
    var q=PhysicsShapeQueryParameters3D.new()
    q.shape=shape
    q.transform=Transform3D(Basis.IDENTITY,Vector3(x,y+0.895+0.01,z))
    q.collision_mask=mask
    var hits=[]
    for h in world3d.direct_space_state.intersect_shape(q,128):
        hits.append(String(h.collider.get_meta("source_name")))
    hits.sort()
    return hits
var player:CharacterBody3D
var capsule:CollisionShape3D
var records=[]
var steps=0
var max_up=0.0
var max_down=0.0
var max_gap=0.0
const FOOT=0.895
const EPS=0.006
const STEP_HEIGHT=0.20
const DS=0.025
func ground_at(x:float,z:float,level:float) -> Dictionary:
    var q=PhysicsRayQueryParameters3D.create(Vector3(x,level+STEP_HEIGHT+0.005,z),Vector3(x,level-STEP_HEIGHT-0.005,z),player.collision_mask,[player.get_rid()])
    q.hit_back_faces=false
    return world3d.direct_space_state.intersect_ray(q)
func foot()->float:return player.global_position.y-FOOT
func step_to(x:float,z:float) -> Dictionary:
    var start=player.global_position
    var f0=foot()
    var delta=Vector3(x-start.x,0,z-start.z)
    var distance=delta.length()
    if distance>DS+0.0002:return {"ok":false,"why":"horizontal increment too large"}
    var support=ground_at(x,z,f0)
    # Explicit actual support ray prevents skipping a removed tread or bridging a gap larger than max step.
    if support.is_empty() or support.normal.y<0.50:
        return {"ok":false,"why":"missing valid next support","x":x,"z":z,"foot":f0}
    var target_y=support.position.y
    if target_y-f0>STEP_HEIGHT+0.003 or f0-target_y>STEP_HEIGHT+0.003:
        return {"ok":false,"why":"step exceeds cap","support":target_y,"foot":f0,"x":x,"z":z}
    # Follow rising surfaces using collision-checked lift; when a riser contacts the leading
    # capsule before center crossing, retry the same displacement at <=.20 m above the old foot.
    var rise=maxf(0.0,target_y+EPS-f0)
    if rise>0.00001:
        var hit=player.move_and_collide(Vector3(0,rise,0),false,0.0001)
        if hit!=null and player.global_position.y<start.y+rise-0.001:
            return {"ok":false,"why":"ceiling on rise","owner":hit.get_collider().get_meta("source_name","")}
    var before=player.global_position
    var obstruction=player.move_and_collide(Vector3(x-before.x,0,z-before.z),true,0.0001)
    if obstruction!=null:
        # No unchecked teleport; test-only move did not change body. Lift at most remaining cap,
        # retry physical horizontal displacement, then settle to actual collider.
        var extra=maxf(0.0,STEP_HEIGHT-(foot()-f0))
        if extra>0.00001:
            player.move_and_collide(Vector3(0,extra,0),false,0.0001)
        before=player.global_position
        obstruction=player.move_and_collide(Vector3(x-before.x,0,z-before.z),true,0.0001)
    if obstruction!=null:
        return {"ok":false,"why":"horizontal obstruction","owner":obstruction.get_collider().get_meta("source_name",""),"x":x,"z":z,"foot":foot()}
    before=player.global_position
    var hit_h=player.move_and_collide(Vector3(x-before.x,0,z-before.z),false,0.0001)
    if hit_h!=null or Vector2(player.global_position.x-x,player.global_position.z-z).length()>0.001:
        return {"ok":false,"why":"did not reach commanded xz","x":x,"z":z}
    # Maintain a small collision-checked floor skin instead of repeatedly forcing capsule contact.
    # This avoids Godot's zero-distance recovery against a support triangle during the next lift.
    var target_foot=target_y+EPS
    var vertical=target_foot-foot()
    if absf(vertical)>0.00001:
        var settle=player.move_and_collide(Vector3(0,vertical,0),false,0.0001)
        if settle!=null and settle.get_normal().y<0.5:
            return {"ok":false,"why":"settle obstruction","owner":settle.get_collider().get_meta("source_name",""),"x":x,"z":z,"normal":str(settle.get_normal())}
    # If a higher previous tread physically supports the capsule at the edge, keep it and
    # verify a downward physical contact. No teleport or unbounded motor height correction.
    var floor_probe=player.move_and_collide(Vector3(0,-0.018,0),true,0.0001)
    if floor_probe==null or floor_probe.get_normal().y<0.5:
        return {"ok":false,"why":"no nearby collision support","x":x,"z":z,"foot":foot(),"target_y":target_y}
    if foot()-target_y>STEP_HEIGHT+0.003 or target_y-foot()>0.01:
        return {"ok":false,"why":"support level inconsistent","x":x,"z":z,"foot":foot(),"target_y":target_y}
    # Keep a small clearance when the physical move was held by a previous tread.
    if foot()<target_foot-0.001:
        var lift=player.move_and_collide(Vector3(0,EPS,0),false,0.0001)
    var change=foot()-f0
    if absf(change)>STEP_HEIGHT+0.003:return {"ok":false,"why":"actual vertical step exceeds cap","change":change,"x":x,"z":z}
    max_up=maxf(max_up,change);max_down=maxf(max_down,-change)
    max_gap=maxf(max_gap,absf(foot()-target_y))
    steps+=1
    return {"ok":true}
func path_run(points:Array,mask:int) -> Dictionary:
    var first:Vector3=points[0]
    # Only initial placement/reset between separate paths. All subsequent changes motion-checked.
    player.collision_mask=mask
    player.global_position=Vector3(first.x,first.y+FOOT+EPS,first.z)
    var initial=ground_at(first.x,first.z,first.y)
    if initial.is_empty() or initial.normal.y<.5:return {"ok":false,"why":"invalid initial support"}
    player.global_position.y=initial.position.y+FOOT+EPS
    steps=0;max_up=0;max_down=0;max_gap=0
    var reached=[]
    for i in range(1,points.size()):
        var from:Vector3=points[i-1];var to:Vector3=points[i]
        var n=maxi(1,ceili(Vector2(to.x-from.x,to.z-from.z).length()/DS))
        for j in range(1,n+1):
            var x=lerpf(from.x,to.x,float(j)/n);var z=lerpf(from.z,to.z,float(j)/n)
            var res=step_to(x,z)
            if not res.ok:return {"ok":false,"reached":reached,"step":steps,"waypoint":i,"failure":res,"actual":[player.global_position.x,foot(),player.global_position.z]}
        var support=ground_at(to.x,to.z,foot())
        var owner="" if support.is_empty() else String(support.collider.get_meta("source_name",""))
        reached.append({"i":i,"point":[to.x,to.y,to.z],"actual":[player.global_position.x,foot(),player.global_position.z],"rayOwner":owner,"rayY":null if support.is_empty() else support.position.y})
    return {"ok":true,"reached":reached,"steps":steps,"maxUp":max_up,"maxDown":max_down,"maxCenterRayFootDifference":max_gap}
func append_return(a:Array)->Array:
    var result=a.duplicate()
    for i in range(a.size()-2,-1,-1):result.append(a[i])
    return result
func stair_path()->Array:
    var way=[Vector3(-1.745,0.012,8.0)]
    for i in range(1,17):
        way.append(Vector3(-1.745,0.1725*i,7.15-(i-0.5)*0.31))
    way.append(Vector3(-1.745,2.76,1.0))
    way.append(Vector3(1.12,2.76,1.0))
    way.append(Vector3(1.12,2.76,-2.0))
    return append_return(way)
func ramp_path()->Array:
    return append_return([Vector3(-.1,.012,9.2),Vector3(.92,0,9.2),Vector3(11.96,.92,9.2),Vector3(13.1,.92,9.2),Vector3(13.1,.92,6.82),Vector3(11.96,.92,6.82),Vector3(.92,1.84,6.82),Vector3(-.2,1.84,6.82),Vector3(-.2,1.84,4.44),Vector3(.92,1.84,4.44),Vector3(11.96,2.76,4.44),Vector3(13.1,2.76,4.44),Vector3(13.1,2.76,1.0),Vector3(1.12,2.76,1.0),Vector3(1.12,2.76,-2.0)])
func run():
    var args=OS.get_cmdline_user_args()
    if not check(args.size()==4,"args exterior,optional,mode,output"):return
    var candidate=args[2]=="candidate"
    var viewport=SubViewport.new()
    viewport.world_3d=World3D.new()
    root.add_child(viewport)
    world3d=viewport.world_3d
    parent=Node3D.new()
    viewport.add_child(parent)
    if not import_file(args[0],1):return
    var count=bodies.size()
    if not check(count==(711 if candidate else 708),"exterior count"):return
    if not import_file(args[1],2):return
    if not check(bodies.size()==count+78,"optional count"):return
    player=CharacterBody3D.new();player.name="TestCapsule";player.collision_layer=4;player.collision_mask=3;player.safe_margin=0.0001
    parent.add_child(player)
    capsule=CollisionShape3D.new()
    var shape=CapsuleShape3D.new();shape.radius=.23;shape.height=1.79;capsule.shape=shape
    player.add_child(capsule)
    await physics_frame
    await physics_frame
    var out={"mode":args[2],"routes":{},"fixture":"new matched bounded CharacterBody3D motor, no historical fixture/timing claim"}
    var routes=out.routes
    for mask in [1,3]:
        routes["stair_"+str(mask)]=path_run(stair_path(),mask);print("stair mask ",mask," ",routes["stair_"+str(mask)].ok, " ",routes["stair_"+str(mask)].get("failure",{}))
        routes["ramp_"+str(mask)]=path_run(ramp_path(),mask);print("ramp mask ",mask," ",routes["ramp_"+str(mask)].ok, " ",routes["ramp_"+str(mask)].get("failure",{}))
    var removed=idof("West stair solid tread 08")
    if failed:return
    bodies[removed].collision_layer=0
    await physics_frame
    routes["removed_tread"]=path_run(stair_path(),3);print("removed tread ",routes.removed_tread.ok," ",routes.removed_tread.get("failure",{}))
    bodies[removed].collision_layer=1
    await physics_frame
    var leaf=idof("Room 1 main opening operable leaf · 100deg rest")
    if failed:return
    var original=bodies[leaf].global_transform
    var hinge=Vector3(.565,2.787,-.10)
    var rot=Basis(Vector3.UP,deg_to_rad(-100.0))
    bodies[leaf].global_transform=Transform3D(rot,hinge-rot*hinge)*original
    await physics_frame
    routes["closed_door"]=path_run([Vector3(1.12,2.76,1.0),Vector3(1.12,2.76,-2.0)],3)
    print("closed door ",routes.closed_door.ok," ",routes.closed_door.get("failure",{}))
    bodies[leaf].global_transform=original
    await physics_frame
    routes["guard_bay"]=path_run([Vector3(-1.06,2.76,1.3),Vector3(-1.06,2.76,2.4)],3)
    print("guard bay ",routes.guard_bay.ok," ",routes.guard_bay.get("failure",{}))
    FileAccess.open(args[3],FileAccess.WRITE).store_string(JSON.stringify(out))
    quit()
