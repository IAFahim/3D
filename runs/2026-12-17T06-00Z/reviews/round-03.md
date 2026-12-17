# Barind Courtyard House · round 3 of 5

**In review · 2/3 accepted.** The candidate did not pass unanimously. Its next revision needs a fresh review. [Pinned brief](https://github.com/IAFahim/3D/blob/d11584ebf210e3d67bb0a0cd2fbf3972539ea9b7/README.md) · [Previous round](round-02.md) · [Public checksums](../SHA256SUMS).

| Independent critic | Verdict | Findings |
| --- | --- | --- |
| A | Changes required | The new exposed brown lintel bars extend 80 mm past each side of the openings. The reference shows uninterrupted ochre plaster over the louver, particularly at x228–283, y340–344. Recess or plaster the bearing element without losing support. Raised door stiles also read too flat from the front: green-channel contrast about 6 versus 30 in the target. Refine the bevel and palette. Geometry, collision, clearance and the performance checks passed. |
| B | Pass | Reproduced the calibrated targets from the original atlas. Silhouette agreement was 99.39% front, 98.24% right and 99.34% overhead. Reopened the editable scene and all six GLBs, checked the complete orbit, three switch proofs, 33 billboard views and motion across 103 samples. No actionable issue found in this review. |
| C | Pass | Reproduced the six GLBs, matched the three entry steps and side cheek beam, and checked clearance at 103 poses, 361-step door sweeps, stair contact, bearing, drainage, louvers, UVs, windings and transitions. No actionable issue found in this review. |

## Retest

The revised entrance agreed between editable source and visuals within 0.00001454° and 0.000312 mm, with a maximum 4.246 mm proxy-width discrepancy. The full opening measured 831.61 mm. The three visual levels have 10,118, 1,532 and 788 triangles, each with one material. This assessment is for a game asset, not structural certification.

Each critic reran the pinned LP6 benchmark with 1,024 buildings visible in the 32 × 32 overhead view. All 84 frames per reviewer were below one second, and the four readback images matched exactly. The maximum forced-detail times were:

| Critic | Repeated | Mixed |
| --- | ---: | ---: |
| A | 770.05 ms | 617.46 ms |
| B | 639.873 ms | 723.031 ms |
| C | 764.59 ms | 575.96 ms |

The reference match is still under review. These results cover the pinned offline transition proofs, not the new runtime zoom GIF required for future briefs.

## Reviewed candidate and public packaging

- Sealed manifest SHA-256: `99c32f0a1d2901e62921143c6f804bb8eab36599d2c431cd5cfe7006b025f3ec`.
- Sealed archive including the three shared texture inputs: `0294123200df954ab0825dfacd1e60a75a0e26c3a4f6e0e4152f5142f04f7ee3`.
- Public manifest SHA-256: `7cb08e385e75d4d47bed7b388028e01d38cfdfc8808d26f57b47d35fbdebbd96`.

The public copy omits one generated Python bytecode cache (`source/__pycache__/audit.cpython-313.pyc`). Only the local File metadata field was removed from `benchmark/edit-proof.png` and `render/cutaway.png`; decoded pixels matched byte-for-byte. In `model/Barind.blend`, only the saved file-dialog directory was made project-relative before lossless recompression. The decompressed documents match apart from that 11-byte field. Blender 4.3.2 reopened both; the fingerprint of the mesh geometry, UVs, objects, transforms across all frames, image metadata and action ranges matched (`139fa5844e60decf9ea6f0b9789965a3cd4226c2a6c17e782d3e108e4229235a`). The checksums reflect these packaging changes. All other candidate files, including every GLB, are unchanged.

The source digest in the retained `benchmark/entry-parity.json` and `benchmark/clearance.json` records is the original reviewed Blender file (`57643a6fae3e4f51ebc9abf1b162f9f976228397aadbec47c560ebbb84003c9d`), not the path-normalized public copy (`45d0db7c5fbee51f28255dddb8cd57eaab599a76d565a4ac091faae2da3f80cf`).
