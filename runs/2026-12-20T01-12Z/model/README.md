# Mirpur Rail-Side Split-Deck House

**Draft · not approved.** Fictional contemporary Dhaka housing with a split-level rear bar, shaded balconies and two roof landings. It does not reproduce a real address or another architect’s plan.

- [Editable Blender source](Mirpur-Rail-Side-Split-Deck.blend)
- [Textured GLB](Mirpur-Rail-Side-Split-Deck.glb)

Both files cold-reopened in Blender 4.3.2 with 608 parts and 7,296 triangles. The 30 optional interior elements are individually separable; the native file organizes them into a separate collection. The GLB has one embedded PixPal BaseColor atlas, with 11 material roles and nearest sampling. The Blender file also packs the original Attributes and Emission maps; the GLB does not bind them. [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) maps are CC0. The geometry is original; the local architecture and rail context were inspiration only.

A separate Godot fixture exercised the first nine stair treads up and down and the rear landing; no runtime controller or colliders are included in this static draft. The upper return flight, full circulation, interactions, independent aligned reference art, orbit and LOD previews, billboard, 1,024-instance benchmark and review are not complete. This is not a release, or a statement of building-code compliance or game readiness.

## Dec 26 localized balcony-screen attachment repair

**Updated draft · not approved.** The original gap finding is addressed by extending the 40 existing narrow fixed mullions in 20 screen assemblies to seat approximately 1 mm into the exact deck faces. The panel bodies, ventilation/clear seams between supports, all 568 other geometry owners, 30 removable interior pieces, textures and materials are unchanged. The edited Blender source and GLB remain separate editable/downloadable files. [Original checkpoint](https://github.com/IAFahim/3D/tree/fb0491ae0bdc22cc81ef5f3913fc8ab4665cf635/runs/2026-12-20T01-12Z/model) is retained in history.

| Matched original detail | Corrected detail |
| --- | --- |
| [![Original detached supports](../render/attachment-before.png)](../render/attachment-before.png) | [![Corrected fixed supports](../render/attachment-after.png)](../render/attachment-after.png) |

[![Current draft model render](../render/current-draft.png)](../render/current-draft.png)

Both edited files cold-reopened in Blender 4.3.2 and the GLB was imported independently in a Godot 4.8 static fixture. Both matched native ray sets measured 100 mm lower and 220 mm upper original mullion gaps changing to approximately 1 mm embedded contact (400 rays per set; 0→80 side-contact hits, 40 clear-seam controls unchanged). All 620 paired local capsule query results were identical with and without removable interior panels (610 clear, 10 existing blocked). The original non-position GLB bytes, materials, embedded atlas, sampler and node metadata were preserved; only the 40 targeted position accessors changed. See [attachment verification](attachment-proof.json). Three independent scoped draft reviews passed the localized repair checks; the matched images are native Blender render evidence, not independent aligned references or final visual approval.

This localized static attachment correction is not a real-world structural assessment. It does not add a runtime controller, authored collision, or animation, and does not complete the whole building, LODs, aligned references, 1,024-instance benchmark or formal building review.
