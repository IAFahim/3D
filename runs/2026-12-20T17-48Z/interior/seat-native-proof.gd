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
var occupants={}
var floor_y:float
var stand_shape:CapsuleShape3D
var seat_shapes={}
func vector(a:Array)->Vector3:return Vector3(a[0],a[1],a[2])
func overlap(shape:Shape3D,at:Vector3,mask:int,exclude:Array[RID]=[])->Array:
    var q=PhysicsShapeQueryParameters3D.new()
    q.shape=shape;q.transform=Transform3D(Basis.IDENTITY,at);q.collision_mask=mask;q.exclude=exclude
    var hits=[]
    for h in world3d.direct_space_state.intersect_shape(q,64):
        hits.append(String(h.collider.get_meta("source_name","UNKNOWN")))
    hits.sort()
    return hits
func standing(x:float,z:float,mask:int)->Array:
    return overlap(stand_shape,Vector3(x,floor_y+.020+.895,z),mask)
func make_occupant(slot:Dictionary):
    var body=StaticBody3D.new()
    body.name=slot.id
    body.set_meta("source_name",slot.id)
    body.collision_layer=0;body.collision_mask=0
    parent.add_child(body)
    var data=[]
    for bounds in slot.boxes:
        var lo=vector(bounds[0]);var hi=vector(bounds[1])
        var box=BoxShape3D.new();box.size=hi-lo
        var center=(lo+hi)*.5+Vector3(0,.001,0)
        var c=CollisionShape3D.new();c.shape=box;c.position=center
        body.add_child(c);data.append([box,center])
    occupants[slot.id]=body;seat_shapes[slot.id]=data
func support_ray(x:float,z:float,y:float,mask:int)->Dictionary:
    var q=PhysicsRayQueryParameters3D.create(Vector3(x,y+.025,z),Vector3(x,y-.025,z),mask)
    q.hit_back_faces=false
    return world3d.direct_space_state.intersect_ray(q)
func route_clear(slot:Dictionary,mask:int)->Dictionary:
    var count=0
    # Original exact route vertices and every <=25 mm interpolated point.
    for i in range(slot.route.size()-1):
        var a=slot.route[i];var b=slot.route[i+1]
        var n=maxi(1,ceili(Vector2(b[0]-a[0],b[1]-a[1]).length()/0.025))
        for k in range(n):
            var t=float(k)/n;var x=lerpf(a[0],b[0],t);var z=lerpf(a[1],b[1],t)
            var hits=standing(x,z,mask)
            if not hits.is_empty():return {"ok":false,"samples":count,"x":x,"z":z,"hits":hits}
            var support=support_ray(x,z,floor_y,3)
            if support.is_empty() or support.normal.y<0.8:return {"ok":false,"samples":count,"x":x,"z":z,"why":"missing floor"}
            count+=1
    var q=slot.route[-1];var last=standing(q[0],q[1],mask)
    if not last.is_empty():return {"ok":false,"samples":count,"x":q[0],"z":q[1],"hits":last}
    return {"ok":true,"samples":count+1}
