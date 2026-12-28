# Dhaka Turncourt boarding-number visibility: native fixed stance tests

Godot 4.8.stable.official.6b1d9928d, 120 Hz. Unchanged exterior SHA-256 `ff532d595f9e65e3030b1c076c57ee70eb9b7ca2895f018cb77b73c38808752f`, optional interior kit `df40590f25a582d10b574b6174ea268d9371cc20df7090245c8e87f86703c110`, [exact script](boarding-signs.gd) SHA-256 `038c99f46a7c99ab8789791e1705e6fec68e78061e99883d475211bfea6b6218`. Three independent scoped reviewers passed.

All 780 exterior / 910 combined mesh owners are imported to native triangle colliders in positive arms. One 0.46 × 1.79 m capsule per bay travels at fixed x = −12.6, 0, +12.6 m, z = −5.5 → −6.0 → −6.3 → −5.5 m, 1.6 m per round trip, no teleport after placement. Actual deck hit and floor state required; all unexpected contacts rejected. At the three stopped stance depths per bay, exact finite rays toward 26 selected north-facing raised numeral mesh owners hit the expected glyph (5, 11, 10 across three panels): 78 rays in each present arm. In controls only the 26 named numeral colliders are omitted (visual mesh unchanged); every corresponding ray instead hits the correct underlying intact panel. Four arms, 483 supported checks each (1,932), 312 sampled rays (156 glyph and 156 backing-panel hits). Foot deviation ≤4.610 mm. Neither whole wayfinding nor text legibility, actual boarding, all faces, interlane travel, production controller, structural or performance qualification. Geometry unchanged.

Replay the unchanged GLBs as exterior.glb and kit.glb in a temporary project with [this config](boarding-project.godot) as project.godot, import in Godot 4.8 then:
```sh
godot --headless --path . -s boarding-signs.gd -- core present
godot --headless --path . -s boarding-signs.gd -- kit present
godot --headless --path . -s boarding-signs.gd -- core removed
godot --headless --path . -s boarding-signs.gd -- kit removed
```

## Actual native logs
```text
### core-present
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE x=-12.6 eye=(-12.6, 1.730072, -5.5) glyphs=5 removed=false
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.0) glyphs=5 removed=false
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.3) glyphs=5 removed=false
ROUNDTRIP x=-12.6 checks=161 metres=1.59999942779541 max_foot=0.00042538642883 hits=15
STANCE x=0.0 eye=(0.0, 1.729984, -5.5) glyphs=11 removed=false
STANCE x=0.0 eye=(0.0, 1.730412, -6.0) glyphs=11 removed=false
STANCE x=0.0 eye=(0.0, 1.730416, -6.299998) glyphs=11 removed=false
ROUNDTRIP x=0.0 checks=161 metres=1.59999513626099 max_foot=0.00042657852173 hits=33
STANCE x=12.6 eye=(12.6, 1.730072, -5.5) glyphs=10 removed=false
STANCE x=12.6 eye=(12.6, 1.730424, -6.0) glyphs=10 removed=false
STANCE x=12.6 eye=(12.6, 1.730423, -6.3) glyphs=10 removed=false
ROUNDTRIP x=12.6 checks=161 metres=1.60000038146973 max_foot=0.00460917949677 hits=30
PASS kit=false removed=false floor_checks=483 firsthits=78 omitted_colliders=0
### kit-present
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE x=-12.6 eye=(-12.6, 1.730072, -5.5) glyphs=5 removed=false
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.0) glyphs=5 removed=false
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.3) glyphs=5 removed=false
ROUNDTRIP x=-12.6 checks=161 metres=1.59999942779541 max_foot=0.00042538642883 hits=15
STANCE x=0.0 eye=(0.0, 1.729984, -5.5) glyphs=11 removed=false
STANCE x=0.0 eye=(0.0, 1.730412, -6.0) glyphs=11 removed=false
STANCE x=0.0 eye=(0.0, 1.730416, -6.299998) glyphs=11 removed=false
ROUNDTRIP x=0.0 checks=161 metres=1.59999513626099 max_foot=0.00042657852173 hits=33
STANCE x=12.6 eye=(12.6, 1.730072, -5.5) glyphs=10 removed=false
STANCE x=12.6 eye=(12.6, 1.730424, -6.0) glyphs=10 removed=false
STANCE x=12.6 eye=(12.6, 1.730423, -6.3) glyphs=10 removed=false
ROUNDTRIP x=12.6 checks=161 metres=1.60000038146973 max_foot=0.00460917949677 hits=30
PASS kit=true removed=false floor_checks=483 firsthits=78 omitted_colliders=0
### core-removed
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE x=-12.6 eye=(-12.6, 1.730072, -5.5) glyphs=5 removed=true
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.0) glyphs=5 removed=true
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.3) glyphs=5 removed=true
ROUNDTRIP x=-12.6 checks=161 metres=1.59999942779541 max_foot=0.00042538642883 hits=15
STANCE x=0.0 eye=(0.0, 1.729984, -5.5) glyphs=11 removed=true
STANCE x=0.0 eye=(0.0, 1.730412, -6.0) glyphs=11 removed=true
STANCE x=0.0 eye=(0.0, 1.730416, -6.299998) glyphs=11 removed=true
ROUNDTRIP x=0.0 checks=161 metres=1.59999513626099 max_foot=0.00042657852173 hits=33
STANCE x=12.6 eye=(12.6, 1.730072, -5.5) glyphs=10 removed=true
STANCE x=12.6 eye=(12.6, 1.730424, -6.0) glyphs=10 removed=true
STANCE x=12.6 eye=(12.6, 1.730423, -6.3) glyphs=10 removed=true
ROUNDTRIP x=12.6 checks=161 metres=1.60000038146973 max_foot=0.00460917949677 hits=30
PASS kit=false removed=true floor_checks=483 firsthits=78 omitted_colliders=26
### kit-removed
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE x=-12.6 eye=(-12.6, 1.730072, -5.5) glyphs=5 removed=true
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.0) glyphs=5 removed=true
STANCE x=-12.6 eye=(-12.6, 1.730423, -6.3) glyphs=5 removed=true
ROUNDTRIP x=-12.6 checks=161 metres=1.59999942779541 max_foot=0.00042538642883 hits=15
STANCE x=0.0 eye=(0.0, 1.729984, -5.5) glyphs=11 removed=true
STANCE x=0.0 eye=(0.0, 1.730412, -6.0) glyphs=11 removed=true
STANCE x=0.0 eye=(0.0, 1.730416, -6.299998) glyphs=11 removed=true
ROUNDTRIP x=0.0 checks=161 metres=1.59999513626099 max_foot=0.00042657852173 hits=33
STANCE x=12.6 eye=(12.6, 1.730072, -5.5) glyphs=10 removed=true
STANCE x=12.6 eye=(12.6, 1.730424, -6.0) glyphs=10 removed=true
STANCE x=12.6 eye=(12.6, 1.730423, -6.3) glyphs=10 removed=true
ROUNDTRIP x=12.6 checks=161 metres=1.60000038146973 max_foot=0.00460917949677 hits=30
PASS kit=true removed=true floor_checks=483 firsthits=78 omitted_colliders=26
```
