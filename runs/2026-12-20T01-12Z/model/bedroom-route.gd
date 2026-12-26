extends SceneTree
var bodies = {}
var optional = {}
var world: World3D
var parent: Node3D
var actor: CharacterBody3D
var mode: String
var failed = false
var count = 0
var blockers = {}
var result = {}
var floor_y = 7.829999923706055
var leaf_id = "608"
var floor_ids = ["181","398"]

func require(ok: bool, msg: String):
    if not ok:
        push_error(msg)
        failed = true

func _initialize():
    call_deferred("run")

func gather(n: Node):
    if n is MeshInstance3D and n.mesh != null:
        var id = String(n.name).substr(0,3)
        require(id.is_valid_int() and not bodies.has(id),"owner ID " + String(n.name))
        var b = StaticBody3D.new()
        b.name = "owner_" + id
        b.collision_layer = 2 if optional.has(id) and mode=="no-kit" else 1
        b.collision_mask = 0
        parent.add_child(b)
        b.global_transform = n.global_transform
        var c = CollisionShape3D.new()
        c.shape = n.mesh.create_trimesh_shape()
        require(c.shape != null,"shape "+id)
        if c.shape is ConcavePolygonShape3D:
            c.shape.backface_collision = true
        b.add_child(c)
        bodies[id] = b
    for child in n.get_children():
        gather(child)

func point(v: Vector2) -> Vector3:
    return Vector3(v.x,floor_y+0.895,v.y)

func finish(out: String):
    result["failed"]=failed
    result["mode"]=mode
    result["samples"]=count
    result["blockers"]=blockers
    var f=FileAccess.open(out,FileAccess.WRITE)
    f.store_string(JSON.stringify(result,"\t"))
    f.close()
    print(JSON.stringify(result))
    quit(1 if failed else 0)

func run():
    var args=OS.get_cmdline_user_args()
    if args.size()!=5:
        quit(2)
        return
    mode=args[2]
    var candidate=args[3]=="candidate"
    var snap=JSON.parse_string(FileAccess.get_file_as_string(args[1]))
    for n in snap:
        if snap[n]["collections"].has("Removable interior panels"):
            optional[String(n).substr(0,3)]=true
    require(optional.size()==(31 if candidate else 30),"optional count")
    var doc=GLTFDocument.new()
    var state=GLTFState.new()
    require(doc.append_from_file(args[0],state)==OK,"GLB import")
    if failed:
        finish(args[4]);return
    var scene=doc.generate_scene(state)
    var view=SubViewport.new()
    view.world_3d=World3D.new()
    root.add_child(view)
    world=view.world_3d
    parent=Node3D.new()
    view.add_child(parent)
    parent.add_child(scene)
    gather(scene)
    require(bodies.size()==(609 if candidate else 608),"native mesh ownership")
    if failed:
        finish(args[4]);return
    if candidate:
        var leaf: StaticBody3D=bodies[leaf_id]
        require(leaf.global_position.distance_to(Vector3(3.05,7.85,12.555))<0.00001,"native leaf hinge")
        await physics_frame
        await physics_frame
        var shape=BoxShape3D.new()
        shape.size=Vector3(0.9,2.14,0.04)
        var q=PhysicsShapeQueryParameters3D.new()
        q.shape=shape
        q.collision_mask=1
        q.exclude=[leaf.get_rid()]
        q.margin=0.0001
        var hits=0
        for i in range(361):
            var b=Basis(Vector3.UP,deg_to_rad(-float(i)*0.25))
            q.transform=Transform3D(b,leaf.global_position+b*Vector3(0.45,1.07,0))
            if not world.direct_space_state.intersect_shape(q,4).is_empty():
                hits+=1
        result["native_swing_samples"]=361
        result["native_swing_hits"]=hits
        require(hits==0,"leaf swing collides "+str(hits))
        if mode=="open":
            leaf.global_basis=Basis(Vector3.UP,-PI/2)
    actor=CharacterBody3D.new()
    actor.collision_layer=4
    actor.collision_mask=1
    actor.floor_snap_length=0.05
    actor.safe_margin=0.0005
    parent.add_child(actor)
    var capsule=CapsuleShape3D.new()
    capsule.radius=0.23
    capsule.height=1.79
    var cs=CollisionShape3D.new();cs.shape=capsule
    actor.add_child(cs)
    var pts=[Vector2(12.4,10.465),Vector2(10.8,10.465),Vector2(3.5,10.465),Vector2(3.5,13.85)]
    actor.global_position=point(pts[0])+Vector3(0,0.002,0)
    for k in range(8):
        await physics_frame
        actor.velocity=Vector3(0,-0.2,0)
        actor.move_and_slide()
    require(actor.is_on_floor(),"initial floor")
    var positive=mode=="no-kit" or (candidate and mode=="open")
    var targets=pts.duplicate()
    if positive:
        targets.append(pts[2]);targets.append(pts[1]);targets.append(pts[0])
    var samples=[]
    var stopped=false
    var max_error=0.0
    var floor_fail=0
    for k in range(1,targets.size()):
        var a: Vector2=targets[k-1]
        var b: Vector2=targets[k]
        var n=int(ceil(a.distance_to(b)/0.025))
        for i in range(1,n+1):
            var step=a.lerp(b,float(i)/n)
            var goal=point(step)
            await physics_frame
            var d=goal-actor.global_position
            actor.velocity=Vector3(d.x*Engine.physics_ticks_per_second,-0.25,d.z*Engine.physics_ticks_per_second)
            actor.move_and_slide()
            count+=1
            if not actor.is_on_floor():floor_fail+=1
            var err=Vector2(actor.global_position.x-goal.x,actor.global_position.z-goal.z).length()
            max_error=max(max_error,err)
            for c in range(actor.get_slide_collision_count()):
                var col=actor.get_slide_collision(c)
                var collider=col.get_collider()
                if collider!=null and abs(col.get_normal().y)<0.5:
                    var id=String(collider.name)
                    blockers[id]=blockers.get(id,0)+1
            if err>0.05:
                stopped=true
                break
        if stopped:break
    result["positive"]=positive
    result["max_horizontal_error_m"]=max_error
    result["floor_failures"]=floor_fail
    result["last_position"]=[actor.position.x,actor.position.y,actor.position.z]
    result["stopped"]=stopped
    require(floor_fail==0,"floor support failures")
    if positive:
        require(not stopped and max_error<0.006 and blockers.is_empty(),"positive roundtrip blocked")
        require(Vector2(actor.position.x,actor.position.z).distance_to(pts[0])<0.006,"return error")
    else:
        var expected="owner_608" if candidate else "owner_203"
        require(stopped and blockers.has(expected) and blockers.size()==1,"negative failed to identify exact blocker")
    finish(args[4])
