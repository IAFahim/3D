# Aftabnagar Rain-Lane Lightwell Apartments

**Draft · not approved** · modern-homes · 2026-12-20 17:12 UTC.

An original contemporary Dhaka apartment study, not a recreation of a real address. Three stacked compact flats face a screened rain lane and an open planted court. The east stair tower and roof headhouse give the roof a visible, continuous route; a parapet and rails define accessible edges. The street-facing balconies have their own operable leaves. The separately loadable core supplies representative living, sleeping and service fittings on each occupied level; it is not a complete residential fit-out.

![Current corrected editable-model preview, not an independent reference](render/current-drain-draft.jpg)

[Previous bedroom-corrected preview](render/current-draft.png)

[Original draft render](Aftabnagar-Preview.jpg)

| File | Purpose |
| --- | --- |
| [Textured exterior GLB](model/Aftabnagar-Exterior.glb) | Meter-scale structure, door clips, stair and roof access; 16,202 triangles, 1,335 primitives, 18 materials. |
| [Editable Blender file](model/Aftabnagar-Rain-Lane.blend) | Packed textures and named editable exterior, optional core, and preview-only collections. |
| [Optional core GLB](interior/Aftabnagar-Optional-Core.glb) | 900 triangles; place at exactly the exterior's origin, rotation and scale. |

In Blender Z is up, the street is at negative Y, and the ground threshold starts at Z=0; glTF applies its standard Y-up conversion. The level datums are 0.22, 3.34, 6.46 and 9.58 m, with 18 risers per storey. A synchronized demonstration clip and six separate animations are included; each leaf has a named pivot and roughly 92° of travel, with closed, 45° and open source keys. Separate glazing is modeled as removable geometry, not a tested break/reset gameplay interaction.

## Grounding and inputs

