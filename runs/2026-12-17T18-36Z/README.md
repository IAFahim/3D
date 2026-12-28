# Haat Pavilion · rural produce market shed

**Draft · not approved.** Rural infrastructure lane, scheduled Dec 17, 18:36 UTC.

A fictional open-sided Bangladeshi produce-market shed, inspired by the timber-post and corrugated metal form in the [LGED Sutang Rural Market survey, A4.4–2](https://oldweb.lged.gov.bd/UploadedDocument/ProjectLibraryGallery/481/4R%20CR%285%2914015%20Appendixes%2001.pdf#page=50). Dimensions are this game asset's design, not a survey reconstruction. No survey photos are packaged. The embedded base-color texture is the repository's CC0 PixPal palette; other palette maps are not yet applied in this draft.

| Download | Content |
| --- | --- |
| [Haat Pavilion GLB](model/Haat-Pavilion.glb) | Textured exterior, 3,172 triangles, 9.0 m roof width, 4.31 m ridge, separate roof surfaces, stepped brick plinth and ramp. |
| [Editable Blender source](model/Haat-Pavilion.blend) | Meter-scale structure, corrugated roof and optional trading fixtures in separate named collections, with packed palette. |
| [Trading fixtures GLB](model/Trading-Fixtures.glb) | Optional two counters, shared origin and scale, separately loadable, 192 triangles. |

The Blender source opened in a clean process; both GLBs independently imported into an empty scene with their embedded texture and UVs. Exterior and editable extents match. No claim of approval or building-code compliance.

The [compact orthographic contact sheet](orthos.webp) shows generated references above model renders, in front/right/top order. On this revision the palette no longer bleeds across UVs and duplicate purlins no longer poke through the corrugated roof. This is a visual check, not a passed reference or performance gate. The ramp extends beyond the generated right and top silhouettes; clearance and grade still need review.

Still needed: complete camera-matched reference and render checks, playable human-proxy/collision test, LOD1/LOD2 and billboard, orbit and LOD GIFs, the full 1,024-instance performance gate, and independent review. This first checkpoint is for inspecting the actual model while those checks remain open.

## Localized ramp-crest repair — newer draft candidate

The original model and orthographic sheet above remain the dated baseline. A separate [refined ramp-crest draft](repairs/ramp-crest-refined/README.md) removes the raised ramp-to-deck lip by a local deck notch and trimming the last 6.6 mm of the ramp head. Three independent scoped reviews passed. The original steep 1:4.4 grade, toe, surrounding model and separate trading fixtures remain unchanged.

[Repaired GLB](repairs/ramp-crest-refined/Haat-Pavilion.glb) · [Editable source](repairs/ramp-crest-refined/Haat-Pavilion.blend) · [Before](repairs/ramp-crest-refined/render/ramp-before.png) / [after](repairs/ramp-crest-refined/render/ramp-after.png) · [Native results](repairs/ramp-crest-refined/native/results.md) · [Repair manifest](repairs/ramp-crest-refined/manifest.json).

The same actual native capsule completed two 10.6 m round trips (core and trading kit), each 1,070 movement updates / 1,071 support samples. This is a bounded geometric and native traversal correction, not a new accessibility, performance, reference-round, structural or whole-building approval. The first flat-cap alternative failed descending and was not adopted; the original baseline is retained.
