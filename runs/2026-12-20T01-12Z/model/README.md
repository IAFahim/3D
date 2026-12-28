# Mirpur Rail-Side Split-Deck House

**Draft · not approved.** Fictional contemporary Dhaka housing with a split-level rear bar, shaded balconies and two roof landings. It does not reproduce a real address or another architect’s plan.

- [Editable Blender source](Mirpur-Rail-Side-Split-Deck.blend)
- [Textured GLB](Mirpur-Rail-Side-Split-Deck.glb)

The original checkpoint cold-reopened in Blender 4.3.2 with 608 parts and 7,296 triangles. Its 30 optional interior elements were individually separable; the current doorway revision has 609 parts, 7,324 triangles and 31 optional pieces; the native file organizes them into a separate collection. The GLB has one embedded PixPal BaseColor atlas, with 11 material roles and nearest sampling. The Blender file also packs the original Attributes and Emission maps; the GLB does not bind them. [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) maps are CC0. The geometry is original; the local architecture and rail context were inspiration only.

A separate Godot fixture exercised the first nine stair treads up and down and the rear landing; no runtime controller or colliders are included in this static draft. The upper return flight, full circulation, interactions, independent aligned reference art, orbit and LOD previews, billboard, 1,024-instance benchmark and review are not complete. This is not a release, or a statement of building-code compliance or game readiness.

## Dec 26 localized balcony-screen attachment repair