[Florentia, Trikon Architects](https://www.trikonarchitects.com/project/florentia/) and [EHL Carnation, Sthapotik](https://sthapotik.com/project/ehl-carnation) informed compact-site porosity, the daylight court and privacy zoning. No reference plans, photographs or meshes are included or copied. The actual materials use the repository's three [CC0 Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) files; the GLBs retain the color and emission images and use a glTF channel conversion of the packed attributes. The original attribute file is retained in the editable source.

## Verified original draft checks (before the localized repair)

The Blender source and both GLBs opened cold. The exterior and assembled core passed sampled support and clearance checks. Opening the model in Godot 4.8 and using a CharacterBody3D, the open-state route passed 89 tracked checkpoints, including 54 stair treads, all three apartment entries and roof access. The closed-state control stopped at the first leaf. This verifies one route in Godot, not Unity or dynamic collision during the full door sweep.

## What is not verified

No independent matched transparent reference set or reference pairs yet. The images show the actual model only. The full runtime collision and detach/reset tests, LODs, billboard, orbit and zoom GIFs, 1,024-instance benchmark, and three-critic review are open. This is neither a release asset nor a building-code certification.


## December 26 localized bedroom floor-contact correction

Three bed plinths in the optional apartment core floated 99 mm above the bedroom tiles. The corrected editable source changes only the twelve lower bed vertex heights, retaining the original upper geometry and mattress and cover. The corresponding optional core GLB changes only the three bed-node Y scales and translations, with the original binary geometry payload and exterior unchanged. Each plinth now overlaps its tile by approximately 1 mm, closing the visual gap.

| Level | Original | Corrected |
| --- | --- | --- |
| 1 | ![Before level 1](render/bed-before-1.png) | ![After level 1](render/bed-after-1.png) |
| 2 | ![Before level 2](render/bed-before-2.png) | ![After level 2](render/bed-after-2.png) |
| 3 | ![Before level 3](render/bed-before-3.png) | ![After level 3](render/bed-after-3.png) |

Native Godot 4.8 local static fixture: **5,637 checks, zero faults**. All 27 originally missing low bed side-ray hits are restored, and 27 removed-bed negative checks still miss. The 12 local route segments and 261 support samples per configuration, all bed-approach stops and closed-door ray results are unchanged. Original exterior 1,335 mesh owners and 72 of the optional core's 75 owners are byte-equivalent in the protected scope. The source reopened independently with all 1,418 other objects, 22 materials, six actions and four packed maps unchanged. [Localized native verification](interior/bed-contact-proof.json).

**Draft only.** The previous full 89-checkpoint controller route was not replayed. These native static checks and matched actual renders do not establish full runtime door/interaction, references, artistic review, LOD or performance approval. The exterior remained unchanged at the time of the bedroom correction. The later attachment correction is documented below.

## December 26 localized rain-lane stand-off attachment correction

The original study placed six of nine steel stand-offs away from any exterior support; the three remaining pieces met the column but not the modeled pipe. The corrected editable model **reuses the nine existing pieces** as stand-offs to the actual three rain-lane drops on the existing column, fitting their span to approximately 5 mm modeled overlap at either end and retaining the original 40 × 45 mm cross sections. No pipes, columns, optional furniture, doors or roof geometry are added, removed or moved. The existing 200 mm gaps between the three drop segments remain; this is a localized modeled attachment redesign, not a claim of drainage functionality, original design intent or structural safety.

| Before | After |
| --- | --- |
| ![Actual rain-lane model before](render/drain-lane-before.jpg) | ![Actual rain-lane model after](render/drain-lane-after.jpg) |
| ![Actual level-two detail before](render/drain-detail-before.jpg) | ![Actual level-two detail after](render/drain-detail-after.jpg) |

Godot 4.8 imported both exact exteriors. All **225/225 intended contact ray samples** now hit a stand-off and both existing supports, compared with 0/225 at the corrected positions in the stock model; measured overlaps are approximately 5 mm on both sides. All nine protected collision probes are clear. Three independent localized geometry reviews passed; 1,326 other exterior owners, the original 1,341 GLB node records and original animations, packed textures, 1,402 other editable mesh owners and the optional core remain exact. The previous native bed fixture replayed byte-identically (5,637 checks, zero faults). [Proof summary](drainage/contact-proof.json), [native before](drainage/native-before.json), [native after](drainage/native-after.json), [Godot fixture](drainage/contact.gd).

**Draft only.** The original 89-checkpoint route, full interactions, independently matched references, artistic approval, LOD and benchmark are still open.

## Native replaceable glazing state fixture

Using the exact unchanged exterior and optional core, two independent Godot 4.8 building instances were imported 30 m apart with actual mesh triangle colliders. On the named ground-floor street sash, the selected opaque pane is hidden and its own collision shape disabled together; reset restores the same mesh resource and transform. The sibling pane, mullion, heads and second building remain unchanged. With and without the optional interior, all seven positive stages (baseline, detach, repeated detach, reset, repeated reset, detach again and reset again) passed: 1,624 total rays, 1,324 exact expected owner/instance hits including 1,092 post-baseline hit-position matches within 1 µm, and 300 expected clear rays. Four real transitions per configuration; repeated commands were idempotent. Both stale-collider and wrong-pane controls were detected in each configuration: actual selected ray remained blocked when its visual alone was hidden, and the wrong selection cleared the sibling instead. Three independent scoped reviews passed.

[Native fixture](native-glazing/controller.gd) · [Exact six-run receipt](native-glazing/receipt.json) · [Project settings](native-glazing/project.godot). Copy the unchanged exterior as `exterior.glb`, optional core as `kit.glb`, controller as `glazing.gd` and project settings into a temporary Godot 4.8 project. Import headlessly; run `godot --headless --path <project> --fixed-fps 120 --script glazing.gd -- full kit` (or `core`, `stale`, `wrong`). This is one sampled opaque pane visibility/collider lifecycle, not transparent glass fracture, physical detached object behavior, animated sash, all windows, full-game interaction or whole-building approval. **Draft · not approved.**

## Native drain-grate fixed-position relocation

Exact unchanged exterior SHA-256 `6c6af5b8cf31d991f9d08e5175b9bd9b715f50389e1d0ea93796de1ff3ca899f` (1,341 nodes, 1,335 mesh owners), optional kit SHA-256 `ae81a7243c810650bc02459ba69e90c91c3af4e4e296db4d63f2ae911e71531d` (75 owners). Godot 4.8 moved the same selected grate mesh and child native triangle collider through original, lifted 100 mm, translated 1 m while lifted, lowered to 1 mm above the street, and the reverse sequence. Seven fixed poses each core/kit, 74 ray samples per pose across all 18 grate slats, drain gaps and destination; **1,036 expected owner/height hits**, maximum height error 0.00003 mm, exact original position restored. Four stale/wrong-selection controls detected the selected old hit; the adjacent grate's new position was not separately ray-verified in the wrong-control script. The first setup was rejected for counting non-mesh nodes; final uses actual mesh count and exact names. Three independent scoped reviewers passed. [Actual logs](native-drain-relocation/results.txt), [controller](native-drain-relocation/controller.gd), [project](native-drain-relocation/project.godot). Replay with unchanged exterior as `exterior.glb`, kit as `kit.glb`, project and controller in a temporary Godot 4.8 project; import headless and run `godot --headless --path <project> --script controller.gd -- kit full` (core, stale and wrong variants). This is a fixed sampled relocation and restoration, not rigidbody carrying, physical resting contact, drainage, pedestrian traversal, swept clearance or whole-building approval.

## Dining-bench timber support correction

The editable source and optional core now ground all three previously floating dining benches with two timber trestles each (six supports, original 398 mm gap). Exact original 75 optional mesh owners and original binary data retained; unchanged exterior. Godot 4.8 0→72 named support ray hits; 17,775 sampled standing-position masks byte-identical, 1,032 supported route steps per arm. The six reopened Blender supports exactly match the appended GLB mesh attributes and indices. Three independent scoped reviews passed. [Actual before/after and proof](dining-supports/README.md). These are localized checks, not structural, whole-building or performance approval. **Draft · not approved.**

## Localized upstairs balcony lounge aisle repair

On both upper floors, 20 existing optional furnishing components have been moved inward by 0.90 m (sofas) and 0.80 m (table, feet and rug), with their local geometry and all exterior meshes unchanged. Both balcony leaves now report 0 of 185 sampled furniture intersections instead of 62. Two actual 16.86 m native open-door lounge-to-balcony round trips pass, with 1,687 support-checked movements each. The original furniture and the closed-door controls block on the expected geometry. Three independent scoped reviews passed.

[Actual before/after layout, exact native proof and replay](balcony-aisle/README.md). **Draft · not approved.** This does not establish continuous door sweep, furniture grounding, all-room circulation, structural, Unity or whole-building approval.

## Upper lounge sofa grounding

Both upstairs sofas floated 168 mm above their finished parquet floors. Four matching timber feet per sofa now bridge those gaps, with 1 mm visual contact embed at each end. All 81 prior optional mesh owners, the original kit BIN and the entire exterior remain unchanged; all 1,427 prior editable object records were preserved.

| Actual isolated before | Actual isolated after |
| --- | --- |
| ![Floating sofa](sofa-supports/before.png) | ![Grounded sofa](sofa-supports/after.png) |

Native checks: 0→80 support-end hits, 80 original absent and 80 own-foot omission controls; 5,382 furniture-only standing positions per arm byte-identical. Both original/corrected balcony route pairs match exactly (1,687 supported steps per floor/arm), closed-door controls remain blocked at 754 steps, and all 185 sampled door poses per floor/arm clear. Three independent scoped reviews passed. [Actual repair and replay](sofa-supports/README.md). **Draft · not approved.** No structural load, continuous sweep, full-room occupancy or whole-building approval.
