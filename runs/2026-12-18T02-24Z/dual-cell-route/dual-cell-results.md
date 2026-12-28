# Varendra — native dual-cell courtyard route

**Scoped native test passes; draft, not approved.** Both existing models and editable source remain unchanged.

Exact dated draft d94bee2142d6a14b79e05597bcfba17bbc06190c:
- Exterior.glb 467,532 bytes, blob 2034118038975741bf7c3718883e8dabeaa9cae1, SHA-256 188dac180eb5b4041f0bbffdb9e4cd881888b909d7ad5e33de01adc1661da16c.
- LOD1.glb 201,900 bytes, blob 0bcaf08c5825576916a2e9ce0afc5ca33cd6270f, SHA-256 66128678352c9acc45f7e2cdf1a14797551c8b479c9de450c7e170b2c9d86e67.
- Native Godot 4.8, both 29 actual imported triangle mesh owners. A test-only external ground slab x±3 m, z2.04–3.30 m, top y0, overlapping the asset pad by 10 mm at the near boundary. The landscape is not part of the model.

A .23 m radius / 1.79 m capsule starts at the west exterior approach, crosses the real west bay to z−.8, returns outdoors, crosses to the east bay, enters and returns, then returns to the original west exterior stance. Nominal waypoint path 20.658 m per arm. No reposition after the initial spawn. At fixed 120 fps the fixture calls native move_and_slide, checks positive bounded horizontal movement, floor-state and named center-support ray each accepted movement. The ground/wear and floor-decoration contacts are genuine native slope resolution, not omitted colliders.
- LOD0: 2,068 movements, 2,069 accepted support observations.
- LOD1: 2,068 movements, 2,069 supported observations.
- Maximum observed vertical foot displacement 1.576 mm. Both return to the same named endpoint. Six floor-owner samples shift from the pad to west paving on LOD1, so do not infer identical triangle masks or general LOD equivalence.
- Center-pier control blocks on native masonry brick face at 27 moves in each asset; within-cell partition crossing blocks on native room-wall brick face at 474 moves each. Missing external ground fails initial support for both. Negative contact ticks themselves are not counted as successful floor checks.
- Initial fixed move_and_collide fixture failed on real shallow bay-wear contacts at move49, both LODs; retain the original script and all first-run logs. Final fixture's genuine native floor slide resolves this local interaction. This is not a geometry edit or a published player controller.

Three independent scoped reviews passed both exact assets, actual movement/support, the retained first attempt and negative controls. No production controller, full roam/accessibility, actual landscape, other LOD state, timed benchmark, visual review, structural or whole-building approval.

Replay: copy the two exact GLBs alongside project.godot and dual_cell.gd, import using Godot 4.8 headless editor, then run `godot --headless --path . --fixed-fps 120 --script dual_cell.gd -- Exterior full`. Repeat Exterior/LOD1 with full, pier, partition, noground. Original controller and original logs are retained for comparison.
