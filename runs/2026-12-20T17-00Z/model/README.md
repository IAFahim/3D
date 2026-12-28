# Ullahpara Floodplain Courtyard Homestead

**Draft · not approved** · Village homes · 2026-12-20 17:00 UTC

![Current corrected draft native render](current-draft.png)

[Original pre-repair preview](Preview.jpg)

An original 19.4 × 16.4 m family compound study: two sleeping ranges and a detached cooking house share a raised, working courtyard. Porch roofs, an offset privacy entry, and rainwater jars are actual modeled geometry. This is a fictional study, not a surveyed house or building-code certification.

- [Editable Blender source](Ullahpara-Courtyard.blend)
- [Textured exterior GLB](Ullahpara-Courtyard-Exterior.glb) · closed at rest; its animation moves four doors and four shutters.
- [Separate optional interior GLB](Ullahpara-Courtyard-Interiors.glb)
- [Original draft verification data (before repair)](Draft-checks.json)

Before the localized repair, the original source and both GLBs reopened independently. The exact original open exterior passed 625 sampled walking positions, including with the separate interior loaded. Closing the doors blocked all four room approaches in the body-ray check. This is sampled geometry evidence, not engine collision or a full motion sweep.

The [AUST Journal Ullahpara field study](https://www.aust.edu/storage/files/4gnlx0OObWA3mSORZAVrdIGQ2i7v9xUcAMM18NTP.pdf) informed the courtyard arrangement; no source imagery, plans, or specific home were reproduced. Uses the three main-branch [Imphenzia PixPal CC0](https://imphenzia.com/imphenzia-pixpal) maps. Base color and emission are embedded unchanged; glTF roughness and metallic are a channel conversion from the exact packed Attributes map.

Independent reference alignment, full interaction and engine collision, orbit and LOD GIFs, LODs, billboard, the 1,024-building benchmark, and independent review are still open.

## December 26 localized planter and vessel correction

The south work-court storage vessel intersected the existing solid potting bed. The exact editable source and exterior GLB now move this one vessel 0.18 m west. Nothing else in the native model or exported binary data has been altered.

| Prior contact | Corrected separation |
| --- | --- |
| ![Before](vessel-before.png) | ![After](vessel-after.png) |

Native Godot 4.8: 22/22 local import, ray, and moving-capsule checks passed. Actual geometry: 12 intersecting vessel triangles → 0, 20 mm gap, 12/12 floor support points; 251 protected exterior mesh owners and entire original GLB binary chunk identical. Editable Blender source reopened exactly; 275 other object transforms, all 266 meshes, 20 material graphs, 8 actions and 4 packed image bytes are unchanged. The 25 mm local footprint audit removed 304 previously reachable samples but created no disconnected open ground; this is an intended occupied-footprint tradeoff, not a claim that every original walking point stays clear. [Localized verification](Vessel-repair-checks.json).

**Draft only.** The earlier 625-position full-compound sample was on the original draft and was not rerun. No approval, whole-compound controller behavior, LOD or benchmark claim.

## December 28 optional interior bed-support repair

The three existing beds floated 175 mm above their finished floors. Four matching dark sal timber feet per bed now connect each frame to its floor, without changing the exterior, existing kit meshes, bedding, materials or animation.

| Before | After |
| --- | --- |
| ![Before, matched cutaway](../bed-support/before.png) | ![After, matched cutaway](../bed-support/after.png) |

Native Godot 4.8 verified the twelve supports with 60 top and 60 bottom contacts. All 5,384 sampled standing positions and 169 supported swept-capsule increments per arm are unchanged. Removing the new support colliders restores the original missing contacts. The original 625-position full-compound fixture was not replayed. [Scoped repair and native fixture](../bed-support/README.md). This is a draft, not structural certification or whole-building approval.

## Localized three-plinth threshold surface correction

The three brick plinths and finished threshold floors had overlapping top faces at the same 0.24 m elevation, causing a black surface artifact in the isolated native model render. Each plinth now has a recessed center beneath its unchanged finished cap. The exposed walking height and outer ring remain exactly the same; all existing unrelated geometry, animations and the optional furnished interiors are unchanged.

Native Godot: 48 separate-owner duplicate top samples → 0, all 24 ring samples and 2,883 combined exposed top samples per model retain the 0.24 m height. Three independent scoped reviews passed.

| Actual isolated plinth/cap before | Actual isolated plinth/cap after |
| --- | --- |
| ![Original cutaway](../threshold-repair/before.png) | ![Corrected cutaway](../threshold-repair/after.png) |

[Native proof, source identities and replay](../threshold-repair/README.md). Draft, not approved. No historic 625-position replay, whole-building movement, timed renderer or structural claim.

## December 28 arrival-stair side surface repair

Three adjacent tread pairs overlapped by 20 mm, duplicating coplanar external side strips. Trimmed only those concealed faces of the lower three treads; the exterior GLB and editable Blender source now agree on the exact three altered meshes. The stair union and exposed tread elevations remain unchanged. Actual isolated renders show the three black side streaks removed.

| Before | After |
| --- | --- |
| ![Three black side strips](../arrival-stair-repair/before.png) | ![Corrected side surfaces](../arrival-stair-repair/after.png) |

Native Godot: 54 duplicate side-owner samples → 0; 36 adjacent controls per variant, 2,420 unchanged static support samples across original/corrected and core/furnished scenes. Four exploratory walking runs still stop on the existing mound facing after four step events; no complete stair traversal or accessibility claim. Three independent scoped repair reviews passed. [Exact repair, receipts and replay](../arrival-stair-repair/README.md). Draft, not approved; no structural or whole-building claim.


### Court-side roof drip-edge attachment
Three existing rails moved inward by 20 mm, closing the approximately 16 mm detached gaps and preserving the original geometry, UVs and embedded textures. Godot 4.8 native paired support: 0/27 before, 27/27 after; all 27 omission controls and three remote controls passed. Three independent scoped reviewers passed. [Matched north section, data and source check](../roof-drip-repair/README.md). Draft, not approved; no structural, drainage, whole-building or continuous-length certification.
