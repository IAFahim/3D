# Dhaka Neighborhood Ticket Shelter — native customer circulation and sightlines

**Scoped native access proof; draft, not approved.** Original models and editable source unchanged.

Exact public draft 8e88f55b9b205e6e4632b17ce036c9ec9f6c3750:
- Exterior.glb Git blob d31e6885f8ebec11efe4a1aa18e0e69ad0b6eb62, 88,616 bytes, SHA-256 8018a3527e9518f9e381e3916621144d05bb9a7cb7e009b48c24c02bb588126b, 24 meshes.
- Interior.glb Git blob 01efc36e649617a7fd7467fb782bee134fbf9ccf, 28,268 bytes, SHA-256 5be47fd791476a320083dfea8f64f6417a8482e942a06d6aabb62aa0881a70bf, two optional interior meshes.

Godot4.8 imports actual triangle colliders. Temporary external grade fixture top y0, x.1–7.1 m, z−1.85–−.1 m (not packaged model ground). A 0.46 m diameter, 1.79 m tall capsule starts at the bench approach x2.3,z−.85, moves to x5.389,z−.85 then ticket window stance x5.389,z−1.53, returns without reposition after the initial spawn. Native move_and_slide at fixed120 Hz, bounded positive movement and native floor-state plus named grade ray for each accepted sample. Nominal7.538 m per arm, not separately logged actual distance.
- Exterior only: 754 moves, 755 accepted support observations.
- Exterior plus optional interior: 754 moves, 755 supports; same endpoint; max foot error 0.428 mm across both.
- Native fixed rays: bench seat-height ray at y.47 hits actual bench seat, above at y.6 clear. At service stance, fixed x5.389/y1.30 ray is clear through the aperture; x5.389/y1.50 hits frosted panel1; x6.10/y1.30 hits panel2. Same native ray outcomes with optional operator furniture. These are specified finite geometric sightlines, not eye-tracking or transactions.
- Bench control: actual direct movement toward bench z−1.5 blocks on bench seat collider after12 moves. Excluding both seat/support collider layers preserves original visual geometry but clears that route and seat ray, 65 moves/66 supports. Omitting external grade fails initial native floor-state.

Three independent scoped reviews passed both exact public assets, native support, calibrated sightlines and controls. No ticket purchase, seat animation, glass break, door animation, packaged terrain, general UI/player controller, structural, timing or whole-building approval.

Replay with exact Exterior.glb, Interior.glb, project.godot, customer_route.gd beside each other; import using Godot4.8 headless editor, then `godot --headless --path . --fixed-fps 120 --script customer_route.gd -- core`. Repeat kit, block, removed, noground. Exact logs and checksums included.
