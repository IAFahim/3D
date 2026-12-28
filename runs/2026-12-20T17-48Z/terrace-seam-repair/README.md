# Turncourt upper terrace seam correction — draft, not approved

This scoped repair adds a separate checkpoint for the existing fictional Dhaka Turncourt Bus Concourse. The original dated model and all its earlier fixtures remain untouched. It corrects only the two upper street-side terrace steps (exterior owners 5 and 6), whose concrete top overlapped the quartz concourse top at exactly 0.18 m.

The two 9.999 mm strips had a combined duplicate-top area of 0.335376 m². Four vertices per step were shifted to the exact existing concourse edge, retaining the original step heights, lower steps, central ramp, palette and union outline. All 778 other exterior owners, material/UV/index data and the optional kit remain unchanged. The editable source also normalizes four inherited packed texture descriptors to its existing relative image paths; no texture bytes change.

| Before | After |
|---|---|
| ![Actual original terrace seam](base-detail.png) | ![Actual corrected terrace seam](candidate-detail.png) |

[Full before](base-full.png) · [Full after](candidate-full.png). Both are matched actual 480 × 360 CPU renders; only non-image metadata has been removed from the public PNG copies. In the fixed detail ROI, 947 near-black seam pixels become zero; all 947 brighten. Both alpha masks remain exact. This is a local model/visual correction, not a complete visual review.

## Files
- [Editable scoped source](Dhaka-Turncourt-Concourse.blend)
- [Exterior scoped GLB](Turncourt-Exterior.glb)
- [Exact hashes and verification scope](manifest.json)
- [Native duplicate/omission fixture](native/terrace-contact.gd)
- [Native local staircase fixture](native/terrace-route.gd)

The existing optional kit remains the exact published interior/Turncourt-Optional-Fittings.glb from the base draft.

## Native checks
Godot 4.8 direct scene import: the 30 paired duplicate-top observations become zero, while all 30 concourse hits, 60 owner exclusions, 20 outside controls, 10 lower-step hits, 30 underside controls and five center-ramp samples retain their expected outcomes.

Eight same-body local round trips (left/right, core/kit, original/corrected) each use 350 horizontal moves, 551 actual collision sweeps, 199 supported observations and two explicit 90 mm ascent/descent stages. The owner sequence remains the same. This is a bounded test of the two terrace approaches, not continuous grounded movement during the swept lift stages or a general accessibility/controller claim.

Available prior boarding and basin fixtures were replayed in the original and corrected models, adapting only direct scene loading and the already-correct current owner count for the older basin script. All four boarding log pairs are byte-identical, and match the previous receipts (483 support observations, 78 first-hit rays per arm); all four basin pairs match exactly (630 support observations and expected local rays per arm). The historical 628-check whole-concourse route was not replayed.

To replay, copy the original exterior from the base dated commit as base.glb, this scoped exterior as candidate.glb, and the unchanged original optional kit as kit.glb into the native project alongside the supplied scripts. Use Godot 4.8 in headless mode. Example contact and route commands (also candidate, kit, east; present/removed for boarding):

    godot --headless --path native --script terrace-contact.gd --fixed-fps 120 -- base
    godot --headless --path native --script terrace-route.gd --fixed-fps 120 -- base core west
    godot --headless --path native --script boarding-direct.gd --fixed-fps 120 -- core present base
    godot --headless --path native --script basin-direct.gd --fixed-fps 120 -- core west base

These are modeled geometry and controlled native sample results. No structural/building-code/accessibility certification, production gameplay, timing qualification, independent full-model review or whole-building approval.

Three independent scoped reviews passed on the exact final cleaned source, native model and matched visual evidence.
