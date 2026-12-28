# Buriganga Bathhouse Ruin

**Draft · not approved** · heritage · 2026-12-20 17:24 UTC.

This original Old Dhaka study is a fictional, abandoned late-Mughal-influenced bathhouse. It is not a reconstruction of Lalbagh Fort or any known address. The main room has an actual hollow masonry dome with three modeled openings, not a closed ceiling beneath a decorative dome. A smaller barrel-vaulted cool room opens onto a wet service court with a protected outlook. The conserved entrance and ruined service wing are visibly distinct. Existing water geometry represents standing rainwater, not a working bath or water simulation.

![Current corrected draft render](render/current-draft.png)

[Original draft preview (before localized attachment repair)](Buriganga-Preview.jpg)

| Files | Contents |
| --- | --- |
| [Textured exterior GLB](model/Buriganga-Exterior.glb) | Model, roof, open circulation, fixed conservation barriers and site slab; packed textures. |
| [Editable Blender source](model/Buriganga-Bathhouse-Ruin.blend) | Packed exact palette inputs, named exterior, optional fittings and render-only rig. |
| [Optional GLB fittings](interior/Buriganga-Optional-Fittings.glb) | Benches and cool-room service fittings. Import at the exterior origin without moving or scaling. |

Coordinates are meters. Blender uses Z up and the entrance faces negative Y; the GLB uses normal glTF Y-up conversion. Site extent is approximately 17.37 × 16.25 m; the main dome reaches 5.44 m above datum. The playable route starts at street level, rises by two 100 mm steps to the +0.20 m floor, passes the main and cool rooms and opens into the east service court. Not all modeled ground is advertised as a playable route. No climb, functioning plumbing, roof access, or underground heating is claimed.

## Verified on the original draft (before the localized repair)

The Blender file and both GLBs opened from fresh processes. The exact GLB in Godot 4.8 cleared 49 round-trip route checkpoints with and without optional fittings using a 0.46 m wide × 1.79 m tall CharacterBody3D. Its interior exclusion gate and all four tested exterior fence approaches blocked the proxy; omitting the portico floor failed at the second step. This tests collision on one specified route, not all engine controls, jumping, or Unity. Sampled arch headroom is at least 2.306 m across the middle 0.64 m of each of four openings. Narrow masonry bearing closures eliminated 246 missing ray hits along the cool-room vault in matched Blender/export checks without changing the four arch clearance profiles.

