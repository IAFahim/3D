extends SceneTree
var target="Street sash 0_0 replaceable glass"
var sibling="Street sash 0_0 replaceable glass_001"
var panes:Array[Dictionary]=[]
var baseline:Dictionary={}
var checks=0
var transitions=0
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D:meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func _initialize():call_deferred("run")
func add_building(i:int,use_kit:bool)->bool:
 var parent=Node3D.new();root.add_child(parent);parent.position.x=30*i
 parent.add_child(load("res://exterior.glb").instantiate())
 var meshes:Array[MeshInstance3D]=[];gather(parent,meshes)
 if meshes.size()!=1335:print("ERROR exterior ",meshes.size());return false
 if use_kit:
  parent.add_child(load("res://kit.glb").instantiate())
  meshes.clear();gather(parent,meshes)
 if meshes.size()!=(1410 if use_kit else 1335):print("ERROR kit ",meshes.size());return false
 var key_count=0;var pane:Dictionary={}
 for m in meshes:
  var name=str(m.name).replace(".","_")
  var c=CollisionShape3D.new();c.shape=m.mesh.create_trimesh_shape();c.shape.backface_collision=true
  var b=StaticBody3D.new();b.set_meta("owner_key",name);b.set_meta("instance",i);m.add_child(b);b.add_child(c)
  if name==target or name==sibling:
   key_count+=1;pane[name]={"mesh":m,"shape":c,"transform":m.transform,"data":m.mesh,"detached":false}
 if key_count!=2:print("ERROR pane names ",key_count);return false
 panes.append(pane)
 return true
func state_change(instance:int,key:String,detached:bool,stale:bool=false):
 var entry=panes[instance][key]
 if entry.detached==detached:return
 entry.detached=detached;entry.mesh.visible=not detached
 if not stale:entry.shape.disabled=detached
 panes[instance][key]=entry
 transitions+=1
 await physics_frame;await physics_frame
func snapshots()->Array:
 var samples=[]
 for x in [-4.30,-4.15,-4.0,-3.85,-3.66]:
  for y in [1.2,1.5,1.8,2.1,2.4]:samples.append([x,y,target])
 samples.append([-3.0,1.8,sibling])
 samples.append([-3.47,1.8,"Street sash 0_0 frame_001"])
 samples.append([-4.0,1.025,"Street sash 0_0 head or bottom"])
 samples.append([-4.0,2.644,"Street sash 0_0 head or bottom_001"])
 return samples
func verify(stage:String,detached:bool)->bool:
 var found=0;var cleared=0;var space=root.world_3d.direct_space_state
 for i in range(2):
  for key in [target,sibling]:
   var entry=panes[i][key]
   var expected_detached=(i==0 and key==target and detached)
   if entry.detached!=expected_detached or entry.mesh.visible==expected_detached or entry.shape.disabled!=expected_detached:
    print("STATE MISMATCH ",stage," ",i," ",key," detached=",entry.detached," visible=",entry.mesh.visible," disabled=",entry.shape.disabled)
    return false
   if entry.mesh.transform!=entry.transform or entry.mesh.mesh!=entry.data:print("IDENTITY MISMATCH");return false
  for s in snapshots():
   for side in [0,1]:
    var origin=Vector3(s[0]+30*i,s[1],6.8 if side==0 else 6.0)
    var end=Vector3(s[0]+30*i,s[1],6.0 if side==0 else 6.8)
    var q=PhysicsRayQueryParameters3D.create(origin,end,1);q.hit_back_faces=true
    var hit=space.intersect_ray(q)
    var id=str(i)+"/"+str(s)+"/"+str(side)
    if i==0 and detached and s[2]==target:
     if not hit.is_empty():print("ERROR intended clear ",stage," ",id," owner=",hit.collider.get_meta("owner_key"));return false
     cleared+=1
    else:
     if hit.is_empty() or hit.collider.get_meta("owner_key")!=s[2] or hit.collider.get_meta("instance")!=i:
      print("ERROR owner ",stage," ",id," actual=", "none" if hit.is_empty() else hit.collider.get_meta("owner_key"));return false
     if stage=="baseline":baseline[id]=hit.position
     elif baseline[id].distance_to(hit.position)>0.000001:
      print("ERROR distance ",stage," ",id," ",hit.position," ",baseline[id]);return false
     found+=1
     checks+=1
 print("STAGE ",stage," hits=",found," clear=",cleared," transitions=",transitions)
 return true
func negative_ray(key:String)->bool:
 var q=PhysicsRayQueryParameters3D.create(Vector3(-4,1.8,6.8),Vector3(-4,1.8,6),1);q.hit_back_faces=true
 var hit=root.world_3d.direct_space_state.intersect_ray(q)
 return not hit.is_empty() and hit.collider.get_meta("owner_key")==key and hit.collider.get_meta("instance")==0
func run():
 var args=OS.get_cmdline_user_args();var mode=args[0];var use_kit=args[1]=="kit"
 if not add_building(0,use_kit) or not add_building(1,use_kit):quit(1);return
 await physics_frame;await physics_frame
 if not verify("baseline",false):quit(2);return
 if mode=="stale":
  await state_change(0,target,true,true)
  if not negative_ray(target):print("ERROR stale negative no collision");quit(3);return
  if verify("stale",true):print("ERROR stale undetected");quit(4);return
  print("STALE visual hidden but native ray still hits selected");quit(0);return
 if mode=="wrong":
  await state_change(0,sibling,true)
  if not negative_ray(target):print("ERROR wrong negative selected changed");quit(5);return
  var sibling_ray=PhysicsRayQueryParameters3D.create(Vector3(-3,1.8,6.8),Vector3(-3,1.8,6),1);sibling_ray.hit_back_faces=true
  if not root.world_3d.direct_space_state.intersect_ray(sibling_ray).is_empty():print("ERROR wrong negative sibling ray not cleared");quit(5);return
  if verify("wrong",true):print("ERROR wrong owner undetected");quit(6);return
  print("WRONG owner selected ray still hit, sibling ray clear");quit(0);return
 for stage in ["detach","detach-idempotent","reset","reset-idempotent","detach-next","reset-next"]:
  var detached=stage.begins_with("detach")
  await state_change(0,target,detached)
  if not verify(stage,detached):quit(7);return
 if transitions!=4:print("ERROR transitions");quit(8);return
 print("PASS mode=",mode," kit=",use_kit," unchanged_hit_checks=",checks," transitions=",transitions)
 quit(0)
