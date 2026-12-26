import struct, json, pathlib, hashlib, sys

path = pathlib.Path(sys.argv[1])
p = path.read_bytes()
assert hashlib.sha256(p).hexdigest() == '6fb29d8c55fe9ad4f299caa8facc95303d44355510198793a3880b9148dda71c'
size = struct.unpack_from('<I', p, 12)[0]
g = json.loads(p[20:20 + size])
binary = p[28 + size:]
node = g['nodes'][18]
assert node['name'] == 'Entrance_Hinge_Right'
primitive = g['meshes'][node['mesh']]['primitives'][0]

def read(index):
    accessor = g['accessors'][index]
    view = g['bufferViews'][accessor['bufferView']]
    offset = view.get('byteOffset', 0) + accessor.get('byteOffset', 0)
    fmt = {5126: 'f', 5123: 'H', 5125: 'I'}[accessor['componentType']]
    count = {'VEC3': 3, 'SCALAR': 1}[accessor['type']]
    width = struct.calcsize('<' + fmt * count)
    assert view.get('byteStride', width) == width
    return [struct.unpack_from('<' + fmt * count, binary, offset + j * width)
            for j in range(accessor['count'])]

vertices = read(primitive['attributes']['POSITION'])
indices = [x[0] for x in read(primitive['indices'])]
parent = {x: x for x in vertices}

def root(x):
    while parent[x] != x:
        x = parent[x]
    return x

for a, b, c in zip(indices[::3], indices[1::3], indices[2::3]):
    parent[root(vertices[b])] = root(vertices[a])
    parent[root(vertices[c])] = root(vertices[a])

groups = {}
for x in set(vertices):
    groups.setdefault(root(x), []).append(x)

parts = sorted(sorted(v) for v in groups.values())
assert len(parts) == 4
for part in parts:
    assert len(part) == 8
    assert all(len({p[axis] for p in part}) == 2 for axis in range(3))
pathlib.Path(sys.argv[2]).write_text(json.dumps(parts))