[Bangladesh Tourism Board: Lalbagh Fort](https://beautifulbangladesh.gov.bd/loc/dhaka/4) documents the broader historical bathhouse precedent. No external plans, photographs or meshes were copied or included. Materials use the committed [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) CC0 inputs. BaseColor and Emission bytes are retained in the GLB; the exact source attributes are packed in the Blender file and encoded to equivalent glTF channels on export.

## Open gates

The previews are real native model renders, not an independent orthographic source reference. The independent transparent reference set, matched renders, orbit and LOD transition GIFs, portable LODs/billboard, formal review rounds, and 1,024-instance benchmark are still open. The extant locks are static conservation barriers, not working historic doors. No release or approval is claimed.

## December 26 localized attachment correction

Both terracotta string courses on the cool-room barrel vault were detached from their sloped backing in the original draft. The editable Blender source now shears only the 16 depth vertices of the two bands; their approximately 69 mm thickness and distinct relief profiles remain. No other mesh owners or optional fittings were changed.

| Original detail | Corrected detail |
| --- | --- |
| ![Before](render/attachment-before.png) | ![After](render/attachment-after.png) |

Matched native Blender checks: 846 contact rays, original gaps 49.05–194.20 mm, corrected horizontal embed 0.99987–1.00011 mm. Godot 4.8 repeated 846 local contact rays (0.9501–1.0107 mm positive), 168 capsule queries and 16 clearance queries unchanged; 522 other exterior owners unchanged. All 529 primitives (9,194 triangles) agree with a fresh native GLB re-export. Three independent scoped geometry reviews and a matched visual review passed. [Check results](model/attachment-proof.json).

**Still draft, not approved.** This localized static correction has not rerun the original 49-point playable route, artistic gates, LODs or performance tests. No real-world structural or safety certification is implied.

## Native east service court arch validation

Exact unchanged exterior GLB SHA-256 `94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945` (524 mesh owners); optional fittings SHA-256 `2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c` (10 additional owners). Godot 4.8 imported exact mesh triangle colliders. A 0.46 × 1.79 m capsule, native 120 Hz move_and_slide, walked three fixed lanes through the open arch and back with and without the fittings. All 6 round trips and 4,078 positive floor-ray checks passed (both named floor owners observed each time); maximum foot error 0.469 mm and lateral drift 0.0143 mm. All four edge runs stopped against the intended jamb. Both omitted-paving controls detected the unsupported floor seam at X≈11.40001 m. 4,456 valid floor samples across all 12 runs. The removed-paving guard detects missing support; it does not prove the capsule falls. Three independent scoped reviews passed. [Actual receipts](model/east-arch-native-results.txt).

Replay by copying [project configuration](model/east-arch-project.godot) as `project.godot`, [script](model/east-arch-route.gd) as `controller.gd`, exterior GLB as `exterior.glb` and optional GLB as `kit.glb` into a temporary project. Import with Godot 4.8 headless; run `godot --headless --path <project> --script controller.gd -- full -3.02 core`, or use `kit`, lanes −3.34/−2.70, edge controls −3.99/−2.05, or `missing -3.02`. Fixed open route only; not all original checkpoints, lower wet court, dynamic interaction, Unity, structural assessment, performance or whole-model approval.

## Native joined dome–cool room–east court route

Exact model GLBs unchanged (exterior SHA-256 `94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945`, fittings `2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c`). Godot 4.8, 120 Hz same-body 0.46 × 1.79 m capsule move_and_slide, three lanes in both core and kit. Six 16.2 m round trips through both arches, 9,726 supported positive ticks (1,621 each), exact dome–cool–paving–cool–dome floor-owner order; maximum foot error 4.532 mm, lateral drift 0.017 mm. Four first-arch edge controls hit the named respective jambs; two missing-cool-floor controls detect unsupported seam, not physical falling. 9,988 supported samples including controls. Three independent scoped reviews PASS. Initial edge-kit control overlapped the optional bench at its old start; final four edge controls start before the jamb at X=6.16 m, all positive and missing-floor starts unchanged. [Actual results](model/joined-arch-native-results.txt), [controller](model/joined-arch-route.gd), [project configuration](model/joined-arch-project.godot). Replay like the east arch fixture, using the joined controller/configuration. No model change, all-checkpoint replay, continuous swept or full-building approval, performance or structural claim.


## Native street–portico–dome entrance route

The exact corrected exterior and optional-fit GLBs are unchanged. Godot 4.8 imported all 524 exterior owners and all 10 optional fitting owners as native triangle-mesh colliders. A 0.46 × 1.79 m capsule makes a fixed 19.94 m round trip from the street landing, across the two approximately 100 mm masonry rises and portico to the dome-side endpoint of the earlier joined-arch fixture, then back. This test is separate from the earlier joined-arch fixture; the combined full-building journey has not been verified.

Both core and furnished runs pass with 1,944 support-checked progressing iterations each, two native swept step-ups (100.037 and 100.217 mm net rise), identical floor-owner order and return to the street. No position assignment occurs after initial placement. Thirty-seven descent-edge samples in each run have native body support but up to 100.049 mm separation from the center support ray; these are not continuous full-footprint support claims. Both jamb controls stop on the named wall; removing the threshold or portico makes the route reject missing required support rather than proving physical falling. Four negative controls and three independent scoped reviews passed. [Exact results](model/entrance-native-results.md) · [Native controller](model/entrance-route.gd). Reuse [project configuration](model/joined-arch-project.godot) as `project.godot`, the two imported GLBs as `exterior.glb` and `kit.glb`, and controller as `entrance.gd`. Run the cases specified in the results.

**Draft, not approved.** This is a scripted fixed route with collision sweeps, not a general player controller, original 49-point replay, full-building interaction, Unity, performance benchmark or structural claim. No geometry changes.

## Joined street-to-east courtyard native route

The earlier separate entrance and arch fixtures now join in a fixed, same-body nominal 36.14 m street-to-east-courtyard round trip and return. Both core and optional fittings pass 3,564 supported progress iterations each (7,128 total), two native swept 100 mm rises per arm, all six ordered floor stages, and three absent-support controls. Three independent scoped reviews passed. Descent-edge center ray gaps are explicitly recorded; no arbitrary controller or full-building approval. [Exact results and replay](model/joined-street-native-results.md) · [Controller](model/joined-street-route.gd). Geometry unchanged; draft, not approved.

## Native cool-room optional wash shelf

Four actual native configurations (core, full fittings, omit shelf collider, omit two pier colliders) pass a short 0.5 m measured approach/return, 50 floor-supported movement checks each. At the stopped stance, 23 fixed-height horizontal first-hit or absence rays and 72 layer-separated contact probes per arm confirm the sampled shelf/piers and absence controls. Three independent scoped reviews passed. [Exact results and replay](model/wash-shelf-native-results.md) · [Controller](model/wash-shelf.gd). Geometry unchanged; draft, not approved. No actual washing, eye-level focus, structural/load or whole-building claim.