func run():
    var args=OS.get_cmdline_user_args()
    if not check(args.size()==4,"expected exterior optional fixture output"):return
    var d=JSON.parse_string(FileAccess.get_file_as_string(args[2]));floor_y=d.floor_y
    var viewport=SubViewport.new();viewport.world_3d=World3D.new();root.add_child(viewport);world3d=viewport.world_3d
    parent=Node3D.new();viewport.add_child(parent)
    if not import_file(args[0],1):return
    if not check(bodies.size()==766,"exterior count"):return
    if not import_file(args[1],2):return
    if not check(bodies.size()==896,"optional count"):return
    stand_shape=CapsuleShape3D.new();stand_shape.radius=.23;stand_shape.height=1.79
    for slot in d.slots:make_occupant(slot)
    await physics_frame
    await physics_frame
    var result={"fixture":"native static collision occupancy; not animation or JS lifecycle integration","sidecarSHA":d.sidecarSha256,"slots":[]}
    var rows=result.slots
    for slot in d.slots:
        var row={"id":slot.id,"staticBoxes":[],"supports":0,"supportFailures":[]}
        for s in slot.slatBounds:
            var id=idof(s.name)
            if failed:return
            for i in range(11):
                var x=lerpf(slot.seat[0]-.195,slot.seat[0]+.195,float(i)/10.0)
                for j in range(3):
                    var z=lerpf(s.lo[2]+.01,s.hi[2]-.01,float(j)/2.0)
                    var hit=support_ray(x,z,slot.seat[1],2)
                    if hit.is_empty() or String(hit.collider.get_meta("source_name",""))!=id or absf(hit.position.y-slot.seat[1])>.001:
                        row.supportFailures.append([id,x,z,null if hit.is_empty() else String(hit.collider.get_meta("source_name","")),null if hit.is_empty() else hit.position.y])
                    else:row.supports+=1
        for item in seat_shapes[slot.id]:
            row.staticBoxes.append(overlap(item[0],item[1],3))
        row.standingClear=standing(slot.stand[0],slot.stand[2],3)
        rows.append(row)
    # Activate all static occupant proxies simultaneously; every other seat stays occupied
    # when the tested seat is disabled for its own route. Actual physics masks, not CPU bounds.
    for id in occupants:occupants[id].collision_layer=4
    await physics_frame
    for i in range(d.slots.size()):
        var slot=d.slots[i];var row=rows[i]
        var own=occupants[slot.id]
        row.duplicates=[]
        for item in seat_shapes[slot.id]:row.duplicates.append(overlap(item[0],item[1],4))
        # Compare separately from empty standing position; own occupant disabled for approach.
        own.collision_layer=0;await physics_frame
        row.routeWithOther23=route_clear(slot,7)
        row.occupiedNeighborHits=[]
        for item in seat_shapes[slot.id]:row.occupiedNeighborHits.append(overlap(item[0],item[1],4))
        # Explicitly separate occupancy transitions from any JS reservation semantics.
        row.disabledDuplicate=overlap(seat_shapes[slot.id][0][0],seat_shapes[slot.id][0][1],4)
        own.collision_layer=4;await physics_frame
        row.enabledDuplicate=overlap(seat_shapes[slot.id][0][0],seat_shapes[slot.id][0][1],4)
        # A hypothetical exit must not remove the occupant while the standing stance is obstructed.
        # This is a test-only native collider transition, not the JS reservation controller.
        var blocker=StaticBody3D.new()
        blocker.set_meta("source_name","test_standing_blocker")
        blocker.collision_layer=8;blocker.collision_mask=0
        parent.add_child(blocker)
        blocker.global_position=Vector3(slot.stand[0],floor_y+.6,slot.stand[2])
        var block_shape=CollisionShape3D.new();var bs=BoxShape3D.new();bs.size=Vector3(.30,1.0,.30);block_shape.shape=bs;blocker.add_child(block_shape)
        await physics_frame
        var stand_pos=Vector3(slot.stand[0],floor_y+.020+.895,slot.stand[2])
        row.blockedStanding=overlap(stand_shape,stand_pos,15,[own.get_rid()])
        row.retainedWhileBlocked=overlap(seat_shapes[slot.id][0][0],seat_shapes[slot.id][0][1],4)
        blocker.collision_layer=0;await physics_frame
        row.clearAfterBlocker=overlap(stand_shape,stand_pos,15,[own.get_rid()])
        if row.clearAfterBlocker.is_empty():
            own.collision_layer=0;await physics_frame
            row.releasedDuplicate=overlap(seat_shapes[slot.id][0][0],seat_shapes[slot.id][0][1],4)
            var reverse_slot=slot.duplicate()
            reverse_slot.route=slot.route.duplicate();reverse_slot.route.reverse()
            row.reverseRoute=route_clear(reverse_slot,7)
            own.collision_layer=4;await physics_frame
        else:
            row.reverseRoute={"ok":false,"samples":0,"why":"blocked stand after clearing test-only blocker"}
        blocker.queue_free()
        print(slot.id," support ",row.supports," route ",row.routeWithOther23.ok," samples ",row.routeWithOther23.samples)
    FileAccess.open(args[3],FileAccess.WRITE).store_string(JSON.stringify(result))
    quit()
