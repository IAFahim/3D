# Char Shaluk: scoped simultaneous classroom door controller proof

Draft-only Godot 4.8 test, using exact published model geometry at 3782ce34cad5d70f854a9c40c88f2a435c63eb78. Exterior SHA-256 db41ff33f38a97a6d2840e170cabf8bf00ab7319266b91031d52b73f67775aea; optional classroom kit SHA-256 e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58. Actual 711 exterior and 78 optional kit meshes; three separate imported leaf meshes. Local bounds of each rectangular leaf match 1.145 × 2.17 × 0.045 m box; exact original hinge positions retained.

The fixture adds runtime AnimatableBody3D colliders and an occupant-aware test controller; this is not a change to embedded GLB animation or a shipped gameplay controller. Each 0.5° prospective step queries the player layer and each physics tick verifies server pose and visible mesh pose. Own-frame and other world interactions are not tested by this occupancy guard. No continuous swept collision claim.

Run with exact exterior.glb and kit.glb imported into the project: `godot --headless --fixed-fps 60 --path . --script res://door-dynamic.gd -- core 1 full`. Repeat core/kit × room 1/2/3. Run three core-room-1 negative modes stale, wrong and unguarded in place of full. The exact script SHA-256 is f63fc88e48d9e37730c4b86bd3132288de10f3fdb6bb47d74b2d7cafa056a5d4.

Six positive native runs passed:
- Pose checks: 1692, 1695, 1692 per core/kit set; total 10,158.
- Each occupied door stops at 46° while both other leaves complete closing to 0°, then holds for 30 ticks. Total 732 blocked proposals and 180 isolated hold ticks.
- Same occupant moves clear to gallery with floor support and named contact checks: 124/125/124 increments per set, 746 total.
- All three doors close and reopen to exact 100° rest in all six runs.
- Stale visual-only room 1 and wrong-room transform room 2 negative controls were detected on tick 11; deliberately removing occupancy guard produced overlap at tick 119, 45.5° and was detected.

All nine final test processes returned 0 and printed PASS or specific PASS_NEG. Headless fontconfig and user-log directory warnings occurred before PASS; this is not a clean general startup claim. Three independent scoped reviewers verified the published asset identities, source, geometry and receipts; scoped PASS. Existing fixed-angle proof, own-frame contact caveat, broader independent references, LOD, 1,024-instance hardware timing and whole-building review gates remain unchanged. No edited geometry, integrated controller, multiplayer, arbitrary movement, physical safety or whole-building approval.
