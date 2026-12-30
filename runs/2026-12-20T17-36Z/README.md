# Char Shaluk Gallery Shelter & School

**Draft · not approved** · Rural infrastructure · 2026-12-20 17:36 UTC.

This fictional Bangladeshi river-island school doubles as a community shelter in the game setting. The upper classrooms, cross-vent openings and shaded gallery sit over an open undercroft. A three-flight switchback ramp leads to the +2.76 m gallery, and a separate sixteen-tread stair provides a second approach. The original shape combines a wide corrugated roof, pale painted masonry, welded rails, rain gutters, and shaded classroom fronts. It isn't a real site, construction specification, flood-safety determination, or accessibility certification.

![Current corrected draft native render](render/current-draft.png)

[Original draft preview before localized repair](Chars-Preview.jpg)

| File | Contents |
| --- | --- |
| [Char Shaluk exterior GLB](model/Chars-Exterior.glb) | Textured exterior, room shells, open undercroft, fixed rails, ramp and stairs. |
| [Editable Blender source](model/Chars-Gallery-Shelter.blend) | Packed atlas inputs, named structural elements and individual classroom door leaves, separate optional furnishings and render-only rig. |
| [Optional classroom GLB](interior/Chars-Optional-Classroom.glb) | Desks, benches and chalkboards. Load at the exterior origin; the base traversal works without it. |

Model units are metres. Blender is Z-up with front toward negative Y; GLB uses the standard glTF Y-up conversion. The plot is 22.9 × 21.9 m. Three 11.04 m ramp flights each rise 0.92 m (1:12 nominal). The visible classroom leaves are stored open and separately selectable; a game can rig local hinge travel, but embedded door animation, breakable parts, and complete travel testing are not included in this checkpoint.

## Verified on the original draft (before the localized repair)

The editable file and both textured GLBs reopen in fresh Blender processes. Godot 4.8 exercised the exact exterior both with and without the optional classroom kit using a 0.46 m × 1.79 m controller proxy. Both assemblies passed all 614 checks, including the ramp, all three classroom thresholds, and descent to grade. The separate stair cleared 49 checks; the open undercroft route cleared 70. Removing ramp flight 2 or closing the third classroom door blocked the intended route; the gallery rail blocked a straight walk toward the drop. An earlier export placed the rear classroom wall above the roof sheet at 84 of 192 fixed downward samples; in this draft, the roof is the top hit at all 192. These are bounded game-space geometry and traversal checks, not physical-safety or cross-engine claims.

