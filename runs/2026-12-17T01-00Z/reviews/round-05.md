# Surma Veranda — independent review round 5/5

**Needs work · 0/3 approved.** Checkpoint only; no assets merged into `main`.

Candidate ZIP SHA-256 `997df191994b3e3c539f10d833ff5777b45fca21bdac4289bbd37d861aa4f8ff`; sealed payload manifest SHA-256 `bc76c54af5a6278b06435e24dd4d9a3f4ffce33419c50252a7d6fab3a4c275c8`. All three independent reviews used that candidate.

| Reviewer | Decision | Principal blocker | 1,024-visible benchmark, worst forced / auto |
| --- | --- | --- | --- |
| A | FAIL | Eight moving hinge straps intersect fixed pins; hex bore interferes in 86/181 samples per hinge, up to 0.1127 mm. Right roof and stairs differ from reference. | 962.75 / 109.31 ms |
| B | FAIL | Right apex y196 vs 216 and stair x128 vs 109; front stair bottom y617 vs 606; top width 118 vs 98. Shutter slat pitch 3.18/3.20 px in front/right reference vs 8.83/8.90 px in render, and reference middle rail missing. | 992.83 / 102.37 ms |
| C | FAIL | A moving strap witness stays inside its fixed spindle for all 1,448 checked hinge-angle combinations. E.g. at an eastern hinge one section overlaps 0.538 mm in x. The reference geometry/material mismatches remain. | 930.54 / 138.09 ms |

Each reviewer independently ran the 42-frame exact benchmark, all under 1,000 ms. The closest forced case had 7.17 ms headroom. Front/right/top RGBA silhouette intersections over union were 97.18% / 93.91% / 96.14% after uniform orthographic registration. Two exposed top treads now match the approach, and their bottom tip is y729 vs render y730; the width still differs. The 48-frame orbit, three original texture derivatives, LODs, 33 transparent impostors, connected LOD2 fascia seats, room clearance outside pivot hardware, and visual/collision animation pivots were checked.

## Fixes needed before approval

- Trim the moving strap back from the fixed spindle and enlarge or increase the resolution of the faceted bore. Check the actual moving-vs-fixed hardware sweep at each hinge; the current body clearance test excludes radii below 65 mm.
- Reconcile the front/right/top reference geometry under one camera scale without making the walkable stair unsafe. Match shutter louver count and pitch, center rail, masonry scale, and top rib contrast.
- Re-run both 1,024-visible modes after any geometry, texture or LOD change. Do not infer new performance from this checkpoint.

Round 5 is recorded as **Needs work**, not approved.
