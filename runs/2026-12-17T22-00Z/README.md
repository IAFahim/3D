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

**Updated draft · not approved.** Four upper hip-roof surfaces now have parallel downslope corrugations rather than a fanned grid. Ribs are clipped at the existing hip outlines, with their original nominal 12 mm internal amplitude, eave and ridge positions, fascia and palette swatches preserved. At this intermediate checkpoint, the remaining lower four roof surfaces, fitted timber seats, ridge flashing, and seven hinge owners were unchanged; 22 other mesh owners remained exact. The complete roof correction below supersedes this intermediate model. This is a localized model correction, not a structural or weatherproofing assessment.

| Before · fanned upper ribs | After · parallel upper ribs |
| --- | --- |
| [![Stock top view](render/upper-roof-before-top.png)](render/upper-roof-before-top.png) | [![Corrected top view](render/upper-roof-after-top.png)](render/upper-roof-after-top.png) |
| [![Stock oblique view](render/upper-roof-before-oblique.png)](render/upper-roof-before-oblique.png) | [![Corrected oblique view](render/upper-roof-after-oblique.png)](render/upper-roof-after-oblique.png) |

The upper-only checkpoint cold-reopened with 26 mesh owners and 3,708 triangles (prior draft: 3,812). Crest drift measured between the original matched mid-slope rows was up to 1.593 m; surviving matched upper crests have zero transverse drift after correction. Godot 4.8 imported the actual GLB and passed 32,076 roof-area ray samples per version, including 792 near-hip samples. The original public binary prefix, material/texture data and all protected original GLB owner bytes remain exact; raw stock-to-candidate native re-export also matches all 22 protected owners, including the pre-existing stock-vs-source entrance hinge adjustment. Three independent scoped geometry/native/render reviews passed. See [verification receipt](model/upper-roof-proof.json) and [native coverage fixture](model/upper-roof-probe.gd).

