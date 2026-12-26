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
    var p=PhysicsRayQueryParameters3D.create(Vector3(x,6,z),Vector3(x,2.40,z),1,exclude)
    p.hit_back_faces=true
    return world.direct_space_state.intersect_ray(p)
func run():
    var args=OS.get_cmdline_user_args()
    if args.size()!=3 or args[2] not in ["stock","red","final"]:quit(2);return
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
    for tier in ["Upper","Lower"]:
      for side in targets:
        var name=tier+" corrugated "+side
        require(bodies.has(name),"missing owner "+name+"; "+str(bodies.keys()))
        if failed:quit(1);return
        var long=side in ["Front","Rear"]
        var direction=-1.0 if side=="Front" or side=="Left" else 1.0
        # Blender Y maps to negative glTF Z, whereas Blender X is unchanged.
        var axis_sign=-direction if long else direction
        var upper=tier=="Upper"
        var outer=(2.18 if long else 3.24) if upper else (3.58 if long else 4.62)
        var inner=(0.0 if long else 1.06) if upper else (1.92 if long else 3.02)
        var half_outer=(3.24 if long else 2.18) if upper else (4.62 if long else 3.58)
        var half_inner=(1.06 if long else 0.0) if upper else (3.02 if long else 1.92)
        var all_hits=0;var inside=0;var edge_hits=0
        var max_delta=0.0
        var samples=[]
        for i in range(1,100):
            var t=float(i)/100.0
            var width=lerpf(half_outer,half_inner,t)
            var axial=axis_sign*lerpf(outer,inner,t)
            var base=lerpf(3.24,4.70,t) if upper else lerpf(2.41,3.04,t)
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
    var seats=[]
    var centers=[]
    var xs=[-4.16,-2.82,-0.96,0.96,2.82,4.16]
    for x in xs:
        var zs=[-3.15,-1.12,1.12,3.15] if absf(x)>4.0 else [-3.15,3.15]
        for z in zs:
            for i in range(11):
                var u=x-0.0195+float(i)*0.0039
                for j in range(11):
                    var v=z-0.0195+float(j)*0.0039
                    var roof_height=-1.0
                    for side in targets:
                        var hit=ray("Lower corrugated "+side,u,v)
                        if not hit.is_empty():roof_height=maxf(roof_height,hit.position.y)
                    var seat_hit=ray("Timber bearing seats under veranda roof",u,v)
                    require(roof_height>0 and not seat_hit.is_empty(),"missing seat or lower roof support ray")
                    if failed:quit(1);return
                    var gap=(roof_height-seat_hit.position.y)*1000.0
                    seats.append(gap)
                    if i==5 and j==5:centers.append(gap)
    require(seats.size()==1936 and centers.size()==16,"exact seat sample count")
    var min_gap=seats.min(); var max_gap=seats.max()
    var good_gap=0
    for g in seats:
        if absf(g-.6)<=.005:good_gap+=1
    var within_native_band=0
    for g in seats:
        if g>0.0 and g<1.0:within_native_band+=1
    if args[2]=="final":require(within_native_band==1936,"native bearing-seat top hit/gap gate")
    if args[2]=="red":require(min_gap<0.0 and max_gap>1.0,"old fitted seats must fail corrected-roof control")
    result["seats"]={"sample_count":1936,"min_gap_mm":min_gap,"max_gap_mm":max_gap,"within_tolerance":good_gap,"within_native_0_to_1mm":within_native_band,"centers_mm":centers,"samples_mm":seats}
    var f=FileAccess.open(args[1],FileAccess.WRITE)
    f.store_string(JSON.stringify({"owners":bodies.size(),"total_rays":total,"fail":failed,"roof":result}))
    f.close()
    print("native roof coverage "+str(total)+" rays, fail="+str(failed))
    quit(1 if failed else 0)
