# Same-body west stair, Room 1, return and descent

This bounded native Godot 4.8 fixture uses the exact recovered original calibrated stair mover, the same 0.60 m diameter / 1.80 m height capsule, and a native grounded slide stage on the flat gallery. The body has one initial spawn, then moves continuously with no relocation or reset at handoffs. This is test-fixture evidence, not a shipped player motor or full building approval.

Input pins (public commits):
- Stock exterior: c2a594e93692e35ade1083842eb02d71db2d39c2, model/Chars-Exterior.glb, SHA-256 bdaadbce8c7c0e6d79eb4ee94525734b58dfd8af109178e4e65daf58e7cad13c.
- Corrected exterior: 9af78fcc515ee0b0d3bd3a79d7fbe759222e6a6f, same path, SHA-256 7cf7a7ff80f3b08e96ca0b103abdec1b8ad5a438d142ad044099bedd128a772c.
- Optional kit: same corrected commit, interior/Chars-Optional-Classroom.glb, SHA-256 e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58 (unchanged in stock).
- All relative paths are within runs/2026-12-20T17-36Z.

For each arm create a separate temporary Godot project with the supplied project.godot, corresponding route JSON named west-route.json, selected exterior named Chars-Exterior.glb, kit (for kit modes) named Chars-Optional-Classroom.glb, and selected script. The code checks actual asset SHA/counts before physical motion.

Exterior-only:
`godot --headless --disable-render-loop --path ABS/project --fixed-fps 60 --script stock-join.gd -- ABS/actual.json`

Optional kit:
`godot --headless --disable-render-loop --path ABS/project --fixed-fps 60 --script stock-join-kit.gd -- ABS/actual.json kit`

Static closed-leaf negative:
`godot --headless --disable-render-loop --path ABS/project --fixed-fps 60 --script stock-join-kit.gd -- ABS/actual.json closed-kit`

Use the candidate-prefixed scripts and route for the corrected arm. The closed mode rotates only the known separate Room 1 leaf collider to its authored closed position about the existing hinge. It is a static collision negative, not an animation, latch, or safety claim. The four positives exit 0; the closed controls exit 11 after actual leaf obstruction. Inspect actual JSON samples and control flags, not exit alone. The six original raw JSON receipts are losslessly compressed (`gzip -dc file.json.gz`); raw SHA-256 values are in the manifest.

The four positives each check 415 ascent, 323 flat gallery/room and 269 descent movement samples (1,007 total, excluding support acquisition). Some stair samples are explicitly bounded swept airborne transfer phases; the flat samples remain grounded. All 16 ascent and 16 descent transitions to grade complete, every required tread owner is certified, the same body returns to the starting X/Z within 0.016 mm total position error. This is one calibrated route on these exact models with the static kit and leaf controls; the historic 614/49/70 route fixture, independent references, broad interactions, timed benchmark, full approval and production controller integration remain separate.