The lower rib geometry and its separately fitted 16 timber seats were the next step, now verified below. This does not approve all eight slopes, interior, LODs, reference art, performance, interaction or whole-building review. Previous source and proof remain in [the original draft checkpoint](https://github.com/IAFahim/3D/tree/60b4c82cb51fc9df42219b20f51942f213379073/runs/2026-12-17T22-00Z).

To replay, place [the project file](model/upper-roof-project.godot) as `project.godot` and [the probe](model/upper-roof-probe.gd) as `roof.gd` into a temporary folder. Run Godot 4.8 with `--headless --path <folder> --script roof.gd -- <absolute GLB> <absolute result JSON>` on the prior and current draft GLBs. The test samples only the four upper mesh surfaces.

## Dec 26 complete localized roof and existing timber-seat refit

**Updated draft · not approved.** All eight upper and lower roof surfaces now use fixed parallel corrugation strips clipped at the existing hip outlines, preserving the ridge, eave, 75 mm fascia, original palette and nominal ±12 mm internal profile. The source and GLB reopen with 26 mesh owners and 3,816 triangles (original 3,812). The 16 existing 40 × 40 mm timber seat footprints and all 64 bottom corners are unchanged; only their conformal top and corresponding upper side edges were fitted to the corrected lower roof, with the original nominal 0.6 mm modeled separation. Seventeen unrelated geometry owners, including all seven hinges, roof flashing, ramp and timber, remain exact; the previous upper four verified meshes remain byte-exact.

| Original fanned roof | Final parallel roof |
| --- | --- |
| [![Stock top view](render/upper-roof-before-top.png)](render/upper-roof-before-top.png) | [![Final top view](render/full-roof-after-top.png)](render/full-roof-after-top.png) |
| [![Stock oblique view](render/upper-roof-before-oblique.png)](render/upper-roof-before-oblique.png) | [![Final oblique view](render/full-roof-after-oblique.png)](render/full-roof-after-oblique.png) |

### Actual native verification

- Matched upper crest transverse drift of up to 1.593 m and lower drift of up to 1.209 m reduced to zero for surviving matched mid-slope crest rows; ribs terminate at the hip rather than fan toward the ridge.
- All 64,152 sampled roof rays per variant passed in actual Godot 4.8 imports, including 1,584 near-hip rays.
- The corrected lower roof with the old unchanged seat tops failed the intended native control: only 2/1,936 sampled gaps were positive and under 1 mm, with both penetration and separation. The final existing seat refit passes all 1,936/1,936 native seat-to-roof gap samples, 0.534–0.673 mm. The original model passed 1,920/1,936 under that same native band.
- The first refit introduced two native bottom-hit failures despite matching Blender geometry. Removing redundant centroid subdivisions of small clipped triangular patches resolved both in the same unchanged native ray configuration. All 1,936 final Blender geometry samples also lie at 0.5994–0.6004 mm gap. Godot's looser positive <1 mm numerical gate is not the tighter Blender tolerance.
- Seventeen protected public/native owner records, all original node metadata and the original GLB binary prefix/material/texture data remain exact. Three independent scoped geometry/native/render reviewers found no P1/P2 issue.

[Full correction receipt](model/full-roof-proof.json) · [Native coverage and seat-gap fixture](model/full-roof-probe.gd) · [Intermediate upper-roof checkpoint](https://github.com/IAFahim/3D/tree/562f9924a75ac0deaf716a8d3756a4de5d7bfffe/runs/2026-12-17T22-00Z)

To replay the final native fixture, place [the project file](model/full-roof-project.godot) as `project.godot` and the probe as `roof.gd` in a temporary project folder. Run Godot 4.8 headless with `--path <folder> --script roof.gd -- <absolute GLB> <absolute result JSON> <stock|red|final>`. The original and current public GLBs correspond to stock and final; the red condition was the private corrected roof with old seats. The final mode enforces the native seat gap gate.

These are modeled geometry, collision-ray and matched preview render results, not real-world safety, load, weatherproofing, full circulation, dynamic interactions, art-reference, LOD, performance or whole-building approval. No new structural support was added. The dated run remains separate from main.

## Native fixed-angle entrance fixture

Using the exact current textured GLB, Godot 4.8 imported all 26 mesh owners and used their actual triangle collision shapes, including the separate entrance leaf. A 0.46 m × 1.79 m CharacterBody3D capsule used the same continuous 120 Hz motor on three straight doorway lanes for each fixed hinge angle. The fully open −103° state passed 3/3 round trips; closed 0° and partially open −45° controls all made first contact with the actual entrance leaf before reaching the entry target (6/6). All 2,114 per-tick floor-support rays hit the intended deck and the maximum open-state foot-height error was 2.214 mm. No mid-route teleport or model change was used.

[Controller fixture](native-fixed-door/controller.gd) · [Exact nine-run receipt](native-fixed-door/receipt.json) · [Project settings](native-fixed-door/project.godot). Three independent scoped reviews passed. The negative controls stop at first leaf contact; sustained blocking against continued steering, moving hinge/collider behavior, closing-on-occupant, other shutters, Unity and whole-building approval remain unverified. The GLB has no embedded animation clip. **Draft · not approved.**

## Native occupied entrance closing fixture

The exact textured GLB is unchanged. The entrance leaf forms four rectangular solids, recovered directly from its 48 source triangles; the fixture uses four matching convex colliders on a native Godot 4.8 AnimatableBody3D and checks the actual PhysicsServer transform against the visible leaf after every accepted pose. The unobstructed outside-player test completed 824 quarter-degree open/close poses. With the same 0.46 × 1.79 m capsule initially inside the fully open leaf's closing path, the native next-angle overlap query blocked −70.75°, holding the door at −71° for 30 physics ticks. The player then moved left via 99 native movement steps without repositioning; the door resumed and closed at 0°, with 413 accepted-pose checks, 130 support checks, and zero pose discrepancy. The deliberately unguarded negative applied the rejected angle and detected actual capsule overlap; the stale-collider negative moved only the visible leaf and detected server-transform disagreement. Three independent scoped reviews passed.

[Native receipt](native-moving-door/receipt.json) · [Controller](native-moving-door/controller.gd) · [Exact leaf part derivation](native-moving-door/derive-parts.py). To replay, copy the unchanged GLB as `atchala.glb`, controller as `door.gd`, the [four exact convex point sets](native-moving-door/doorparts.json) and [project settings](native-moving-door/project.godot) into a temporary Godot project; import headlessly, then `godot --headless --path <project> --fixed-fps 120 --script door.gd -- occupied` (other modes `empty`, `unguarded`, `stale`). This is discrete 0.25° endpoint checking against one capsule with occupied closing initially fully open, not continuous swept-volume collision detection, clearance against every static object, an embedded animation, a production gameplay motor or whole-building approval. **Draft · not approved.**

## Native shutter fixed-pose isolation

Exact unchanged exterior GLB SHA-256 `6fb29d8c55fe9ad4f299caa8facc95303d44355510198793a3880b9148dda71c`, 26 mesh owners, six original independently pivoted shutter leaves. Godot 4.8 imported two complete scenes separated 20 m with native per-mesh triangle collision bodies. 29 fixed states (one baseline, individual shutter open/reset and all-six open/reset on each instance), each sampling three heights per leaf; **1,044 actual rays**: 972 expected owner hits, 72 clear rays; all 936 post-baseline hit positions exactly unchanged. The wrong-shutter and deliberately stale-collider controls retained the selected leaf hit and were detected; both negatives isolated one selected leaf. Three independent scoped reviews passed. [Actual logs](native-shutter-isolation/results.txt), [controller](native-shutter-isolation/controller.gd), [project](native-shutter-isolation/project.godot). Copy the unchanged exterior GLB as `atchala.glb`, script as `controller.gd`, config as `project.godot` in a temporary project; import in Godot 4.8 headless, then run `godot --headless --path <project> --script controller.gd -- full`, plus `stale` and `wrong` modes. Fixed 0/±103° poses and sampled ray isolation only; no continuous swept motion, animation, room access, artistic or whole-building approval.
