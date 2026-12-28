# Varendra Roofless Cell Court

Heritage · Dec 18, 2026, 02:24 UTC · **Draft · not approved**

An original northern Bangladeshi brick ruin study inspired by the courtyard-facing cells at Paharpur. Two square open-air rooms share a low brick wall. Both courtyard bays are deliberately unroofed and permanently open, with no fictitious door, flat backdrop, or sealed arch. This is a new game asset study, not a reconstruction of a real site.

| Download | Contents |
| --- | --- |
| [Textured GLB](model/Exterior.glb) | 29 mesh nodes and 6,166 triangles; open bays, recessed floors and brickwork |
| [Simplified LOD1 GLB](model/LOD1.glb) | 2,294 triangles (62.8% fewer); optional draft, not a replacement for LOD0 |
| [Editable Blender source](model/Varendra-Roofless-Cell-Court.blend) | Named structures, packed textures, three orthographic cameras |
| [Draft checks](draft-checks.json) | Exact file hashes, reference measurements, and geometry tests |

### Original transparent references

The top row is the original generated reference art, split from one registered sheet without rescaling or repainting. The bottom row is an actual transparent render from the downloadable Blender model using the same framing and scale.

| Front | Right | Top |
| --- | --- | --- |
| <a href="references/front.png"><img src="references/front.png" width="210" alt="Front: the two courtyard bays"></a> | <a href="references/right.png"><img src="references/right.png" width="210" alt="Right: the weathered low wall and raised rear edge"></a> | <a href="references/top.png"><img src="references/top.png" width="210" alt="Top: two open-air brick cells"></a> |
| <a href="renders/front.png"><img src="renders/front.png" width="210" alt="front: exact-model Cycles render"></a> | <a href="renders/right.png"><img src="renders/right.png" width="210" alt="right: exact-model Cycles render"></a> | <a href="renders/top.png"><img src="renders/top.png" width="210" alt="top: exact-model Cycles render"></a> |

[Comparison checks](renders/registration.json): silhouette overlap is 93.8% front, 93.6% right, and 99.5% top. The open bays and roofless floors were checked on the model. Light and brick/floor detail still differ from the reference art; this is not an appearance pass.

The footprint is 7.75 × 4.10 m. Clear rooms are 3.20 m square and ground-level bays are 0.955 m and 0.941 m wide. A 0.64 × 0.22 × 1.72 m sampled player proxy cleared 2,172 entry/return poses; all 2,592 floor rays were supported. Three positive wall controls caught collisions. These are geometry checks, not target-game collision certification. No movable or detachable parts apply to this fixed ruin.

[LOD1 checks](model/LOD1-checks.json): all three fixed-view binary silhouettes match LOD0 exactly, and all sampled entry and floor controls pass. Brick and paving swatches differ; switching distance and rendered appearance are unverified. No frame-time result.

Source and GLB independently reopened. The common-scale camera directions and retained placement targets are in the source. Orbit and LOD GIFs, additional LODs, billboard, dedicated collision, 1,024-instance benchmark, and independent review rounds are not yet delivered. The asset stays on its dated branch.

Typology: [ICOMOS plan of the Paharpur monastery](https://whc.unesco.org/document/153192#page=3) and [UNESCO site description](https://whc.unesco.org/en/list/322/). No source illustration is included. Textures: [Imphenzia PixPal, CC0](https://imphenzia.com/imphenzia-pixpal).


## Native dual-cell courtyard crossings

[Verified LOD0 and LOD1 fixture, controls and first-attempt receipts](dual-cell-route/dual-cell-results.md). Both exact models complete the fixed west/east cell route: 4,136 native movement steps, 4,138 accepted support observations, with six pier, partition and omitted-ground controls. Three scoped reviews passed. Existing model bytes unchanged; temporary test terrain is not included. Different floor-owner sample counts mean this is not full LOD equivalence, an artistic approval, or a whole-building or performance result.
