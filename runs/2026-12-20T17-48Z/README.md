# Dhaka Turncourt Bus Concourse

**Draft · not approved** · Urban infrastructure · 2026-12-20 17:48 UTC.

An original, fictional Dhaka inter-district terminal for a game environment. Three staggered standing-seam roofs admit light over a steel boarding hall. The street drop-off and shallow public ramp feed a raised concourse with a staffed ticket-bank layout, separate service pod, and three numbered boarding pockets. Platform rails and a tactile band separate waiting passengers from the coach apron except at the three marked gates. This is not a reconstruction, building specification, traffic plan, or accessibility certification.

![Actual corrected Blender model preview](Turncourt-Roof-Preview.jpg)

[Original draft preview before the roof correction](Turncourt-Preview.jpg).

| File | Contents |
| --- | --- |
| [Textured exterior GLB](model/Turncourt-Exterior.glb) | Roofs and exposed frames, curb and boarding gates, ticket windows, restroom shells, markings and approach. |
| [Editable Blender source](model/Dhaka-Turncourt-Concourse.blend) | Packed palette maps, named structures and door leaves, separate kit and preview collections. |
| [Optional fittings GLB](interior/Turncourt-Optional-Fittings.glb) | Waiting benches, ticket console trays and service basins. Load at the same origin as the exterior. |

The plot is 43.6 × 33.2 m. Blender is Z-up and the street is along negative Y; the GLB uses standard glTF Y-up. The passenger platform is 0.18 m above the vehicle area. The central ramp climbs that rise over 2.35 m. The restroom leaves are separate and placed open in the draft; embedded door animation, travel/locking checks, onboard movements and detachable elements are not part of this run.

## Verified

The packed Blender project and both textured GLBs reopen cold. A 0.46 m × 1.79 m Godot 4.8 CharacterBody3D passed 628 of 628 continuous movement checkpoints with and without the optional kit: street to ramp, ticket windows, all three boarding pockets, west service room, and back to the street. An attempted sideways crossing met the intended bus-side guard, and an omitted ramp failed the elevation check. Collision uses the exact imported mesh shapes and true box dimensions for the two rectangular grade surfaces. This is a controlled game-space traversal test, not a tested vehicle simulation, Unity result, or building-safety claim.

