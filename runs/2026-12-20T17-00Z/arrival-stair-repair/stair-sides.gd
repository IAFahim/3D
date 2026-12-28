extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func ray(world:World3D,p:Vector3,q:Vector3)->Array:
 var found=[];var excluded:Array[RID]=[]
 for count in range(5):
  var hit=world.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(p,q,1,excluded))
  if hit.is_empty():break
  found.append([str(hit.collider.name),hit.position]);excluded.append(hit.rid)
 return found
func label(i:int)->String:return "Native_Arrival stair · tread %d"%i
func test_hits(world:World3D,x:float,sign:float,y:float,z:float,expected:Array)->bool:
 var h=ray(world,Vector3(x+sign*.08,y,z),Vector3(x-sign*.045,y,z));var names=[]
 for q in h:
  if absf(q[1].x-x)>.000005:return false
  names.append(q[0])
 names.sort();expected.sort()
 if names!=expected:print("HIT MISMATCH ",x," ",y," ",z," actual=",names," expected=",expected);return false
 return true
func run():
 var variant=OS.get_cmdline_user_args()[0];var candidate=variant=="candidate";var model=load("res://"+variant+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=252:print("ERROR mesh count ",meshes.size());quit(2);return
 var count=0
 for m in meshes:
  if not str(m.name).begins_with("Arrival stair · tread "):continue
  var b=StaticBody3D.new();b.name="Native_"+str(m.name);m.add_child(b);var s=CollisionShape3D.new();s.shape=m.mesh.create_trimesh_shape();s.shape.backface_collision=true;b.add_child(s);count+=1
 if count!=4:print("ERROR count",count);quit(3);return
 await physics_frame;await physics_frame
 var world=root.get_world_3d();var overlap=0;var control=0
 for i in range(1,4):
  var lo=7.45-.22*(i-1);var hi=lo+.02;var ymin=-.70;var ymax=-.70+.14*i
  for side in [0,1]:
   var x=-4.375 if side==0 else -2.525;var sign=-1.0 if side==0 else 1.0
   for k in range(3):
    var y=lerpf(ymin,ymax,float(k+1)/4)
    for j in range(3):
     var z=lerpf(lo,hi,float(j+1)/4)
     if not test_hits(world,x,sign,y,z,[label(i+1)] if candidate else [label(i),label(i+1)]):quit(4);return
     overlap+=1
    if not test_hits(world,x,sign,y,hi+.01,[label(i)]) or not test_hits(world,x,sign,y,lo-.01,[label(i+1)]):quit(5);return
    control+=2
 print("PASS side variant=",variant," overlap_samples=",overlap," duplicate_samples=",0 if candidate else overlap," adjacent_controls=",control);quit(0)
