# Buriganga joined native street-to-courtyard round trip — scoped proof

Godot 4.8.stable.official.6b1d9928d, 120 Hz. Unchanged exterior SHA-256 `94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945`; optional kit `2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c`. Exact [script](joined-street-route.gd) SHA-256 `62a9b57af81995abdec3ffe7da78eb9abb476122aeae5671ab5d8da42a1615d9`. Three independent scoped reviews passed.

The same 0.46 × 1.79 m native capsule travels from (3.35, 4.50) to (3.35, −3.02), then (13.90, −3.02), and returns (XZ metres; nominal 36.14 m). All 524 exterior and 10 optional native triangle-mesh colliders are included in the furnished arm. No position reassignment after spawn. Native horizontal sweeps, upward/forward/downward step sweeps and support collisions with center rays verify both 100 mm entrance rises and the six floor stages. Each arm has 3,564 accepted progressing iterations (7,128 total), two rises of 100.037 and 100.217 mm and the stage order 0,1,2,3,4,5,4,3,2,1,0. Thirty-seven descent-edge samples per arm have native capsule support yet a center-ray gap up to 100.043 mm. The three absent-support controls reject threshold, cool-room and east paving, not physical inability to traverse. No general locomotion, all-route replay, Unity, structural, performance or whole-building approval. Geometry unchanged.

Replay: copy unchanged GLBs to exterior.glb and kit.glb, import using [project configuration](joined-arch-project.godot) as project.godot. Run the saved controller:
```sh
godot --headless --path . -s joined-street-route.gd -- full 3.35 core
godot --headless --path . -s joined-street-route.gd -- full 3.35 kit
godot --headless --path . -s joined-street-route.gd -- missing_threshold 3.35 core
godot --headless --path . -s joined-street-route.gd -- missing_cool 3.35 core
godot --headless --path . -s joined-street-route.gd -- missing_paving 3.35 kit
```

## Actual native logs

```text
### full-core
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
ROUNDTRIP kit=false x=3.35 ticks=3567 floor_checks=3564 order=[0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0] native_stepups=2 edge_samples=37 max_center_gap=0.10004279345274 max_lateral=0.00000009536743 end=(3.35, 0.895092, 4.5)
### full-kit
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
ROUNDTRIP kit=true x=3.35 ticks=3567 floor_checks=3564 order=[0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0] native_stepups=2 edge_samples=37 max_center_gap=0.10004279345274 max_lateral=0.00000009536743 end=(3.35, 0.895092, 4.5)
### missing_threshold-core
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK missing kit=false mode=missing_threshold owner=Native_Compacted earth beneath ruin pos=(3.35, 0.895059, 3.129992) floor_checks=136
### missing_cool-core
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
BLOCK missing kit=false mode=missing_cool owner= pos=(6.850063, 1.095061, -3.02) floor_checks=1051
### missing_paving-kit
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
BLOCK missing kit=true mode=missing_paving owner= pos=(11.40012, 1.095056, -3.02) floor_checks=1506
```
