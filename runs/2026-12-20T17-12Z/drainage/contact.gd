extends SceneTree
var world:World3D
var parent:Node3D
var counts={"bracket":0,"drop":0,"column":0,"other":0}
func _initialize():call_deferred("run")
func split_kind(name:String)->String:
    var s=name.replace("_"," ")
    if s.begins_with("Drainpipe stand-off"):return "bracket"
    if s.begins_with("Rain collector exterior drop"):return "drop"
    if s=="In-situ rain lane column.003" or s=="In-situ rain lane column003" or s=="In-situ rain lane column 003":return "column"
    return "other"
func gather(n:Node):
    if n is MeshInstance3D and n.mesh!=null:
        var b=StaticBody3D.new();var name_str=String(n.name);var kind=split_kind(name_str);counts[kind]+=1;b.set_meta("source",name_str)
        b.collision_layer={"bracket":2,"drop":4,"column":8,"other":16}[kind];b.collision_mask=0
        parent.add_child(b);b.global_transform=n.global_transform;var c=CollisionShape3D.new();c.shape=n.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
    for ch in n.get_children():gather(ch)
func hit(y:float,z:float,from:float,to:float,mask:int):
    var q=PhysicsRayQueryParameters3D.create(Vector3(from,y,z),Vector3(to,y,z),mask);q.hit_back_faces=true
    var h=world.direct_space_state.intersect_ray(q)
    if h.is_empty():return null
    return {"x":h.position.x,"name":String(h.collider.get_meta("source"))}
func interval(y:float,z:float,mask:int):
    var left=hit(y,z,2.9,3.6,mask);var right=hit(y,z,3.6,2.9,mask)
    if left==null or right==null:return null
    return {"lo":left.x,"hi":right.x,"name":left.name}
func run():
    var args=OS.get_cmdline_user_args();var viewport=SubViewport.new();viewport.world_3d=World3D.new();root.add_child(viewport);world=viewport.world_3d;parent=Node3D.new();viewport.add_child(parent)
    var g=GLTFDocument.new();var s=GLTFState.new();if g.append_from_file(args[0],s)!=OK:quit(1);return
    var obj=g.generate_scene(s);parent.add_child(obj);gather(obj);obj.queue_free()
    if counts.bracket!=9 or counts.drop!=3 or counts.column!=1 or counts.other!=1322:
        push_error("Unexpected owner counts "+str(counts));quit(1);return
    await physics_frame;await physics_frame
    var samples=[];var results=[]
    for i in range(9):
        var y0=.38+3.12*floori(i/3.0)+1.3*(i%3)
        for r in range(5):
            var y=y0-.015+.03*r/4.0
            for j in range(5):
                var z=6.498+.031*j/4.0
                samples.append({"bracket":interval(y,z,2),"pipe":interval(y,z,4),"column":interval(y,z,8),"slot":i})
        var shape=BoxShape3D.new();shape.size=Vector3(.053,.039,.044)
        var q=PhysicsShapeQueryParameters3D.new();q.shape=shape;q.collision_mask=16;q.transform=Transform3D(Basis.IDENTITY,Vector3(3.282,y0,6.51))
        results.append(world.direct_space_state.intersect_shape(q).size())
    FileAccess.open(args[1],FileAccess.WRITE).store_string(JSON.stringify({"owners":counts,"samples":samples,"protectedOverlaps":results}));print("native ",counts," contact samples ",samples.size());quit()
