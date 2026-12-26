extends SceneTree
var bodies={}
var world:World3D
var parent:Node3D
var failed=false
func _initialize():
    call_deferred("run")
func require(ok:bool,msg:String):
    if not ok:
        push_error(msg);failed=true
func gather(n:Node):
    if n is MeshInstance3D and n.mesh!=null:
        var name=String(n.name).replace("_"," ")
        var b=StaticBody3D.new()
        b.collision_layer=1;b.collision_mask=0
        parent.add_child(b);b.global_transform=n.global_transform
        var c=CollisionShape3D.new();c.shape=n.mesh.create_trimesh_shape()
        if c.shape is ConcavePolygonShape3D:c.shape.backface_collision=true
        b.add_child(c);bodies[name]=b
    for x in n.get_children():gather(x)
func ray(only:String,x:float,z:float)->Dictionary:
    var exclude:Array[RID]=[]
    for n in bodies:
        if n!=only:exclude.append(bodies[n].get_rid())
    var p=PhysicsRayQueryParameters3D.create(Vector3(x,6,z),Vector3(x,3,z),1,exclude)
    p.hit_back_faces=true
    return world.direct_space_state.intersect_ray(p)
func run():
    var args=OS.get_cmdline_user_args()
    if args.size()!=2:quit(2);return
    var doc=GLTFDocument.new()
    var state=GLTFState.new()
    require(doc.append_from_file(args[0],state)==OK,"import")
    if failed:quit(1);return
    var scene=doc.generate_scene(state)
    var view=SubViewport.new();view.world_3d=World3D.new();root.add_child(view)
    world=view.world_3d;parent=Node3D.new();view.add_child(parent);parent.add_child(scene);gather(scene)
    require(bodies.size()==26,"mesh count "+str(bodies.size()))
    await physics_frame
    await physics_frame
    var targets=["Front","Rear","Left","Right"]
    var result={}
    var total=0
    for side in targets:
        var name="Upper corrugated "+side
        require(bodies.has(name),"missing owner "+name+"; "+str(bodies.keys()))
        if failed:quit(1);return
        var long=side in ["Front","Rear"]
        var direction=-1.0 if side=="Front" or side=="Left" else 1.0
        # Blender Y maps to negative glTF Z, whereas Blender X is unchanged.
        var axis_sign=-direction if long else direction
        var outer=2.18 if long else 3.24
        var inner=0.0 if long else 1.06
        var half_outer=3.24 if long else 2.18
        var half_inner=1.06 if long else 0.0
        var all_hits=0;var inside=0;var edge_hits=0
        var max_delta=0.0
        var samples=[]
        for i in range(1,100):
            var t=float(i)/100.0
            var width=lerpf(half_outer,half_inner,t)
            var axial=axis_sign*lerpf(outer,inner,t)
            var base=lerpf(3.24,4.70,t)
            for j in range(-40,41):
                var u=width*float(j)/41.0
                var x=u if long else axial
                var z=axial if long else -u
                var q=ray(name,x,z)
                inside+=1
                if not q.is_empty():
                    all_hits+=1
                    max_delta=maxf(max_delta,absf(q.position.y-base))
                    if j==-40 or j==40:edge_hits+=1
                    samples.append(q.position.y)
                else:samples.append(null)
        total+=inside
        require(inside==8019 and all_hits==inside and edge_hits==198,"roof ray hole "+name+" "+str(all_hits)+"/"+str(inside))
        require(max_delta<0.0121,"roof height outside original amplitude "+name+" "+str(max_delta))
        result[name]={"rays":inside,"hits":all_hits,"near_hip_hits":edge_hits,"max_delta_m":max_delta,"heights":samples}
    var f=FileAccess.open(args[1],FileAccess.WRITE)
    f.store_string(JSON.stringify({"owners":bodies.size(),"total_rays":total,"fail":failed,"roof":result}))
    f.close()
    print("native roof coverage "+str(total)+" rays, fail="+str(failed))
    quit(1 if failed else 0)
