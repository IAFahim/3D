# Bogura — native joined staff, cooler, and tanker-forecourt route

**Scoped native access proof; draft, not approved.** No GLB, editable model or material changes.

Exact public draft da3ebaf3414bcf9058f0b1aa698a385593a293fd, model/Bogura-LOD0.glb, Git blob a2d6f6ef932b1a8262a5c7a2df6fb3891f1f5986, 112,744 bytes, SHA-256 3ee49d6127c229c7abef7f0c11cd48713c3a2e3acdf7c197ba47bbf143d23c37. Godot 4.8 imports all 60 actual triangle mesh owners.

One .23 m radius /1.79 m capsule, single spawn, fixed120 Hz. Native move_and_slide from front paved forecourt up staff ramp (1:12), along landing, through lab/cooler slab around the two tanks, through rear transfer deck, down trolley ramp (1:12) to tanker forecourt, then reverse to the original start. Nominal 49.22 m waypoint path; no post-spawn position reset. Each accepted movement requires actual forward progress, native floor-state, and named center-ray support. Both floor normals at the actual ramps approximately y=.99655.

- Full round trip: 4,936 native movement calls, 4,937 accepted supports, maximum 1.823 mm foot-to-floor-ray gap, original x/z endpoint. Observed owner order 00→05→06→07→10→09→08→09→10→07→06→05→00.
- Missing staff-ramp collider 05: center floor ray absent at z−3.110038 m after 39 movements; missing rear-ramp collider 09: center ray absent at z11.57999 after 2,049, following all expected previous floor owners. Native floor-state still true because capsule may remain supported at an edge, so these are center-floor rejection controls, not simulated falls. Asset mesh remains, only collider mask changed in fixture.
- Actual separator 32 blocks the deliberately misaligned staff→cooler path at x9.829251 m, after 990 movements. Actual tank plinth42 blocks the direct shortcut at z6.694455 m, after61. Negative contact ticks are not counted as supported moves.
- All three scoped independent reviews passed actual imported model identity, exact geometry, route and controls.

Fixed traversal fixture only. No door leaves, trolley/vehicle simulation, food process, accessibility, general automatic navigation, LOD equivalence, timed performance, structural or whole-building approval is claimed.

Replay: place exact model LOD0 as Bogura.glb next to project.godot and joined_route.gd, import with Godot 4.8 headless editor, run `godot --headless --path . --fixed-fps 120 --script joined_route.gd -- full`. Repeat missing05, missing09, separator, tank modes. Exact logs and checksums are provided.
