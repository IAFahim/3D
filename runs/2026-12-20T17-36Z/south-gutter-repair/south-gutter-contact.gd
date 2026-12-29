extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func hit(x:float,y:float,z0:float,z1:float,mask:int,w:World3D,exclude:Array[RID]=[])->Dictionary:
 return w.direct_space_state.intersect_ray(PhysicsRayQueryParameters3D.create(Vector3(x,y,z0),Vector3(x,y,z1),mask,exclude))
func owner(h:Dictionary)->String:return "" if h.is_empty() else str(h.collider.name)
func run():
 var args=OS.get_cmdline_user_args()
 if args.size()!=2 or args[0] not in ["original","candidate"] or args[1] not in ["characterize","require-contact"]:print("ERROR arguments");quit(2);return
 var arm=args[0];var cand=arm=="candidate"
 var model=load("res://"+arm+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=(716 if cand else 715):print("ERROR owner count ",meshes.size());quit(2);return
 var names={"Drip gutter and insulated fascia_001":1,"Working rainwater visual downpipe_001":2,"North gutter visual connector":4,"Drip gutter and insulated fascia":8,"Working rainwater visual downpipe":16,"South gutter visual connector":32}
 var found={};var bodies={}
 for m in meshes:
  var n=str(m.name)
  if not names.has(n):continue
  if found.has(n):print("ERROR duplicate ",n);quit(3);return
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.name=n;b.collision_layer=int(names[n]);m.add_child(b);b.add_child(c);bodies[n]=b;found[n]=true
 if found.size()!=(6 if cand else 5):print("ERROR target count ",found.size());quit(3);return
 await physics_frame;await physics_frame
 var world=root.get_world_3d()
 var north=0;var south=0;var ends=0;var omissions=0;var min_embed=INF;var max_embed=0.
 for x in [.17,.20,.23]:
  for y in [5.581,5.588,5.595]:
   var a=hit(x,y,-8.06575,-8.32,1,world);var b=hit(x,y,-8.06575,-7.8,2,world)
   var c=hit(x,y,-8.2,-7.9,4,world);var d=hit(x,y,-7.9,-8.2,4,world)
   if owner(a)!="Drip gutter and insulated fascia_001" or owner(b)!="Working rainwater visual downpipe_001" or owner(c)!="North gutter visual connector" or owner(d)!="North gutter visual connector":print("ERROR north owners");quit(4);return
   if absf(b.position.z-a.position.z-.0405)>.00002 or a.position.z-c.position.z<.0059 or a.position.z-c.position.z>.0061 or d.position.z-b.position.z<.0059 or d.position.z-b.position.z>.0061:print("ERROR north gap/embed");quit(4);return
   north+=1
   if not hit(x,y,-8.2,-7.9,32,world).is_empty():print("ERROR south bounds at north");quit(4);return
 for x in [14.87,14.9,14.93]:
  for y in [5.598,5.609,5.619]:
   var a=hit(x,y,2.28575,2.6,8,world);var b=hit(x,y,2.28575,2.05,16,world)
   if owner(a)!="Drip gutter and insulated fascia" or owner(b)!="Working rainwater visual downpipe" or absf(a.position.z-b.position.z-.0805)>.00002:print("ERROR south original ends");quit(5);return
   south+=1
   var c=hit(x,y,2.05,2.6,32,world);var d=hit(x,y,2.6,2.05,32,world)
   if cand:
    if owner(c)!="South gutter visual connector" or owner(d)!="South gutter visual connector":print("ERROR south connector");quit(6);return
    var left=b.position.z-c.position.z;var right=d.position.z-a.position.z
    if left<.0059 or left>.0061 or right<.0059 or right>.0061:print("ERROR south embed ",left," ",right);quit(6);return
    min_embed=minf(min_embed,minf(left,right));max_embed=maxf(max_embed,maxf(left,right));ends+=2
    var ex:Array[RID]=[bodies["South gutter visual connector"].get_rid()]
    if not hit(x,y,2.05,2.6,32,world,ex).is_empty() or not hit(x,y,2.6,2.05,32,world,ex).is_empty():print("ERROR own omission");quit(7);return
   elif not c.is_empty() or not d.is_empty():print("ERROR spurious baseline connector");quit(7);return
   omissions+=2
   if not hit(x,y,2.05,2.6,4,world).is_empty():print("ERROR north bounds at south");quit(7);return
 print("CONTACTS arm=",arm," north=",north," south_original=",south," south_ends=",ends," omissions=",omissions," min_embed=",min_embed," max_embed=",max_embed)
 if args[1]=="require-contact" and ends!=18:print("FAIL required south contact ",ends,"/18");quit(10);return
 print("PASS ",arm," ",args[1]);quit(0)