The [Dhaka North City Corporation tender’s public description](https://www.eprocure.gov.bd/resources/common/ViewTender.jsp?h=t&id=1370916) lists ticket counters, waiting areas, toilets, drainage and pedestrian passage as functions of a local inter-district terminal. That informed the program here; no site plan, photograph, logo or third-party mesh was copied. The source packs the committed [Imphenzia PixPal CC0](https://imphenzia.com/imphenzia-pixpal) maps. The GLBs embed the exact Base Color and Emission atlases plus a glTF-compatible metallic/roughness derivative of the source Attributes map.

## Open

Independent transparent references and paired orthographic renders, LODs, billboard, orbit/LOD GIFs, complete interaction checks, the 1,024-instance timing benchmark and all independent review rounds remain open. The product render is a preview of this exact model, not an independent reference.


## December 26 native seating occupancy recheck

The unchanged exact exterior and optional fittings were imported into Godot 4.8 (766 exterior mesh owners and 130 optional owners). A separate experimental static four-box seated body proxy used the existing 24 seat targets on all 12 actual benches. All **2,376/2,376** native seat-strip support rays hit their expected strips. All 96 seated body box probes cleared the asset geometry. With the other 23 seated proxies physically enabled, all 24 standing approach routes cleared **28,704** sampled positions, and all 24 reverse routes cleared the same number after a clear standing stance and releasing that occupant. Each of the 24 occupied targets blocked duplicate occupancy without blocking the neighboring seats; a test-only standing obstruction retained the current occupancy, then all 24 cleared after removing the blocker and released without retaining an occupant collider.

[Native occupancy receipt](interior/seat-native-proof.json) · [Fixture script](interior/seat-native-proof.gd) · [Exact derived seat targets and paths](interior/seat-native-targets.json).

These are actual **static collision queries and test-only collider state transitions** on the existing draft, not a moving character's animation, a shipped reservation controller, an in-process JavaScript bridge, or a replay of the original 628 route checkpoints. No character rig or animation is supplied in the original assets; native seating animation and production integration are still unverified. At the time of the seating recheck, the exterior, editable source, optional kit and original preview were unchanged. The later roof correction is documented below. Draft not approved.

## December 26 roof-carrier visibility correction

The original folded steel carriers in the middle and rear roof tiers protruded through the standing-seam sheet. The revised editable source clips only the protruding upper volume of 14 existing carriers to approximately 1 mm beneath the actual roof top, preserving their lower faces, modeled portal joins, and the seven original front-tier carriers. All 14 meshes remain closed; 752 other exterior mesh owners, every original GLB node (including restroom leaf metadata), materials, embedded maps and all 883 other editable mesh owners are unchanged. The optional furnishings are unchanged.

![Matched before: exposed navy carrier through the sheet](roof-repair/roof-detail-before.jpg) ![Matched after: continuous roof surface](roof-repair/roof-detail-after.jpg)

Godot 4.8 imported the exact original and corrected exterior meshes. On 6,405 matched roof-footprint rays, visible carrier hits dropped from 272 middle + 2,013 rear to zero (front control stayed zero). All 6,405 underside hits retained their previous height to within 0.001 mm. Three independent localized geometry reviews passed, including carrier closure, material/UV, modeled joins and protected owners. The prior native seating fixture was replayed on both exteriors, with byte-identical results: all 2,376 support rays, 96 seated boxes, 57,408 approach/return samples and occupancy controls retained their results. The original 628-route fixture, independent references, timing benchmark, complete interactions and whole-model approval remain open. This is a modeled visual correction only; not structural, building-code or weatherproofing certification.

[Matched roof overview before](roof-repair/roof-full-before.jpg) · [After](roof-repair/roof-full-after.jpg) · [Native and independent proof summary](roof-repair/roof-repair-proof.json) · [Native ray fixture](roof-repair/ray-fixture.json) · [Godot script](roof-repair/roof-rays.gd).

## Ticket-counter wayfinding ledge support correction

Three dark sign bands were visibly detached from the ticket-counter frames: 243 paired triangle rays measured a 160 mm gap. The corrected draft adds six narrow navy end supports matching the existing frame material and palette, two per sign. Their modeled height is 162 mm, including approximately 1 mm embed at each end; the central gap, cream slot markings and the service-window opening remain intentionally clear.

| Before (actual Blender render) | After (actual Blender render) |
| --- | --- |
| ![Detached sign bands](ledge-support/detail-before.jpg) | ![Six fitted end supports](ledge-support/detail-after.jpg) |

Godot 4.8 imported the exact models and measured 0/54 original support contacts and 54/54 corrected contacts. Minimum modeled embed was 0.999928 mm; all prior 766 exterior owners and 897 editable mesh owners remain exact, as do the optional fittings and images. Three independent localized reviews passed. The [native contact script](ledge-support/ledge-rays.gd) and [proof](ledge-support/ledge-support-proof.json) describe this localized correction. The matched CPU render is intentionally a detail check, not a new independent reference; prior full route, seat and roof fixtures are retained, not claimed rerun. Full review, native gameplay and timing remain open. **Draft · not approved.**

## Native service-basin approaches and direct ray isolation

The exact published exterior SHA-256 `0736a8add9c752d4d18ba854dd5b56e707d23b1496c59f3fb2264b501652022b` (772 owners) and optional fittings SHA-256 `df40590f25a582d10b574b6174ea268d9371cc20df7090245c8e87f86703c110` (130 owners) are unchanged. Godot 4.8 native capsule (0.46 × 1.79 m, 120 Hz) traversed and returned from both fixed service basin stances, with and without kit: four 6.3 m routes, 2,520 per-tick floor-support checks, maximum foot deviation 0.427 mm and lateral drift <0.00084 mm. At each actual stopped stance, the intended basin ray was empty without kit, and hit the correct ceramic basin top with kit. All four opposite-basin rays hit the actual central partition, same points in both configurations. Three independent scoped reviews passed. [Actual receipts](model/basin-access-native-results.txt), [script](model/basin-access-route.gd), [project](model/basin-access-project.godot). Replay by copying exact exterior and fittings into a temporary Godot project as `exterior.glb` and `kit.glb`, controller as `controller.gd`, config as `project.godot`, importing headless and running `godot --headless --path <project> --script controller.gd -- kit west` (also core/east). This is a bounded native approach and local direct-ray test, not actual hand use, IK, plumbing, door operation, general accessibility, performance or whole-building approval.

## Restroom leaf hinge attachment correction

Both existing turquoise restroom leaves were visually detached from their intended masonry jambs: the original pivot-to-jamb gap was at least 31 mm. The corrected editable Blender and exterior GLB add two small navy bracket-and-pin assemblies per leaf, reusing the existing palette. The 36 × 27 × 80 mm fixed brackets overlap their jambs by approximately 5 mm; each 30 mm diameter, 80 mm high pin is coaxial with the unchanged leaf pivot. All 772 original exterior mesh owners, 903 editable mesh records, original packed textures and optional furnishings remain unchanged.

| Before (actual Blender detail) | After (actual Blender detail) |
| --- | --- |
| ![Detached original restroom leaf](hinge-repair/detail-before.jpg) | ![Fitted hinge attachment](hinge-repair/detail-after.jpg) |

Godot 4.8 imported both actual exteriors. Attachment rays improved from 0 to 36/36, with minimum jamb embed 5.0 mm and pin/bracket overlap 4.697 mm. At 626 sampled fixed leaf poses across both leaves (−180° to −102° in 0.25° steps), the candidate retains 1,252 pin/leaf interior contact witnesses and at least 8.999 mm bracket clearance. The four matched basin approach/return routes with and without furnishings retain 2,520 supported movement samples per arm and byte-identical summary results. Three independent localized reviewers passed the exact geometry, native receipts, and matched detail evidence.

[Proof and exact hashes](hinge-repair/proof.json) · [Native receipts](hinge-repair/native-results.txt) · [Hinge fixture](hinge-repair/hinge-proof.gd) · [Basin regression](hinge-repair/basin-regression.gd). This is a modeled attachment and sampled fixed-pose test; not authored dynamic animation, continuous collision, structural certification, accessibility, timed benchmark or whole-building approval. **Draft · not approved.**

## Native restroom door lifecycle fixture

The existing hinged door meshes now have a separate native scripted interaction test using their exact geometry and pivots, not model-authored dynamic animation. Four west/east and core/kit configurations each complete an occupied-door hold, inward clearance to the original basin, close, reopen and return. All 1,248 sampled poses, 120 hold ticks and 2,520 floor-support checks pass. Six closed-block, unguarded overlap-query and stale-visual controls pass; three independent scoped reviews accepted the exact fixture. [Reproducible native proof](hinge-repair/restroom-dynamic-results.md) · [Test script](hinge-repair/restroom-dynamic.gd). Model bytes unchanged. **Draft · not approved.** The sampled occupant guard is not a continuous whole-scene sweep, production controller, physical injury prevention, structural or full-building approval.

## Native numbered boarding-bay wayfinding

Three local 1.6 m round trips per arm verify sampled sign visibility in core and furnished configurations. 1,932 supported native checks, 156 exact glyph first hits and 156 expected backing-panel first hits after omitting only the 26 selected numeral colliders. Three independent scoped reviews passed. [Results](model/boarding-signs-native-results.md) · [Controller](model/boarding-signs.gd) · [Project](model/boarding-project.godot). **Draft · not approved.** Geometry unchanged. No sign legibility, interlane route, boarding or whole-building approval.
