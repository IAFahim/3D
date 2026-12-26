extends SceneTree
var world:World3D
var parent:Node3D
func _initialize(): call_deferred("run")
func gather(n:Node):
    if n is MeshInstance3D and n.mesh!=null:
        var b=StaticBody3D.new()
        var name_str=String(n.name)
        b.set_meta("source",name_str)
        b.collision_layer=2 if name_str.begins_with("Exposed_folded_roof_steel_carrier") or name_str.begins_with("Exposed folded roof steel carrier") else 1
        b.collision_mask=0
        parent.add_child(b);b.global_transform=n.global_transform
        var c=CollisionShape3D.new();c.shape=n.mesh.create_trimesh_shape();c.shape.backface_collision=true;b.add_child(c)
    for ch in n.get_children():gather(ch)
func shoot(x:float,z:float,up:bool,mask:int)->Dictionary:
    var from=Vector3(x,-1 if up else 20,z);var to=Vector3(x,20 if up else -1,z)
    var q=PhysicsRayQueryParameters3D.create(from,to,mask);q.hit_back_faces=true
    var hit=world.direct_space_state.intersect_ray(q)
    if hit.is_empty():return {"name":"","y":null}
    return {"name":String(hit.collider.get_meta("source")),"y":hit.position.y}
func run():
    var args=OS.get_cmdline_user_args();var rows=JSON.parse_string(FileAccess.get_file_as_string(args[1]));
    var viewport=SubViewport.new();viewport.world_3d=World3D.new();root.add_child(viewport);world=viewport.world_3d
    parent=Node3D.new();viewport.add_child(parent)
    var g=GLTFDocument.new();var s=GLTFState.new();if g.append_from_file(args[0],s)!=OK:quit(1);return
    var obj=g.generate_scene(s);parent.add_child(obj);gather(obj);obj.queue_free()
    await physics_frame;await physics_frame
    var report=[]
    for r in rows:
        var items=[]
        for p in r.samples:
            items.append({"top":shoot(p[0],p[1],false,3),"bottom":shoot(p[0],p[1],true,2)})
        report.append({"owner":r.name,"tier":r.tier,"samples":items})
    FileAccess.open(args[2],FileAccess.WRITE).store_string(JSON.stringify(report));print("roof native ",report.size()," owners");quit()
