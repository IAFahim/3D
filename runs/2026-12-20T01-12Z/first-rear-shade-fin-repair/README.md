# Mirpur first rear stair shade fin bases — scoped repair, draft not approved

Three existing fixed rear shade fins (guide parts 293–295) floated 220 mm above their own landing 292. Extend the four welded lower vertices of each fin to Z 1.709 m in the Blender source, seating the bases 1 mm into that landing. No new geometry owners, textures or materials. The original 430 mm upper clearance stays unchanged: this is a lower visual attachment repair, not structural certification.

## Actual matched verification
- Blender 4.3.2: 609 owners; 606 unchanged; exactly 12 intended source vertex positions changed. Topology, UVs, materials, transforms, 11 materials and 3 packed maps preserved. Cold-reopened source fingerprint matches the candidate; selected export contains the exact 36 oriented position/normal/UV triangles of the corrected full GLB.
- GLB: actual 7,396 triangles in both versions (the earlier index count was historical), 36 lower position lanes, exactly 108 changed BIN bytes and 3 accessor bounds. The 31 optional pieces and all protected metadata remain unchanged.
- Godot 4.8 clean editor imports and actual strict test: stock exits 10 at 0/27 lower contacts; corrected exits 0 at 27/27. 54 landing planes, 54 fin ends, 108 owner-removal controls per arm; upper clearance unchanged. Core and kit standing masks each test 2,405 positions, with 1,227 blocked and identical SHA on both arms. No engine errors in the clean reports.
- 17 actual previous native regression logs match original, candidate and the published historical receipts byte-for-byte; 4,389 prior positive moves per arm, existing negative controls and earlier front fin proofs preserved. Calibrated local fixtures, not a general movement controller.
- Actual matched CPU Cycles detail, isolated, upper and overview renders use identical cameras/settings per pair. All three independent scoped reviewers inspected all eight images and the exact candidate; two independently reopened/exported and ran clean native red/green. Unanimous scoped PASS; whole-building review remains HOLD.

## Before / after
| Original | Corrected |
|---|---|
| ![Original rear fin bases](original-fin-detail.png) | ![Corrected rear fin bases](candidate-fin-detail.png) |
| ![Original isolated](original-fin-isolated.png) | ![Corrected isolated](candidate-fin-isolated.png) |
| ![Original upper clearance](original-fin-upper.png) | ![Corrected upper clearance](candidate-fin-upper.png) |
| ![Original overview](original-overview.png) | ![Corrected overview](candidate-overview.png) |

[Exact artifact manifest](manifest.json) · [Prior log equivalence](prior-equivalence.json) · [Clean native stock red](native/stock-red.log) · [Clean native candidate green](native/candidate-green.log) · [Independent scoped reviews](reviews.json).

Reproduction: copy the two exact predecessor model files from commit `3488186f6f62630c83c7c560bb0d0d06ff9d90b9` as `original.blend` and `original.glb` beside `edit.py`. Open original with Blender, run `edit.py`, reopen the saved candidate with `-- --reopen`, then run `patch-glb.py` to compare the actual selected export. Copy the two GLBs into `native/` with their original/candidate names and use clean writable Godot cache/data directories. Import with `godot --headless --path native --editor --import --quit`, then run `--script rear-fin-contact.gd -- <original|candidate> require-contact` from that project. Earlier regression fixtures live in the predecessor repair directory; the preserved logs are included here.

Original fictional owner geometry and existing CC0 palette; no new external assets. Existing dated run history, prior repairs and source kept. Not approval of independent aligned orthographic reference set, whole-building circulation/interaction, LOD/billboards, mobile 1,024-instance benchmark or structural certification.
