extends SceneTree
var meshes:Array[MeshInstance3D]=[]
func gather(n:Node):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c)
func _initialize():call_deferred("run")
func fail(s:String):
 push_error(s);quit(1)
func ray(space:PhysicsDirectSpaceState3D,a:Vector3,b:Vector3,mask:int)->Dictionary:
 var q=PhysicsRayQueryParameters3D.create(a,b,mask)
 q.hit_back_faces=true
 return space.intersect_ray(q)
func close(v:float,w:float)->bool:return absf(v-w)<.0002
func run():
 var args=OS.get_cmdline_user_args();var arm=args[0]
 var f=load("res://exterior.glb").instantiate();root.add_child(f);gather(f)
 if meshes.size()!=252:fail("core count");return
 var kit=load("res://"+("original-kit" if arm=="original" else "candidate-kit")+".glb").instantiate();root.add_child(kit);gather(kit)
 if meshes.size()!=(265 if arm=="original" else 277):fail("kit count");return
 var legs=0
 for m in meshes:
  var leg=str(m.name).begins_with("Bed ") and "sal timber foot" in str(m.name)
  if leg:legs+=1
  if leg and arm=="removed":continue
  var b=StaticBody3D.new();b.name=("L_" if leg else "N_")+str(m.name);b.collision_layer=4 if leg else (3 if "finished threshold floor" in str(m.name) else (9 if "bed frame" in str(m.name) else 1));b.collision_mask=0
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true;m.add_child(b);b.add_child(c)
 if legs!=(0 if arm=="original" else 12):fail("legs count "+str(legs));return
 await physics_frame;await physics_frame
 var world=(root as Window).world_3d
 var space=world.direct_space_state
 var bed_names=["North two-room sleeping range · bed frame","North two-room sleeping range · bed frame001","East grandparents wing · bed frame"]
 var floors=["North two-room sleeping range · finished threshold floor","North two-room sleeping range · finished threshold floor","East grandparents wing · finished threshold floor"]
 var center_groups=[[[ -4.65,-7.92],[-4.65,-6.10],[-3.33,-7.92],[-3.33,-6.10]],[[2.03,-7.92],[2.03,-6.10],[3.35,-7.92],[3.35,-6.10]],[[6.28,2.68],[6.28,4.00],[8.10,2.68],[8.10,4.00]]]
 var offsets=[Vector2.ZERO,Vector2(-.025,-.025),Vector2(.025,-.025),Vector2(-.025,.025),Vector2(.025,.025)]
 var floor_hits=0;var frame_hits=0;var leg_top=0;var leg_bottom=0
 for k in range(3):
  for l in range(4):
   var point=center_groups[k][l]
   for off in offsets:
    var x=point[0]+off.x;var z=point[1]+off.y
    var low=ray(space,Vector3(x,.32,z),Vector3(x,.23,z),2)
    var high=ray(space,Vector3(x,.32,z),Vector3(x,.425,z),8)
    if low.is_empty() or not close(low.position.y,.24) or not str(low.collider.name).ends_with(floors[k]):fail("floor "+str(low));return
    var hn="" if high.is_empty() else str(high.collider.name)
    if high.is_empty() or not close(high.position.y,.415) or not hn.begins_with("N_"+bed_names[k].replace("001","")):fail("frame "+str(high));return
    floor_hits+=1;frame_hits+=1
    var top=ray(space,Vector3(x,.425,z),Vector3(x,.405,z),4)
    var bottom=ray(space,Vector3(x,.230,z),Vector3(x,.250,z),4)
    if arm=="candidate":
     if top.is_empty() or bottom.is_empty() or not close(top.position.y,.416) or not close(bottom.position.y,.239) or top.collider!=bottom.collider:fail("leg contact "+str(top)+" "+str(bottom));return
     if top.position.y<=high.position.y or bottom.position.y>=low.position.y:fail("no overlap");return
     leg_top+=1;leg_bottom+=1
    elif not top.is_empty() or not bottom.is_empty():fail("unexpected removed leg");return
 # Actual upright shape intersections around 3 affected beds and protected interior controls.
 var shape=CapsuleShape3D.new();shape.radius=.23;shape.height=1.79
 var q=PhysicsShapeQueryParameters3D.new();q.shape=shape;q.collision_mask=15;q.margin=0.
 var mask=""
 var counts=[];var occupied=[]
 var rooms=[[-5.0,-.9,-8.1,-4.3],[ -.4,3.7,-8.1,-4.3],[5.0,8.3,-1.9,4.2]]
 for r in rooms:
  var total=0;var blocked=0
  for ix in range(int(round((r[1]-r[0])/.1))+1):
   for iz in range(int(round((r[3]-r[2])/.1))+1):
    var x=r[0]+ix*.1;var z=r[2]+iz*.1
    q.transform=Transform3D(Basis.IDENTITY,Vector3(x,.241+.895,z))
    var hit=not space.intersect_shape(q,1).is_empty()
    mask+="1" if hit else "0";total+=1
    if hit:blocked+=1
  counts.append(total);occupied.append(blocked)
 # Actual continuous native casts within open corridors adjacent to each bed.
 var paths=[[Vector2(-2.85,-7.90),Vector2(-2.85,-4.60)],[Vector2(1.55,-7.90),Vector2(1.55,-4.60)],[Vector2(6.28,2.20),Vector2(8.00,2.20)]]
 var route_checks=0
 for path in paths:
  var d:Vector2=path[1]-path[0];var steps=int(ceil(d.length()/.05))
  for i in range(steps):
   var a:Vector2=path[0]+d*float(i)/steps
   var b:Vector2=path[0]+d*float(i+1)/steps
   q.transform=Transform3D(Basis.IDENTITY,Vector3(a.x,.241+.895,a.y))
   if not space.intersect_shape(q,1).is_empty():fail("route start blocked "+str(a));return
   q.motion=Vector3(b.x-a.x,0,b.y-a.y)
   var result=space.cast_motion(q)
   if result.size()!=2 or result[0]<.99999:fail("route blocked "+str(a)+" "+str(result));return
   q.motion=Vector3.ZERO
   var h=ray(space,Vector3(b.x,.27,b.y),Vector3(b.x,.23,b.y),1)
   if h.is_empty() or not close(h.position.y,.24):fail("route support "+str(b));return
   route_checks+=1
 print("PASS arm=",arm," floor=",floor_hits," frame=",frame_hits," top=",leg_top," bottom=",leg_bottom," grid=",counts," occupied=",occupied," casts=",route_checks)
 print("MASK ",mask)
 quit(0)
