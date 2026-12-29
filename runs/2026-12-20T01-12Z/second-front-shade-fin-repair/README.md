# Mirpur second front stair shade fin bases — scoped repair, draft not approved

The next front stair level had three detached fixed shade fins, owners 342–344. The lower gap was 220 mm. Their bottom four welded vertices were extended to Z 3.239 m in Blender, seating them 1 mm into landing 341. The original 430 mm upper clearance is intentionally left unchanged. This is a lower attachment correction, not structural certification or a whole-building approval.

## Actual matched verification
- Blender 4.3.2: 609 owners; 606 unchanged, 12 intended vertex positions changed across 3 fins; topology, UV, material assignment, transforms, 11 material graphs and 3 packed images preserved. Candidate and cold-reopened fingerprints identical. Selected reopened GLB contains exactly the same oriented position/normal/UV triangles as the corrected full GLB. Optional Draco library unavailable but uncompressed export succeeded.
- GLB: 36 intended float position lanes, 108 changed BIN bytes, 3 corresponding POSITION bounds only, all other actual metadata and bytes exact.
- Godot 4.8: actual editor-imported stock strict contact fixture failed 0/27 as intended; corrected 27/27. Both arms 54 landing planes, 54 fin ends, 108 owner-removal controls, two 2,405-position standing masks with identical 508 blocked and identical SHA.
- Prior regression replay: 16 matched original/candidate logs byte-identical, 4,389 positive prior moves per arm, roof omitted-deck and flat/missing-tread negatives unchanged. Earlier obsolete pre-recess fixture was not treated as candidate failure; the published post-recess version was tested on both.
- Actual matched CPU Cycles full/detail/isolated renders use identical camera, seed, samples, visibility and settings for each pair. Three independent scoped reviews passed the exact corrected files, visually grounded bases, source correspondence and complete native controls.

## Before / after
| Original | Corrected |
|---|---|
| ![Original second fin bases](original-fin-detail.png) | ![Corrected bases](candidate-fin-detail.png) |
| ![Original isolated](original-fin-isolated.png) | ![Corrected isolated](candidate-fin-isolated.png) |
| ![Original overview](original-overview.png) | ![Corrected overview](candidate-overview.png) |

[Exact source and artifact manifest](manifest.json) · [Prior log equivalence](prior-equivalence.json) · [Native stock red](native/stock-red.log) · [Native candidate green](native/candidate-green.log).

Existing original publication b42a58cef5ee863eef6e0e14350d1060069e3341 and corrected-camera branch history retained. No new model, authoring feature, dynamic controller, benchmark or whole-building approval is claimed.
