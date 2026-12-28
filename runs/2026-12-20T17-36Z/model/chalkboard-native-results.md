# Char Shaluk Room 2 chalkboard: native fixed access and focus proof

Godot 4.8.stable.official.6b1d9928d, 120 Hz. Exact unchanged exterior SHA-256 `302c6ddd43c1f4746c9c0db3f2b5c746fa347adc6f9317f0aa0cf3c95e6a5e36`; optional kit `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58`. [Exact script](chalkboard-route.gd) SHA-256 `b792dc080d992eae3e3197b401c4b6bb9dae314f5777f790284ea106a52d97b2`. Three independent scoped reviews passed.

One 0.46 × 1.79 m character capsule uses native move_and_slide over the structural deck (top 2.76 m), from (6.1375,0.90) through (6.1375,−5.60) to (8.2775,−5.60) and back (XZ metres). No teleport after spawn. All 712 exterior mesh owners, plus 78 optional kit owners in furnished arm, become native triangle colliders. Both open arms complete 1,728 progressing support checks each; 17.279995 m per round trip, max foot error 4.535 mm. At stopped eye (8.277499,4.310409,−5.6), 81 finite focus rays in furnished scene hit correct chalkboard face, 81 corresponding core-only rays are empty up to their endpoints, 18 adjacent-room rays per arm hit expected partitions. Both closed-door controls change the actual leaf from original static 100° Y rotation to identity before constructing collider, then physically hit that leaf at check 77. Neither tests dynamic door motion or actual chalkboard writing, every route, all visibility, production input, structural or whole-building approval.

Replay: copy exact GLBs to exterior.glb and kit.glb into a clean project, copy [project](chalkboard-project.godot) as project.godot, import with Godot 4.8, then run:
```sh
godot --headless --path . -s chalkboard-route.gd -- kit open
godot --headless --path . -s chalkboard-route.gd -- core open
godot --headless --path . -s chalkboard-route.gd -- kit closed
godot --headless --path . -s chalkboard-route.gd -- core closed
```
## Actual native receipts
```text
### kit-open
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE kit=true actual eye=(8.277499, 4.310409, -5.6) own board checks=81 wrong room blockers=18
PASS roundtrip kit=true checks=1728 path=17.279995393008 max_foot=0.004534034729 end=(6.1375, 3.655424, 0.899997) focus=81 wrong=18
### core-open
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE kit=false actual eye=(8.277499, 4.310409, -5.6) own board checks=81 wrong room blockers=18
PASS roundtrip kit=false checks=1728 path=17.279995393008 max_foot=0.004534034729 end=(6.1375, 3.655424, 0.899997) focus=81 wrong=18
### kit-closed
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual closed Room2 leaf kit=true checks=77 pos=(6.1375, 3.655405, 0.13779)
### core-closed
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK actual closed Room2 leaf kit=false checks=77 pos=(6.1375, 3.655405, 0.13779)
```
