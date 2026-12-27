extends SceneTree
func gather(n:Node,meshes:Array[MeshInstance3D]):
 if n is MeshInstance3D: meshes.append(n)
 for c in n.get_children():gather(c,meshes)
func faces(o:MeshInstance3D)->PackedVector3Array:
 var a=PackedVector3Array()
 for v in o.mesh.get_faces():a.append(o.global_transform*v)
 return a
func hits(tris:PackedVector3Array,p:Vector3,q:Vector3)->Array:
 var result=[]
 for i in range(0,tris.size(),3):
  var h=Geometry3D.segment_intersects_triangle(p,q,tris[i],tris[i+1],tris[i+2])
  if h!=null:result.append(h.z)
 result.sort()
 return result
func inside(tris:PackedVector3Array,p:Vector3)->bool:
 var h=hits(tris,p,p+Vector3(0,0,3))
 var uniq=[]
 for z in h:
  if uniq.size()==0 or absf(z-uniq[-1])>.00001:uniq.append(z)
 return uniq.size()%2==1
func _initialize():call_deferred("run")
func run():
 var v=OS.get_cmdline_user_args()[0]
 var candidate=v=="candidate"
 var model=load("res://"+v+".glb").instantiate();root.add_child(model)
 var meshes:Array[MeshInstance3D]=[];gather(model,meshes)
 if meshes.size()!=(780 if candidate else 772):print("count");quit(2);return
 var jambs=[];var leaves=[];var brackets=[];var pins=[]
 for m in meshes:
  var n=str(m.name)
  if n.begins_with("Service pod entrance nib"):jambs.append(m)
  if n.contains("restroom") or n.contains("Restroom"):
   if n.contains("hinge bracket"):brackets.append(m)
   elif n.contains("hinge pin"):pins.append(m)
   elif n.to_lower().contains("leaf"):leaves.append(m)
 print("JAMBS ",jambs.map(func(x):return x.name)," LEAVES ",leaves.map(func(x):return x.name)," BRACKETS ",brackets.map(func(x):return x.name)," PINS ",pins.map(func(x):return x.name))
 if brackets.size()!=(4 if candidate else 0) or pins.size()!=(4 if candidate else 0):quit(3);return
 # Use actual positions to match jambs; there may be an additional entrance nib elsewhere.
 var contacts=0;var min_jamb=1.0;var min_pin=1.0
 for x in [16.8,19.01]:
  for h in [.45,1.95]:
   var bracket:MeshInstance3D=null;var pin:MeshInstance3D=null
   if candidate:
    for b in brackets:
     var a=b.get_aabb();var c=b.global_transform*a.get_center()
     if absf(c.x-x)<.01 and absf(c.y-h)<.01:bracket=b
    for b in pins:
     var a=b.get_aabb();var c=b.global_transform*a.get_center()
     if absf(c.x-x)<.01 and absf(c.y-h)<.01:pin=b
    if bracket==null or pin==null:quit(4);return
   for dx in [-.006,0.0,.006]:
    for dy in [-.02,0.0,.02]:
     var p=Vector3(x+dx,h+dy,.035);var q=Vector3(x+dx,h+dy,.15)
     var jh=[]
     for j in jambs:
      var z=hits(faces(j),p,q)
      if z.size()>0:jh.append_array(z)
     jh.sort()
     if jh.size()<1 or absf(jh[-1]-.065)>.0001:print("jamb ray ",x," ",h," ",dx," ",dy," ",jh);quit(5);return
     if candidate:
      var a=hits(faces(bracket),p,q);var b=hits(faces(pin),p,q)
      if a.size()<2 or b.size()<2:print("miss ",a," ",b);quit(6);return
      var j=a[0];var m=jh[-1]-j;var n=a[-1]-b[0]
      if m<.0049 or n<=0:print("connection ",m," ",n);quit(7);return
      min_jamb=minf(min_jamb,m);min_pin=minf(min_pin,n);contacts+=1
 print("CONTACTS ",contacts," /36 min_jamb=",min_jamb," min_pin=",min_pin)
 if leaves.size()!=2:quit(8);return
 var checked=0;var own_contact=0;var min_clear=1.0
 for leaf in leaves:
  var start=leaf.global_transform
  var x=start.origin.x
  var my_pins:Array[PackedVector3Array]=[]
  if candidate:
   for p in pins:
    if absf((p.global_transform*p.get_aabb().get_center()).x-x)<.01:my_pins.append(faces(p))
   if my_pins.size()!=2:quit(9);return
  for k in range(313):
   var angle=-180.0+k*.25
   leaf.global_transform=Transform3D(Basis(Vector3.UP,deg_to_rad(angle)),start.origin)
   var f=faces(leaf)
   var min_z=1000.0
   for point in f:min_z=minf(min_z,point.z)
   if min_z<.09599:print("unexpected leaf extent ",angle," ",min_z);quit(10);return
   min_clear=minf(min_clear,min_z-.087)
   for h in [.45,1.95]:
    var point=leaf.global_transform*Vector3(.006,h-start.origin.y,-.004)
    if not inside(f,point):print("leaf point not interior ",angle," ",point);quit(11);return
    if candidate:
     var ok=false
     for pin in my_pins:
      if inside(pin,point):ok=true
     if not ok:print("missing pin overlap ",angle," ",point);quit(12);return
     own_contact+=1
   checked+=1
  leaf.global_transform=start
 print("POSES ",checked," own_hinge_contacts=",own_contact," bracket_clear_m=",min_clear)
 quit(0)