**Updated draft · not approved.** The original gap finding is addressed by extending the 40 existing narrow fixed mullions in 20 screen assemblies to seat approximately 1 mm into the exact deck faces. The panel bodies, ventilation/clear seams between supports, all 568 other geometry owners, 30 removable interior pieces, textures and materials are unchanged. The edited Blender source and GLB remain separate editable/downloadable files. [Original checkpoint](https://github.com/IAFahim/3D/tree/fb0491ae0bdc22cc81ef5f3913fc8ab4665cf635/runs/2026-12-20T01-12Z/model) is retained in history.

| Matched original detail | Corrected detail |
| --- | --- |
| [![Original detached supports](../render/attachment-before.png)](../render/attachment-before.png) | [![Corrected fixed supports](../render/attachment-after.png)](../render/attachment-after.png) |

[![Prior attachment-repaired draft render](../render/current-draft.png)](../render/current-draft.png)

Both edited files cold-reopened in Blender 4.3.2 and the GLB was imported independently in a Godot 4.8 static fixture. Both matched native ray sets measured 100 mm lower and 220 mm upper original mullion gaps changing to approximately 1 mm embedded contact (400 rays per set; 0→80 side-contact hits, 40 clear-seam controls unchanged). All 620 paired local capsule query results were identical with and without removable interior panels (610 clear, 10 existing blocked). The original non-position GLB bytes, materials, embedded atlas, sampler and node metadata were preserved; only the 40 targeted position accessors changed. See [attachment verification](attachment-proof.json). Three independent scoped draft reviews passed the localized repair checks; the matched images are native Blender render evidence, not independent aligned references or final visual approval.

This localized static attachment correction is not a real-world structural assessment. It does not add a runtime controller, authored collision, or animation, and does not complete the whole building, LODs, aligned references, 1,024-instance benchmark or formal building review.

## Dec 26 rear level-2 bedroom opening and privacy leaf

**Updated draft · not approved.** The optional rear divider previously blocked a supported approach from the existing rear landing. The revised editable divider has a 0.96 m opening with 2.18 m headroom and a separate 0.90 × 2.14 × 0.04 m privacy leaf, closed by default. Its actual pivot is at (3.05, 7.85, 12.555) in glTF coordinates; −90° around local +Y opens inward. No animation or runtime door controller is included. All 607 other original owners, including the 40 repaired fixed mullions, maintain exact geometry, transforms and metadata. Materials and texture images are unchanged. The previous version remains in [the December 26 attachment checkpoint](https://github.com/IAFahim/3D/tree/f855056c1a97c34cd9e63092bf94aca3f87e84b8/runs/2026-12-20T01-12Z/model).

The current GLB and editable source cold-reopened with 609 meshes and 7,324 triangles. Godot 4.8 imported each actual mesh into a static collision fixture. With a 0.46 m diameter, 1.79 m tall capsule, the stock divider stopped the route after 432 moves; the corrected closed leaf stopped it after 433. The corrected open route and both no-kit controls completed 986 forward-and-return movements each, without lateral contacts or lost floor support; maximum horizontal tracking error was under 0.189 mm. Native static shape queries at 361 angular samples of the leaf found no intersections with the full kit. See [native route and geometry receipt](bedroom-proof.json) and [reproducible Godot probe](bedroom-route.gd).

This is a bounded rear-landing-to-bedroom route, not the full stair journey, a continuous swept-volume proof, occupant-aware door animation, or the required LOD, native mobile performance and full-building review. Three independent scoped geometry/native reviews passed without P1/P2 findings. Controlled Blender renders demonstrate the authored geometry only, not aligned independent art references.

| Original blocked divider | Corrected open doorway |
| --- | --- |
| [![Original blocked divider](../render/bedroom-before.png)](../render/bedroom-before.png) | [![Corrected open doorway](../render/bedroom-open.png)](../render/bedroom-open.png) |

To replay the scoped native probe, place [the Godot project configuration](bedroom-project.godot) as `project.godot` and [the script](bedroom-route.gd) as `route.gd` into a temporary project folder. Run Godot 4.8 headless with `--path <project> --script route.gd --fixed-fps 120 -- <absolute GLB> <absolute optional-owner JSON> <mode> <arm> <absolute result JSON>`. For the current GLB use [candidate optional owners](bedroom-candidate-optional.json), arm `candidate`, and modes `open`, `closed`, or `no-kit`. For the prior commit use [stock optional owners](bedroom-stock-optional.json), arm `stock`, and modes `closed` or `no-kit`. This is a fixture, not a packaged gameplay controller.

[![Corrected leaf in closed position](../render/bedroom-closed.png)](../render/bedroom-closed.png)

The matched stock, open and closed interior renders use a temporary controlled Blender camera and lighting; no preview lights or cameras were saved into the editable source.

[![Open leaf from inside the bedroom](../render/bedroom-open-reverse.png)](../render/bedroom-open-reverse.png)

[![Current full Mirpur draft render](../render/bedroom-current-full.png)](../render/bedroom-current-full.png)

## Native return-flight fixture (core GLB, fixed scripted steps)

The exact current GLB is unchanged (Git blob `77e02655dc05ce4e2b9d7f2e707b9870e079241a`; SHA-256 `d62aa056f3fefded7b13253b33c3fc69ee938da0992aee3eb584bd4119d72a1f`). Godot 4.8 imported all 609 mesh owners as triangle colliders. The 0.46 m × 1.79 m capsule completed the rear landing to front landing and back, including all nine 170 mm return-flight treads in each direction: 709 native movement calls and 21/21 exact waypoint support checks. Flat horizontal motion blocked at tread 298, and omitting only tread 314 blocked its expected support waypoint. The original center-target controller was obstructed by the next riser; adjusted targets near the rear edge and a horizontal floor-contact check permit the calibrated route without changing geometry. See [full](return-full.log), [flat](return-flat.log), [missing tread](return-missing.log), [attempt one](return-attempt1.log) and [attempt two](return-attempt2.log). Three independent scoped reviews found no P1/P2 findings.

To replay, copy [the project configuration](return-project.godot) as `project.godot`, [the script](return-flight.gd) as `controller.gd` and the exact GLB as `mirpur.glb` in a temporary Godot project. Import headlessly with `godot --headless --editor --path <project> --import --quit`; then use `godot --headless --path <project> --script controller.gd -- full` (or `flat` or `missing`). The test uses explicit step-up, horizontal subdivisions and settling, not a general automatic stair motor. It verifies waypoint support, not support throughout every substep, optional kit, the remaining floors, animation, performance or whole-building approval.


## Native level roof threshold crossings

[Verified Godot fixture, six native logs and scope](roof-threshold/roof-threshold-results.md): four 6 m centerline round trips on the two upper roof level transitions, with/without optional colliders. 2,400 horizontal sweeps, 2,404 support checks and both omitted-deck center-support negatives; three independent scoped reviews. The original textured model and editable source are unchanged. This does not establish full stair access to either roof or whole-building approval.


### Lower front stair shade-fin attachment
Three existing fin lower ends now reach the original landing with a 1 mm modeled embed (0→27 native sampled contacts). All 9 paired native route/control logs and four 2,405-position standing masks match exactly. Three scoped reviewers passed. [Matched full and isolated renders, native proof and reproducible sources](../shade-fin-repair/README.md). [Current draft overview](../render/current-draft.png). The coincident lobby floor artifact and upper attachment gaps are unchanged. Draft, not approved; no structural or whole-building claim.


### Lobby landing coplanar surface correction
The intended beige front landing is now visible instead of the original overlapping black surface. Only lobby support owner 283 is recessed around unchanged landing 288. All 608 other objects, the combined outer geometry, original palette/BIN prefix and prior fin/route/standing masks are protected. Native duplicate rays 117→0 top and 52→0 rear, four additional core/kit 3.6 m roundtrips pass. Three independent scoped reviewers passed. [Actual matched render, geometry and native evidence](../lobby-recess-repair/README.md). [Current overview](../render/current-draft.png). Separate owner000 seam still unchanged. Draft, not approved.


### Remaining street-deck/lobby surface notch
Closed notch in street deck owner000 removes the targeted remaining duplicate surface against the lobby while preserving both prior recess and fin repairs. Actual native 36→0 duplicate top hits, four new 2.8 m crossings passed, previous nine route logs exact and historical lobby route passed using the original importer. [Matched full and isolated details, source and proof](../street-deck-notch-repair/README.md). Three independent scoped reviewers passed. The unrelated black patch remains outside this repair. Draft, not approved.