The [World Bank’s description of dual-use Bangladesh shelters](https://www.worldbank.org/en/results/2022/08/29/shelter-from-the-storm-protecting-bangladesh-s-coastal-communities-from-natural-disasters) and [Bangladesh Local Government Engineering Department’s RIVER project documents](https://oldweb.lged.gov.bd/UploadedDocument/ProjectLibraryGallery/1970/RIVER_SEP.pdf#page=52) support the broad context. No reference images, plans, or third-party geometry were copied. Materials use the committed [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) CC0 textures. Base Color and Emission are exact packed atlas inputs, and the Blender project also packs the source attributes; the equivalent glTF metallic/roughness atlas is derived on export.

## Open

Independent transparent orthographic references, matched render pairs, orbit and LOD-zoom GIFs, portable LODs and billboard, full interaction review, 1,024-instance benchmark, and all independent review rounds remain open. The previews are actual native renders, not an independent source reference. Nothing has passed the release gate.

## December 26 localized west landing correction

The independent stair previously intersected the adjacent switchback landing at two treads and its eastern guard. The stair's eastern edge is narrowed from 2.19 m to 1.366 m total tread width while retaining all sixteen original rise/run profiles, the level arrival and the full original landing. The eastern guard is repositioned and narrowed in the X direction; three modeled connectors/posts close the resulting upper gallery seam. This is a game-asset correction only, not real-world construction or accessibility guidance.

| Original intersection | Corrected stair and landing |
| --- | --- |
| ![Before](render/landing-before.png) | ![After](render/landing-after.png) |

Native Blender cold reopen: 790 mesh owners, four packed maps unchanged; 400/400 tread support rays. Native Godot 4.8 new matched local fixture: 600/600 landing supports; clear samples **470 → 563**, zero remaining intrusive stair hits and no new collision names; **1,000/1,000** stair collision results identical at four fixed lateral positions including the original X = −1.745 m; new stair-bay guard blocks **18/18** versus 6/18 before. Both exterior/optional masks agree. The remaining 37 blocked landing samples are existing non-stair geometry, including intact perimeter guards. All 679 protected exterior mesh owners (including door/ramp metadata), 758 protected native mesh owners, 19 exterior materials and original texture bytes match exactly. [Localized fixture results](model/landing-proof.json).

**Still draft, not approved.** The prior 614/49/70 route tests and 192 roof rays belong to the original checkpoint; the exact legacy test fixture was not available to replay. The new local collision fixture is not an end-to-end controller or timing benchmark. Independent reference, LODs, full interactions, formal review and release gates remain open.

## December 26 matched controller recheck

A new native Godot 4.8 bounded CharacterBody3D motor fixture (0.46 m wide, 1.79 m tall; collision-checked movements no longer than 25 mm horizontally and 0.20 m vertical step limit) traversed grade → all three switchback flights → upper gallery → Room 1 → return. Both original and corrected GLBs completed the route in both exterior-only and optional classroom configurations. Each of the four runs completed **5,050 movement increments and 28 waypoints**; total **20,200 increments and 112 waypoints**. The closed Room 1 leaf blocked both models at the same 34-step approach. At the former stair-bay opening, the original completed 45 steps to the top stair tread (not a fall), while the corrected guard blocked movement after 22 steps at the new extended gallery handrail.

The stair controller fixture did **not** pass: after two motor attempts, both original and corrected variants stopped before tread 1 with the same contact-normal issue. The removed-eighth-tread test is therefore non-informative. Static stair contact parity remains verified, but continuous stair traversal is not newly verified. This is a new matched controller fixture, not a replay of the historical 614/49/70 tests or a shipped player motor. No geometry or material files changed in this recheck.

[Raw matched controller results and prior failed attempt](model/controller-proof.json) · [Reproducible fixture script](model/controller-proof.gd). Scope independently reviewed; draft remains **not approved**.

## December 26 recovered stair-positive calibration

A separately recovered, original native Godot 4.8 west-stair motor (0.60 m diameter, 1.80 m height, X = −2.100 m outer approach) replays its exact December 21 stock trace byte-for-byte. Running the same route on the corrected exterior, with only the explicit input SHA and owner-count pins updated, reaches all **16/16 stair treads** and the upper gallery turn in both versions. Each records **457 swept movement increments** (313 grounded and 144 bounded airborne phases); matching numeric differences are at most 0.735 mm. Removing tread 8 stops both at tread 7, and both direct guard-removal controls retain the original rail-to-tread obstruction differential.

Both still stop at the same head-clearance obstruction **1.36 m short of Room 1**; neither completes the return. This is an exterior-only calibrated stair ascent and turn proof, distinct from the two-attempt hold of the newer motor and the existing ramp/guard pass. No optional classroom kit, historic 614/49/70 full route, shipped motor, benchmark or whole-building approval is claimed. Geometry is unchanged. [Reproduction and raw matched traces](model/stair-calibration/REPLAY.md).

## December 26 local Room 1 contact diagnosis and native passage

The recovered staircase motor's reported head-clearance stop is a floor-overlap contact, not a demonstrated overhead obstruction. At the exact previous position, the capsule foot is **2.91 mm below** the deck surface. An actual Godot upward query reports the structural deck, with upward normal (0, 1, 0); querying the same X/Z at deck + 0.30 mm is clear. A fresh old-style downward settle again overlaps the support and stops on its floor normal. These results match between original and corrected models; no geometry was cut.

A separate localized native Godot CharacterBody3D move-and-slide fixture, with the same 0.60 × 1.80 m capsule and unchanged collision, natively settles and traverses the remaining **1.36 m** to the Room 1 target and back. Each model completes **46 forward and 46 reverse** movement steps, total 184; all movement rows, support and contact records, and positions match exactly. All contacts are the structural floor with upward normals; return position error is under 0.072 mm. This local fixture starts at the previous obstruction location near the doorway and is not connected to the earlier stair ascent. No full stair-to-room continuity, gallery approach, descent, optional kit, closed-leaf control for this fixture, shipped motor or benchmark is established. The earlier ramp/guard and calibrated stair ascent remain separately verified; draft not approved. [Raw native diagnosis and local passage fixture](model/room1-local/REPLAY.md).

## December 26 same-body joined stair-to-Room 1 round trip

The calibrated stair mover and native grounded gallery movement now join on the same physical CharacterBody3D, without relocation or reset. In four actual Godot 4.8 headless runs (original and corrected exterior, each with and without the exact 78-owner classroom kit), every route completes **16 ascending and 16 descending transitions to grade**, actual entry to Room 1, and return to the initial grade position. Each records **1,007 movement samples** (415 ascent, 323 flat, 269 descent; 4,028 across four runs), plus a separate native support acquisition. The flat stages are grounded; the stair phases include bounded swept transfers. Maximum stride is 30.001 mm, and total return-position errors are below **0.016 mm** (same planar start/end). Physical support/role and gate outcomes agree between models; minor numeric contact differences remain. All geometry and the original capsule are preserved.

Two further native static closed-leaf controls with the kit loaded both finish the ascent but stop at the actual Room 1 door collider on the 30th flat-stage attempt. Neither enters the room or returns. The earlier missing-tread and guard calibration negatives remain separately valid. This verifies the specified full stair-to-room route and return in the new bounded native fixture, not the historical 614/49/70 fixture, production gameplay, a working door animation, whole-building approval, or performance. [Exact scripts, input pins and raw matched native results](model/joined-route/REPLAY.md).

## Classroom door pivot correction (local non-frame clearance)

All three actual operable leaves at the advertised 105° travel intersected adjacent masonry in the original imported model. The hinge axes were adjusted by +5 mm X and −5 mm Z in glTF (equivalent Blender X/Y), with an opposite local vertex shift that preserves the closed-door world geometry to 0.12 µm. Only the three doors changed; 787 other editable mesh owners and the optional classroom kit are unchanged. Fresh Blender door export matches the corrected GLB exactly.

Godot 4.8 tested 2,101 fixed angles per leaf, with and without kit: **732 → 0 non-frame collision poses out of 12,606 per variant**. The same 24 native fixed-angle doorway runs retained 12 open 105° round trips, 12 closed-leaf blocking controls and 5,488 floor-support checks. The existing own-frame hinge/seating contacts remain (2,076→2,066 sampled poses per door/configuration), so this is not a completely collision-free animated door. No sustained closed-block, dynamic hinge, occupant-aware motor, whole-building approval or physical timing claim. Three independent scoped geometry and visual reviews passed. [Native proof](model/door-travel-proof.json).

| Original 105° detail | Corrected 105° detail |
| --- | --- |
| ![Original](render/door-travel-before.jpg) | ![Corrected](render/door-travel-after.jpg) |

The close matched renders use the actual editable source, identical camera and lighting, and are grainy owing to unavailable denoising. They show the local Room 1 hinge junction only; existing full-building renders remain historical context. To replay, put [project config](model/door-travel-project.godot), [sweep script](model/door-travel-sweep.gd), [route script](model/door-travel-routes.gd), the original GLB (from parent commit `e3d962f679fa79a1c4fc60f6ee37dde5a3948f4f`) as `stock.glb`, this corrected GLB as `candidate.glb` and optional classroom GLB as `kit.glb` into a temporary Godot 4.8 project. Import headlessly. Run `godot --headless --path <project> --script sweep.gd -- candidate kit`, and `godot --headless --path <project> --fixed-fps 120 --script routes.gd -- candidate kit 1 105` (or `stock`, `core`, rooms `2`/`3`, closed `0`).

## Native undercroft circulation circuit

The published hinge-corrected exterior (SHA-256 `db41ff33f38a97a6d2840e170cabf8bf00ab7319266b91031d52b73f67775aea`, 711 owners) and unchanged optional classroom (SHA-256 `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58`, 78 owners) were used without model edits. Four native Godot 4.8 circuits (both directions, core and kit), one capsule per run, 120 Hz, 34.2 m each; 13,680 supported positive ticks, max foot error 4.610 mm, lateral drift 0.020 mm. Four pier negative controls passed: reverse reported native slide contact with shoe 007, forward sustained 30 ticks of stopped movement and a prospective 10 mm native capsule query intersected only shoe 004. The original forward timeout is retained and not counted as proof. Two omitted-grade controls detect empty floor support on the first tick; no falling claim. Total 15,038 supported samples. Three independent scoped reviewers passed. [Actual receipts](model/undercroft-native-results.txt), [controller](model/undercroft-route.gd), [project](model/undercroft-project.godot). To replay, copy the exterior and optional classroom as `exterior.glb` and `kit.glb`, the project as `project.godot` and controller as `controller.gd`; use Godot 4.8 headless import, then `godot --headless --path <project> --script controller.gd -- full core forward`, varying core/kit, forward/reverse and full/pier/missing. This covers only the calibrated undercroft circuit, not arbitrary navigation, the historic 614-point suite, Unity, performance, visual or whole-building approval.

## Localized north gutter visual attachment

The previously private north gutter gap is now corrected in the published editable Blender and exterior GLB. One 80 × 18 × 52.5 mm connector spans the modeled 40.4997 mm gap and overlaps each original surface by approximately 5.95 mm in nine native ray samples. Nine south controls retain the existing 80.4999 mm gap; all 711 original exterior owner records and the optional classroom kit remain identical. The reopened editable file retains the 793 old objects and adds the one connector; four inherited packed texture paths are now relative with unchanged contents. Three independent scoped reviews passed.

| Before | After |
| --- | --- |
| ![Before gap](render/north-gutter-before.png) | ![After visual connector](render/north-gutter-after.png) |

[Native contact proof](model/north-gutter-proof.md), [test](model/north-gutter-contact.gd), [project](model/north-gutter-project.godot). **Draft, not approved.** This is a solid visual attachment, not a functioning drain or structural/circulation/benchmark verification. The previously verified route tests were not rerun for this high-mounted attachment.

## Native Room 2 chalkboard focus and access

Both core and furnished fixed 17.28 m round trips passed 1,728 native supported progression checks each. At the actual stopped stance, 81 furnished rays hit the chalkboard, all corresponding core-only rays were empty, and 18 adjacent-room rays per arm hit the named partitions. Both closed static leaf controls physically block the capsule. Three independent scoped reviews passed. [Exact results](model/chalkboard-native-results.md) · [Controller](model/chalkboard-route.gd) · [Project](model/chalkboard-project.godot). Geometry unchanged; draft, not approved. No actual chalkboard writing, dynamic door motion or whole-building claim.

## North downpipe visual wall ties

The north downpipe already contacted its gutter at the top, but had unsupported visual gaps of 104.5 mm at the lower pier and 34.5 mm at the two upper masonry bands. Three matching rooflight-material visual wall ties now bridge those gaps, with 5 mm modeled contact embed at each end; all original 712 exterior mesh owners and the classroom kit are unchanged.

| Lower tie before | Lower tie after |
| --- | --- |
| ![](downpipe-ties/lower-before.png) | ![](downpipe-ties/lower-after.png) |

Native Godot: 0→54 tie-end first hits; 54 omitted-attachment controls per arm; unchanged 775 fixed-position capsule overlap samples per floor/arm (3,100 total); north roof-gutter and south gap regression checks unchanged. Candidate reruns both exact earlier Room 2 native routes and closed-door controls without differences. Three independent scoped reviews passed. [Actual lower and upper detail, native proof and replay](downpipe-ties/README.md). Draft, not approved. This is modeled visual attachment only, not functional drainage, physical clamp engineering, structural or whole-building approval.

## South gutter visual attachment

The south modeled gap of 80.50 mm is now bridged by one rooflight-material connector, with approximately 6.00 mm contact overlap per end. Actual native strict contact test 0/18 to 18/18, nine north and nine original south surface samples and 18 omission controls per arm. All 715 previous GLB owners and 797 recorded Blender object fields preserved; optional classroom unchanged. Earlier north ties, both standing masks, and Room 2 open/closed routes retain exact native evidence. Three independent scoped reviews passed. [Matched original/corrected detail and native replay](south-gutter-repair/README.md). Draft not approved; visual attachment only, no drainage, structural or whole-building approval.


## December 30 south downpipe localized visual attachment

Three short rooflight-material ties connect the south pipe to its lower pier and upper column. Actual Godot 4.8 required contact **0/54 → 54/54**, 54 omission controls per arm; approximately 5 mm overlap, both south and north standing masks (3,100 positions), earlier gutter/tie checks and exact Room 2 controls retained. All 716 original GLB owners and 798 editable-source records preserved; three independent **scoped** reviews passed on the exact revision. [Matched detail and native proof](south-downpipe-ties/README.md), [actual comparison](south-downpipe-ties/matched-details.png). Draft, not approved; no structural, hydraulic, performance or whole-building claim.
