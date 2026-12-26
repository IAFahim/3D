extends SceneTree

func get_meshes(node:Node, meshes:Array[MeshInstance3D]):
 if node is MeshInstance3D: meshes.append(node)
 for c in node.get_children(): get_meshes(c,meshes)
func faces(o:MeshInstance3D)->PackedVector3Array:
 var raw=o.mesh.get_faces()
 var out=PackedVector3Array()
 for v in raw: out.append(o.global_transform*v)
 return out
func hits(tris:PackedVector3Array, p:Vector3, q:Vector3)->Array:
 var found=[]
 for i in range(0,tris.size(),3):
  var h=Geometry3D.segment_intersects_triangle(p,q,tris[i],tris[i+1],tris[i+2])
  if h!=null: found.append(h.y)
 found.sort()
 return found
func find_mesh(meshes:Array[MeshInstance3D], needle:String)->MeshInstance3D:
 for o in meshes:
  if str(o.name)==needle:return o
 return null
func _initialize():
 call_deferred("run")
func run():
 var argv=OS.get_cmdline_user_args()
 var variant=argv[0]
 var model=load("res://"+variant+".glb").instantiate()
 root.add_child(model)
 var meshes:Array[MeshInstance3D]=[]
 get_meshes(model,meshes)
 var candidate=variant=="candidate"
 print("OWNERS ",meshes.size())
 if meshes.size()!=(772 if candidate else 766):quit(2);return
 var centers=[-14.922000038146972,-13.617999923706055,-13.352000343322754,-12.048000228881836,-11.781999694824218,-10.477999580383301]
 var contacts=0
 var worst=0.0
 var min_embed=100.0
 for i in range(6):
  var group=i/2
  var suffix="" if group==0 else "_00"+str(group)
  # Godot glTF importer may sanitize dots to underscores. Find by mesh name prefix/order.
  var leds:Array[MeshInstance3D]=[];var trans:Array[MeshInstance3D]=[];var supports:Array[MeshInstance3D]=[]
  for m in meshes:
   var name=str(m.name)
   if name.begins_with("Counter head wayfinding ledge"):leds.append(m)
   if name.begins_with("Ticket service-window top transom"):trans.append(m)
   if name.begins_with("Counter head support"):supports.append(m)
  if leds.size()!=3 or trans.size()!=3 or supports.size()!=(6 if candidate else 0):print("wrong source names",leds.size()," ",trans.size()," ",supports.size());quit(3);return
  var lf=faces(leds[group]);var tf=faces(trans[group]);var sf=faces(supports[i]) if candidate else PackedVector3Array()
  for dx in [-0.02,0.0,0.02]:
   for z in [2.38,2.42,2.46]:
    var x=centers[i]+dx
    var l=hits(lf,Vector3(x,3.0,z),Vector3(x,2.2,z))
    var t=hits(tf,Vector3(x,3.0,z),Vector3(x,2.2,z))
    if l.size()<2 or t.size()<2:print("missing bound");quit(4);return
    var ledge_bottom=l[0];var transom_top=t[-1]
    if abs(ledge_bottom-transom_top-0.16)>0.00001:print("original surfaces moved");quit(5);return
    if candidate:
     var h=hits(sf,Vector3(x,3.0,z),Vector3(x,2.2,z))
     if h.size()<2:print("no support",i," ",x," ",z);quit(6);return
     var embed_lower=transom_top-h[0];var embed_upper=h[-1]-ledge_bottom
     if abs(embed_lower-0.001)>0.00001 or abs(embed_upper-0.001)>0.00001:print("bad embed ",embed_lower," ",embed_upper);quit(7);return
     min_embed=min(min_embed, min(embed_lower,embed_upper))
     worst=max(worst,max(abs(embed_lower-0.001),abs(embed_upper-0.001)))
     contacts+=1
 print("CONTACTS ",contacts," /54 MIN_EMBED_M ",min_embed," MAX_ERROR_M ",worst)
 quit(0)
