# Buriganga Bathhouse Ruin

**Draft · not approved** · heritage · 2026-12-20 17:24 UTC.

This original Old Dhaka study is a fictional, abandoned late-Mughal-influenced bathhouse. It is not a reconstruction of Lalbagh Fort or any known address. The main room has an actual hollow masonry dome with three modeled openings, not a closed ceiling beneath a decorative dome. A smaller barrel-vaulted cool room opens onto a wet service court with a protected outlook. The conserved entrance and ruined service wing are visibly distinct. Existing water geometry represents standing rainwater, not a working bath or water simulation.

![Native model preview, not an independent reference](Buriganga-Preview.jpg)

| Files | Contents |
| --- | --- |
| [Textured exterior GLB](model/Buriganga-Exterior.glb) | Model, roof, open circulation, fixed conservation barriers and site slab; packed textures. |
| [Editable Blender source](model/Buriganga-Bathhouse-Ruin.blend) | Packed exact palette inputs, named exterior, optional fittings and render-only rig. |
| [Optional GLB fittings](interior/Buriganga-Optional-Fittings.glb) | Benches and cool-room service fittings. Import at the exterior origin without moving or scaling. |

Coordinates are meters. Blender uses Z up and the entrance faces negative Y; the GLB uses normal glTF Y-up conversion. Site extent is approximately 17.37 × 16.25 m; the main dome reaches 5.44 m above datum. The playable route starts at street level, rises by two 100 mm steps to the +0.20 m floor, passes the main and cool rooms and opens into the east service court. Not all modeled ground is advertised as a playable route. No climb, functioning plumbing, roof access, or underground heating is claimed.

## Verified in this draft

The Blender file and both GLBs opened from fresh processes. The exact GLB in Godot 4.8 cleared 49 round-trip route checkpoints with and without optional fittings using a 0.46 m wide × 1.79 m tall CharacterBody3D. Its interior exclusion gate and all four tested exterior fence approaches blocked the proxy; omitting the portico floor failed at the second step. This tests collision on one specified route, not all engine controls, jumping, or Unity. Sampled arch headroom is at least 2.306 m across the middle 0.64 m of each of four openings. Narrow masonry bearing closures eliminated 246 missing ray hits along the cool-room vault in matched Blender/export checks without changing the four arch clearance profiles.

[Bangladesh Tourism Board: Lalbagh Fort](https://beautifulbangladesh.gov.bd/loc/dhaka/4) documents the broader historical bathhouse precedent. No external plans, photographs or meshes were copied or included. Materials use the committed [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) CC0 inputs. BaseColor and Emission bytes are retained in the GLB; the exact source attributes are packed in the Blender file and encoded to equivalent glTF channels on export.

## Open gates

The preview is a real render of this draft, not an independent orthographic source reference. The independent transparent reference set, matched renders, orbit and LOD transition GIFs, portable LODs/billboard, formal review rounds, and 1,024-instance benchmark are still open. The extant locks are static conservation barriers, not working historic doors. No release or approval is claimed.
