# Barind Courtyard House — round 2 of 5

**In review · 1/3 accepted.** No merge. This dated branch is the checkpoint; review will continue on a revised candidate.

Immutable manifest SHA-256: `53504679c23ac80e70f7946f4151a3ef409e78dc3782372447797f16f86ff17a`. Bundle SHA-256 (includes the three shared texture inputs): `05954d86f5a1a8ff5a778e467a21300c457fe05daac3b2783688237609d7a28d`.

| Independent Astra 6.3 Ultra critic | Verdict | Main finding |
| --- | --- | --- |
| A | Pass | Reopened source and six GLBs, 606 oblique jamb rays and 546 stair samples per static variant; no defect found in that audit. Independently retimed all 84 frames, up to 677.67 ms across both fixtures. |
| B | Changes required | At 0.75 s the editable Blender door is 75.94°, but the reimported runtime is 68.40°; open clearances 627.16 vs 525.22/521.52 mm. A ray at X=0.29 m and Z=1 m clears only the master. Align Euler/GLB interpolations and exercise off-key times in both directions. |
| C | Changes required | Front reference cap/riser bands at y483/497/505/515 imply four rises versus y486/499/512 in the model and side. Front tallies must check the actual center, not just the grade. Side porch beam measures 18 px rather than 10 px at x300. Recalibrate the front and trim visible beam depth without losing support. |

Each reviewer independently reran the pinned LP6 test with 1,024 visible buildings and full synchronous readback, verified all four screenshot hashes, and passed all 84 frames under one second. Highest measured frame across reviewers: 729.60 ms. Performance does not override the visual or source/runtime issues. Textures and published prior round are preserved.
