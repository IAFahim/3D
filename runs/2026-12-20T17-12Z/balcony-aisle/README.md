# Aftabnagar upstairs lounge aisle repair

**Draft, not approved.** Both upper balcony door leaves intersected the original optional furnishings in 62 of 185 fixed-angle native box queries per door. A native walking fixture was also physically blocked by the original rug at each upper lounge approach.

Corrected optional kit SHA-256 `0666914dddf81fc2947cfdb5c1cfd5c8fb11f7c40da279561dc9eb8a70527be5`: eight sofa nodes (four per floor) move 0.90 m inward; twelve table/foot/rug nodes (six per floor) move 0.80 m inward (glTF −Z). Exactly 20 node translations; the other 61 kit nodes, all original local mesh/accessor/material/texture attributes, complete 81,140-byte BIN, ground floor furnishing geometry and exterior SHA `75a289105ddfb6fbaa240651f2deff9eb403b0ead7407be6d0602ad5bd1ffdc7` are unchanged. Reopened exact editable source SHA `b5874c1f7a495af9fd7a54f18e2e0e86e9d33a7aada4813c5cd7f236ff724197` has 1,407 other protected object records unchanged; target geometry/UV/material and 22 material graphs, six actions, four packed image bytes and decoded pixels unchanged. Four former inherited absolute packed descriptors were made relative to the existing image paths. Actual selected source export matches oriented local geometry/normal/UV triangles, materials and translations within 1 µm. Three independent scoped reviews passed.

Matched [before](before.png) and [after](after.png) are actual same-camera isolated first upper lounge layout views, with other levels hidden. They show the furniture moved inward for the tested aisle, not repaired furniture support or a full-room render.

## Native Godot 4.8 proof

Exact original optional GLB from [a40bed3359](https://github.com/IAFahim/3D/blob/a40bed3359a7ece7430f827f81b3f75ba5618145/runs/2026-12-20T17-12Z/interior/Aftabnagar-Optional-Core.glb) SHA `bf18f7a95d05d953bffadd75d836c658e662a9d0157542828237a1b891614f7b`, current repaired optional GLB, unchanged exterior. Import as original.glb, candidate.glb and exterior.glb in a temporary Godot 4.8 project with [project.godot](project.godot), [route.gd](route.gd), and [sweep.gd](sweep.gd).

Each leaf/handle query uses the exact imported box bounds at 185 sampled authored angles from 88° to 180° in half-degree increments against all 81 optional mesh colliders. Results: 62→0 leaf intersections per upper floor; handle remains zero. This is not a continuous sweep across all exterior/environment geometry.

Each corrected open-door route is 16.86 m round trip with all 1,687 native move_and_slide movement/floor checks per upper floor, body.is_on_floor true. The small transition has up to 12.418 mm center-ray separation with native support; not a ≤5 mm flat-foot claim. Both original open routes stop on the actual rug at 394 checks and both closed-leaf candidate controls stop on the intended leaf at 754 checks. No original historical 89-checkpoint/18.19 m replay, full apartment circulation, furniture grounding, structural or whole-building approval.

### `godot --headless --path . --script route.gd -- candidate 1 closed` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual closed door Native_Balcony 1 privacy and rain door · removable leaf floor=1 pos=(-3.970009, 4.247419, 6.061779) checks=754
```

### `godot --headless --path . --script route.gd -- candidate 1 open` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS roundtrip floor=1 samples=1687 path=16.8599783238024 max_foot=0.01241419792175 end=(-1.1, 4.247427, 1.4) owners=["Native_Lounge parquet finish_001", "Native_Apartment bearing slab 1", "Native_Inset balcony deck", "Native_Apartment bearing slab 1", "Native_Lounge parquet finish_001"]
```

### `godot --headless --path . --script route.gd -- candidate 2 closed` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual closed door Native_Balcony 2 privacy and rain door · removable leaf floor=2 pos=(-3.970008, 7.367419, 6.061572) checks=754
```

### `godot --headless --path . --script route.gd -- candidate 2 open` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS roundtrip floor=2 samples=1687 path=16.8599935984239 max_foot=0.01241729736328 end=(-1.1, 7.367427, 1.4) owners=["Native_Lounge parquet finish_002", "Native_Apartment bearing slab 2", "Native_Inset balcony deck_001", "Native_Apartment bearing slab 2", "Native_Lounge parquet finish_002"]
```

### `godot --headless --path . --script route.gd -- original 1 open` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual original furniture Native_Loose jute rug_001 floor=1 pos=(-1.389881, 4.24795, 5.049981) checks=394
```

### `godot --headless --path . --script route.gd -- original 2 open` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual original furniture Native_Loose jute rug_002 floor=2 pos=(-1.389887, 7.367949, 5.05) checks=394
```

### `godot --headless --path . --script sweep.gd -- original` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS arm=original floor=1 poses=185 any=62 leaf=62 handle=0 names=["Native_Deep lounge seat_001", "Native_Lounge arm low_001"]
PASS arm=original floor=2 poses=185 any=62 leaf=62 handle=0 names=["Native_Deep lounge seat_002", "Native_Lounge arm low_002"]
```

### `godot --headless --path . --script sweep.gd -- candidate` — exit 0

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS arm=candidate floor=1 poses=185 any=0 leaf=0 handle=0 names=[]
PASS arm=candidate floor=2 poses=185 any=0 leaf=0 handle=0 names=[]
```

