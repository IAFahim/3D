# Dhaka Turncourt Bus Concourse

**Draft · not approved** · Urban infrastructure · 2026-12-20 17:48 UTC.

An original, fictional Dhaka inter-district terminal for a game environment. Three staggered standing-seam roofs admit light over a steel boarding hall. The street drop-off and shallow public ramp feed a raised concourse with a staffed ticket-bank layout, separate service pod, and three numbered boarding pockets. Platform rails and a tactile band separate waiting passengers from the coach apron except at the three marked gates. This is not a reconstruction, building specification, traffic plan, or accessibility certification.

![Actual Blender model preview from the coach apron](Turncourt-Preview.jpg)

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

These are actual **static collision queries and test-only collider state transitions** on the existing draft, not a moving character's animation, a shipped reservation controller, an in-process JavaScript bridge, or a replay of the original 628 route checkpoints. No character rig or animation is supplied in the original assets; native seating animation and production integration are still unverified. Exterior, editable source, optional kit and original preview are unchanged. Draft not approved.
