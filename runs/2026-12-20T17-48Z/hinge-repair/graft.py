import copy,json,struct,pathlib,hashlib,sys
d=pathlib.Path(sys.argv[1])
def read(p):
 b=p.read_bytes();magic,ver,total=struct.unpack_from("<III",b,0);assert (magic,ver,total)==(0x46546c67,2,len(b))
 n,t=struct.unpack_from("<II",b,12);assert t==0x4e4f534a
 j=json.loads(b[20:20+n]);off=20+n;bn,bt=struct.unpack_from("<II",b,off);assert bt==0x004e4942
 return j,b[off+8:off+8+bn]
old,origbin=read(d/"original.glb");sup,supbin=read(d/"supports.glb")
assert len(old["nodes"])==len(old["meshes"])==772 and len(sup["nodes"])==len(sup["meshes"])==8
assert old["materials"][6]["name"]=="navy" and sup["materials"][0]["name"]=="navy"
new=copy.deepcopy(old);data=bytearray(origbin);amap={};vmap={}
def map_view(i):
 if i not in vmap:
  v=copy.deepcopy(sup["bufferViews"][i]);assert v["buffer"]==0
  at=v.get("byteOffset",0);n=v["byteLength"];assert 0<=at<=at+n<=len(supbin)
  while len(data)%4:data.append(0)
  v["byteOffset"]=len(data);data.extend(supbin[at:at+n])
  vmap[i]=len(new["bufferViews"]);new["bufferViews"].append(v)
 return vmap[i]
def map_acc(i):
 if i not in amap:
  a=copy.deepcopy(sup["accessors"][i]);assert "sparse" not in a
  a["bufferView"]=map_view(a["bufferView"])
  amap[i]=len(new["accessors"]);new["accessors"].append(a)
 return amap[i]
for j,node in enumerate(sup["nodes"]):
 assert set(node)=={"mesh","name"} and node["mesh"]==j
 mesh=copy.deepcopy(sup["meshes"][j])
 for p in mesh["primitives"]:
  assert p["material"]==0 and set(p["attributes"])=={"POSITION","NORMAL","TEXCOORD_0"}
  p["attributes"]={k:map_acc(v) for k,v in p["attributes"].items()}
  p["indices"]=map_acc(p["indices"]);p["material"]=6
 ni=len(new["nodes"]);mi=len(new["meshes"]);new["meshes"].append(mesh)
 new["nodes"].append({"name":node["name"],"mesh":mi});new["scenes"][new["scene"]]["nodes"].append(ni)
while len(data)%4:data.append(0)
new["buffers"][0]["byteLength"]=len(data)
for field in ["nodes","meshes","accessors","bufferViews"]:
 assert new[field][:len(old[field])]==old[field]
assert data[:len(origbin)]==origbin
for field in old:
 if field not in {"nodes","meshes","accessors","bufferViews","buffers","scenes"}:assert new[field]==old[field]
assert new["scenes"][new["scene"]]["nodes"][:len(old["scenes"][old["scene"]]["nodes"])]==old["scenes"][old["scene"]]["nodes"]
js=json.dumps(new,separators=(",",":"),ensure_ascii=False).encode()
js+=b" "*((-len(js))%4)
out=struct.pack("<III",0x46546c67,2,12+8+len(js)+8+len(data))+struct.pack("<II",len(js),0x4e4f534a)+js+struct.pack("<II",len(data),0x004e4942)+data
(d/"candidate.glb").write_bytes(out)
print("protected",len(old["nodes"]),"new",len(new["nodes"]),"bin prefix",len(origbin),"added bytes",len(data)-len(origbin),"sha",hashlib.sha256(out).hexdigest())
