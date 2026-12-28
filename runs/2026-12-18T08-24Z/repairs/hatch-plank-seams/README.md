# Barguna hatch plank marks: scoped draft correction

**Draft, not approved.** This separate LOD0 candidate follows the prior [right-gable batten correction](https://github.com/IAFahim/3D/tree/cd7614aec02089bce822742ab7b4ddd95f058ec0/runs/2026-12-18T08-24Z/repairs/right-gable-batten). The historical [round-1 checkpoint](https://github.com/IAFahim/3D/tree/8c1c737deaad606e14ba35f006f379c14670dd90/runs/2026-12-18T08-24Z) and its Needs work review are unchanged.

Three thin decorative plank seam marks were added as one identity-local visual child of the existing independent H1 hatch. The 12 new vertices and six triangles form three 8 mm wide marks, placed 0.5 mm forward of the original leaf face, using the existing dark palette. All 19 previous GLB owners and the 91,764-byte binary prefix are exact; only the hatch's child reference is appended, with 420 additional payload bytes. The editable source retains all 22 previous Blender objects, three material graphs, five packed-image descriptors and the existing hatch pivot and metadata. Reopened selected export is byte-identical. The already repaired right-gable batten is unchanged.

## Matched actual renders

Same locked 724 × 724 RGBA cameras, CPU Cycles 32 samples, seed 9027, two threads. The exact prior public batten render files are the before views; the candidate renders are below. No private reference image is included.

- [Front before](https://github.com/IAFahim/3D/blob/cd7614aec02089bce822742ab7b4ddd95f058ec0/runs/2026-12-18T08-24Z/repairs/right-gable-batten/front-after.png) · [Front after](front-after.png)
- [Right before](https://github.com/IAFahim/3D/blob/cd7614aec02089bce822742ab7b4ddd95f058ec0/runs/2026-12-18T08-24Z/repairs/right-gable-batten/right-after.png) · [Right after](right-after.png)
- [Top before](https://github.com/IAFahim/3D/blob/cd7614aec02089bce822742ab7b4ddd95f058ec0/runs/2026-12-18T08-24Z/repairs/right-gable-batten/top-after.png) · [Top after](top-after.png)

Front: seam column minima 322/351/380, with center luma 85.33/85.36/85.27 before and 47.77/45.62/49.14 after. All 609 RGB differences exceeding eight are within x322–380, y357–467. Front and top alpha exact; right decoded RGBA exact; top has one RGB pixel difference of at most two. See [visual comparison](visual-check.log).

## Scoped native evidence

Actual Godot 4.8 direct GLTFDocument imports at 0°, −45°, −90°: prior leaf/proxy poses agree; new child's world pose matches the leaf with zero deviation and no child physics nodes. Per arm, 27 visual center, 54 adjacent, three handle and 84 existing proxy rays; candidate also has 27 visual omission checks restoring the prior face. The temporary visual diagnostic body is removed; the authored child is non-colliding. A detach/reset check passes at the closed position. Previous batten center, adjacent, roof, floor and omission results are unchanged. See [base native](hatch-base.log), [candidate native](hatch-candidate.log), [base batten regression](batten-base.log), and [candidate batten regression](batten-candidate.log).

Reproduce in a temporary Godot project: copy the exact [prior batten GLB](https://github.com/IAFahim/3D/blob/cd7614aec02089bce822742ab7b4ddd95f058ec0/runs/2026-12-18T08-24Z/repairs/right-gable-batten/Exterior.glb) as `base.glb`, this folder's `Exterior.glb` as `candidate.glb`, and the original [round-1 collision GLB](https://github.com/IAFahim/3D/blob/8c1c737deaad606e14ba35f006f379c14670dd90/runs/2026-12-18T08-24Z/reviews/round-01/collision/Barguna-Collision.glb) as `collision-proxy.glb`, alongside the supplied Godot fixture files. The proxy is unmodified and not duplicated here.

These are visual plank marks, **not** physical grooves, hinge hardware, weatherproofing, new collision geometry, structural findings, a new complete review round, or approval of the building. Broader quality and remaining LODs are still Needs work.
