# Turncourt restroom native dynamic-door fixture

**Draft, not approved.** Actual published exterior SHA-256 `ff532d595f9e65e3030b1c076c57ee70eb9b7ca2895f018cb77b73c38808752f` and optional kit `df40590f25a582d10b574b6174ea268d9371cc20df7090245c8e87f86703c110` are unchanged. The two imported door meshes retain their exact pivots (16.8/19.01, 0.194, 0.096 m), initial −102° Y rotation and 0.89 × 2.14 × 0.049 m bounds. There is no authored door animation in the asset.

The test reparents each original leaf to an AnimatableBody3D with an exact box proxy; all other imported mesh triangle colliders remain in the fixture. The active expected, visible and PhysicsServer3D transform identities are checked approximately at each sampled half-degree step. The inactive node and visual are checked unchanged, not the inactive native server separately. A prospective query checks the stationary player capsule, widening the leaf box by 9 mm per horizontal side (maximum corner displacement across 0.5° is 7.779 mm) plus 1 mm query margin. The guard is conservative for this stationary capsule interval, not an exact continuous scene sweep or proof of safe hardware or moving-capsule collision.

Four core/kit and west/east cases: the player walks inward to the doorway, the closing motion stops and holds 30 ticks, the player then moves inward to the basin to clear the swept region, the door closes fully and reopens, and the same character returns to the street-side stance. All 1,248 sampled active pose checks, 120 hold ticks and 2,520 floor ray-supported movement checks pass. Own basin ray hits only the optional kit; the cross ray hits the named partition in both configurations. Two closed-pose controls block on the native leaf; two unguarded native *box queries with 1 mm margin* detect overlap; two stale visual poses fail active transform equality. The closed control deliberately uses a fixed pose jump, not a dynamic closing safety test. Neither the unguarded control nor the positive fixture demonstrates physical injury or contact resolution. The earlier hinge contact proof is separate.

Three independent scoped source/asset/receipt reviews passed. [Exact script](restroom-dynamic.gd) SHA-256 `7b5c26823d138fa9486f975278cfa067180df853bfd22022be1483c127cefcec`. Reuse [project configuration](project.godot) and import the exterior as exterior.glb and kit as kit.glb in a temporary Godot 4.8 project. Run each command below. All ten native final cases exit 0; no model, geometry, built-in animation, renderer or production controller changes.

## `godot --headless --path . --script restroom-dynamic.gd -- guarded core east`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

HOLD angle=-118.0 ticks=30 position=(18.495, 1.075427, 0.550001)
PASS guarded kit=false east=true stop=-118.0 held=30 poses=312 support=630 foot=0.0004269361496 lateral=0.0000008392334 end=(18.495, 1.075427, 1.4) own= cross=Native_Service pod solid partition_001
```

## `godot --headless --path . --script restroom-dynamic.gd -- guarded core west`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

HOLD angle=-122.0 ticks=30 position=(16.23, 1.075427, 0.550001)
PASS guarded kit=false east=false stop=-122.0 held=30 poses=312 support=630 foot=0.0004269361496 lateral=0.00000045776367 end=(16.23, 1.075427, 1.4) own= cross=Native_Service pod solid partition_001
```

## `godot --headless --path . --script restroom-dynamic.gd -- guarded kit east`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

HOLD angle=-118.0 ticks=30 position=(18.495, 1.075427, 0.550001)
PASS guarded kit=true east=true stop=-118.0 held=30 poses=312 support=630 foot=0.0004269361496 lateral=0.0000008392334 end=(18.495, 1.075427, 1.4) own=Native_Separate service ceramic basin_001 cross=Native_Service pod solid partition_001
```

## `godot --headless --path . --script restroom-dynamic.gd -- guarded kit west`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

HOLD angle=-122.0 ticks=30 position=(16.23, 1.075427, 0.550001)
PASS guarded kit=true east=false stop=-122.0 held=30 poses=312 support=630 foot=0.0004269361496 lateral=0.00000045776367 end=(16.23, 1.075427, 1.4) own=Native_Separate service ceramic basin cross=Native_Service pod solid partition_001
```

## `godot --headless --path . --script restroom-dynamic.gd -- closed core west`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK closed leaf angle=-180.0 pos=(16.23, 1.075427, 0.378641) support=103
```

## `godot --headless --path . --script restroom-dynamic.gd -- closed kit east`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK closed leaf angle=-180.0 pos=(18.495, 1.075427, 0.378641) support=103
```

## `godot --headless --path . --script restroom-dynamic.gd -- unguarded core west`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK unguarded actual overlap angle=-123.0 checks=85 poses=42
```

## `godot --headless --path . --script restroom-dynamic.gd -- unguarded kit east`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK unguarded actual overlap angle=-119.0 checks=85 poses=34
```

## `godot --headless --path . --script restroom-dynamic.gd -- stale core west`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK stale visual pose mismatch
```

## `godot --headless --path . --script restroom-dynamic.gd -- stale kit east`

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK stale visual pose mismatch
```

