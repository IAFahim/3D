# Buriganga optional wash shelf — native fixed approach and sampled contacts

Godot 4.8.stable.official.6b1d9928d, 120 Hz. Exact unchanged exterior `94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945`, optional kit `2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c`, [exact script](wash-shelf.gd) SHA-256 `215f60299a03d6209408e093adff43b262b2b904cd39f6bfee6db19babfaf19e`. Three independent scoped reviews passed.

Four configurations core (524 exterior owners), full (10 optional), omit only shelf collider, omit only two pier colliders; geometry unchanged, omissions not visual removal. Same 0.46 × 1.79 m native capsule approaches from x9.95,z−3.8 to −4.05 and returns, 0.499996 m in each arm. All 50 actual progressing support checks per arm pass (200 total), named floor y0.20 m, floor flag and no unexpected contact; max foot-height deviation 0.463 mm. At the stopped stance, 23 fixed-height horizontal first-hit/no-hit rays per arm (92 total), not eye-level rays, test shelf occlusion at designated height and clear adjacent/under-shelf lanes. Eighteen sampled pier locations, four isolated collision-layer probes each (72 per arm, 288 total), verify expected floor, shelf underside, and pier top/bottom contacts or absence in the respective variants. Shelf at y0.78–0.87 and foot pier y0.20–0.78, flush sampled planar contact only; not load bearing. Full configuration preserves all actual models.

Replay unchanged exterior/kit GLBs as exterior.glb and kit.glb, [project configuration](joined-arch-project.godot) as project.godot, import in Godot 4.8 and run:
```sh
godot --headless --path . -s wash-shelf.gd -- core
godot --headless --path . -s wash-shelf.gd -- full
godot --headless --path . -s wash-shelf.gd -- omit_shelf
godot --headless --path . -s wash-shelf.gd -- omit_piers
```

## Actual native logs
```text
### core
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE mode=core body=(9.949988, 1.095423, -4.05) horizontal_checks=23 attachment_samples=72
PASS mode=core support_checks=50 path_m=0.49999642372131 max_foot=0.00046220302582 horizontal=23 attachment=72 omitted=0
### full
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE mode=full body=(9.949988, 1.095423, -4.05) horizontal_checks=23 attachment_samples=72
PASS mode=full support_checks=50 path_m=0.49999642372131 max_foot=0.00046220302582 horizontal=23 attachment=72 omitted=0
### omit_shelf
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE mode=omit_shelf body=(9.949988, 1.095423, -4.05) horizontal_checks=23 attachment_samples=72
PASS mode=omit_shelf support_checks=50 path_m=0.49999642372131 max_foot=0.00046220302582 horizontal=23 attachment=72 omitted=1
### omit_piers
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STANCE mode=omit_piers body=(9.949988, 1.095423, -4.05) horizontal_checks=23 attachment_samples=72
PASS mode=omit_piers support_checks=50 path_m=0.49999642372131 max_foot=0.00046220302582 horizontal=23 attachment=72 omitted=2
```

**Draft, not approved.** This is sampled geometry and short safe approach verification, not actual eye-level visual focus, touching, reach, washing, plumbing, structural/loading, full room, arbitrary player controller or whole-building approval.
