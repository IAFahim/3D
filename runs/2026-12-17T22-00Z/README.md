# Atchala Porch House

**Draft · not approved.** An original rural Bangladeshi porch house study with a two-tier corrugated roof, timber veranda, and raised plinth. It is a modeled exterior, not a survey or replica.

| File | Use |
| --- | --- |
| [atchala.glb](model/atchala.glb) | Textured model for import into a 3D viewer or engine |
| [atchala.blend](model/atchala.blend) | Editable Blender source with packed palette textures and front/right/top cameras |

The model and Blender source both reopened in Blender 4.3.2: 26 mesh objects, 3,812 triangles and seven separate hinge pivots for the entrance and shutters. On the model, all nine entrance rays are blocked when closed and clear when open. All 390 approach support samples passed, and the 16 tested timber-to-roof seats have no gap larger than 0.61 mm at their sampled centers. The draft GLB declares `axis_gltf: [0, 1, 0]` and signed local `open_degrees` / `closed_degrees` for all seven hinges. Those are game-space values; Blender authors around local Z. Rotating with those signed angles leaves the doors and shutters upright. Moving the door pivot 15 mm inward kept the closed appearance unchanged and reduced the independently measured entrance collisions from 276/413 to 0/413 at quarter-degree spacing. A separate eighth-degree replay found no static contacts across 5,775 states for all seven parts. The model still has no built-in animation clip or game-viewer signoff. These are sampled geometry checks, not a full interaction review.

Not included yet: side-by-side reference and render sets, the three lower-detail levels including the impostor, zoom/orbit GIFs, the 1,024-building benchmark, independent full review, or an optional interior. This branch stays separate from main.

Architectural context: [Banglapedia: Housing](https://en.banglapedia.org/index.php?title=Housing). Textures: [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal), CC0.

## Dec 26 upper roof corrugation correction

**Updated draft · not approved.** Four upper hip-roof surfaces now have parallel downslope corrugations rather than a fanned grid. Ribs are clipped at the existing hip outlines, with their original nominal 12 mm internal amplitude, eave and ridge positions, fascia and palette swatches preserved. The remaining lower four roof surfaces, fitted timber seats, ridge flashing, and seven hinge owners are unchanged; 22 other mesh owners remain exact. This is a localized model correction, not a structural or weatherproofing assessment.

| Before · fanned upper ribs | After · parallel upper ribs |
| --- | --- |
| [![Stock top view](render/upper-roof-before-top.png)](render/upper-roof-before-top.png) | [![Corrected top view](render/upper-roof-after-top.png)](render/upper-roof-after-top.png) |
| [![Stock oblique view](render/upper-roof-before-oblique.png)](render/upper-roof-before-oblique.png) | [![Corrected oblique view](render/upper-roof-after-oblique.png)](render/upper-roof-after-oblique.png) |

The current cold-reopened editable source contains 26 mesh owners and 3,708 triangles (prior draft: 3,812). Crest drift measured between the original matched mid-slope rows was up to 1.593 m; surviving matched upper crests have zero transverse drift after correction. Godot 4.8 imported the actual GLB and passed 32,076 roof-area ray samples per version, including 792 near-hip samples. The original public binary prefix, material/texture data and all protected original GLB owner bytes remain exact; raw stock-to-candidate native re-export also matches all 22 protected owners, including the pre-existing stock-vs-source entrance hinge adjustment. Three independent scoped geometry/native/render reviews passed. See [verification receipt](model/upper-roof-proof.json) and [native coverage fixture](model/upper-roof-probe.gd).

The lower rib geometry and its separately fitted 16 timber seats remain a distinct unfinished step. This does not approve all eight slopes, interior, LODs, reference art, performance, interaction or whole-building review. Previous source and proof remain in [the original draft checkpoint](https://github.com/IAFahim/3D/tree/60b4c82cb51fc9df42219b20f51942f213379073/runs/2026-12-17T22-00Z).

To replay, place [the project file](model/upper-roof-project.godot) as `project.godot` and [the probe](model/upper-roof-probe.gd) as `roof.gd` into a temporary folder. Run Godot 4.8 with `--headless --path <folder> --script roof.gd -- <absolute GLB> <absolute result JSON>` on the prior and current draft GLBs. The test samples only the four upper mesh surfaces.
