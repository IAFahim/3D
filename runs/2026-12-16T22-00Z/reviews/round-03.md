# Round 3 — changes required

Three independent reviewers verified the same candidate. The new recessed pulls and separated roof framing pass, but the fixed hinge geometry still fails. No approval and no merge.

Candidate manifest SHA-256: `6ed3d6bc4e5388826f22c6d892f6cb6c07b284ca69768df4e8865f34ee7abc38` (75 files). LOD0 SHA-256: `a198f9f11b5b87d00c015b980f50defd21804c707e424e66ac268525f98272d5`.

## Independent findings
- **A:** All 12 fixed ears lie inside the wooden jambs. At six sampled heights on both sides, rays hit wood and metal at the same plane, |x| = 0.704999983 m. Recess the timber or put the bearing into free space, couple it to the actual pivot, and verify the assembled leaf sweep. The new 29 mm inside pulls, overhead framing separation, open/closed contacts and cross-sections passed.
- **B:** The fixed ears lie within jamb x = .705–.790 m and z = 2.560–2.767 m, with coplanar exposed patches. The leaf tabs stop flush, with a vertical gap and no connecting pin. Model the complete working attachment, not isolated sample faces. Remove or fix the unused `Mesh.ribbon` helper, which references undefined `edge_ink`.
- **C:** Confirmed all 24 inner iron triangles coincide with the outer timber plane. At (0, .748, 2.681), casts in either X direction hit iron and timber at the same distance. The current isolated-mate probe cannot detect that. Verify real fixed bearings, leaf sweep, and grip access against the whole frame. The new pulls have 29 mm recesses and 19 mm grip clearance; roof framing clears by 10 and 29 mm. Shutter contrast is improved, but still flatter than the fixed target.

## Cross-check
The three orthographic pairs retain the raw reference targets; visible silhouette overlap is 97.88% front, 98.78% right and 99.52% top. The remaining front stair-width ambiguity is disclosed; its overhead reference agrees with the model. The 48-frame loop, supplied atlas, three mesh LODs, collision proxy and 33 far views verified. The reviewers audited actual recorded render and readback evidence, not a rerun: all 42 measured 1920×1080 frames showed 1,024 buildings in the overhead 32×32 grid and met 1.000 s. Worst forced LOD0 595.175 ms, automatic 100.493 ms.
