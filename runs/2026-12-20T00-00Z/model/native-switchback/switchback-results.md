# Kakra Creek Drying House — native switchback ramp to drying veranda route

**Scoped native fixed route; draft, not approved.** Original GLB and editable source remain unchanged.

Exact public draft 512ce7fe91409952c832fea438585e1c784848ca, model/Kakra-Creek-Drying-House.glb, 1,913,856 bytes, Git blob b3e6fa7997e6aa06c680f0804ff21f64e0460dbb, SHA-256 6f17ac0d740bd9ee120c01554b11a1e459fb61902e8f8e687c3d728c0eff8b30. All 284 actual imported triangle mesh owners in Godot 4.8.

The model's lower ramp S00 has actual 0→.72 m rise over 8.64 m, B004 turn landing .72 m, upper ramp S01 .72→1.44 m rise over 8.64 m, B005 transfer and B002 drying veranda both1.44 m. The route deliberately adds a test-only grade slab at the ramp toe (x13.35–14.36 m, z.89–1.80 m, top0), not packaged terrain.

Single .23 m radius /1.79 m capsule, only initial spawn. At fixed120 Hz, native move_and_slide with actual floor state, named center ray, bounded directional progress and near-horizontal allowed floor normals. Route: exterior grade (13.855,1.30)→lower ramp→turn (13.855,−8.54)→(12.095,−8.54)→upper ramp→transfer (12.095,1.46)→drying veranda (4.575,1.46), then reverse. Full 5,850 native movement calls, 5,851 accepted support observations, maximum observed center floor gap1.568 mm, actual return to original x/z. Observed owner order External_Ground, S00, B004, S01, B005, B002 and reverse.

- Turn landing B004 collider excluded: center-support ray absent at z−7.742585, after925 prior support observations.
- Upper ramp S01 collider excluded: center-support ray absent at z−7.729989, after1,262 prior support checks. Both omissions preserve all visible meshes; native floor-state still true because capsule can span an edge. No physical-fall claim.
- Lower side guard control: actual east handrail S05 intercepts deliberate side movement after539, x14.3087, no falling.
- Test grade omitted: initial floor state fails, as expected.

Three independent scoped reviews verified actual asset and collider identity, route, supports and controls. No structural, accessibility certification, production movement controller, terrain asset, overall collision equivalence, stair ascent, door motion, or whole-building approval is claimed. No timed benchmark.

Replay: place exact model as Kakra.glb beside project.godot and switchback.gd; import Godot4.8 headlessly then `godot --headless --path . --fixed-fps 120 --script switchback.gd -- full`. Repeat turn, upper, guard, noground. Exact logs and checksum inventory included.
