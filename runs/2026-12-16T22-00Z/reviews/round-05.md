# Round 5 — approved (3/3 independent reviews)

Three independent reviewers inspected the same sealed candidate and found no actionable defects. This is the final round. Assets remain on this dated branch; approval does not merge it.

- Candidate archive SHA-256: `90e7b858bb2b3ff66257ffdd45a7966e7ed912c1bcafe5ade8dfe845cc6f813b`. All 81 manifest entries verified by all three reviewers. Inner manifest: `377aff9139cac4720e42892169c3d1557d2c4c8965f33fb364363ea4d0d12d01`.
- Reviewer A: **Pass.** Independent scans found zero same-facing positive-area coplanar overlaps across the three visual LODs and collider. All twelve hinge rays hit one surface. Verified entrance, door clearance, ventilation, roof drainage, matched transparent views, PixPal maps, 48-frame orbit and 33 impostors.
- Reviewer B: **Pass.** Independent scan evaluated 173,897 spatial triangle pairs and found no such overlap. At 181 sampled door angles the minimum center clearance was 2.22 mm. Independently projected the model and confirmed agreement within one pixel. Checked three 170 mm rises, veranda headroom, roof slopes, texture channels, orbit seam, and LOD transitions.
- Reviewer C: **Pass.** Independently verified the four meshes, normal/UV mapping, twelve unique hinge strikes at recorded depths, and the 1.08 m clear entrance path. Confirmed transparent views, orbit, cross-ventilation, drainage and the full impostor set.
- Front, right and top silhouette IoU: 97.88%, 98.61% and 99.52%, respectively. Material grain is simplified relative to the generated reference.
- At 1080p from overhead, both saved views showed all 1,024 buildings on the 32 × 32 grid. Exact model hashes match the benchmark inputs. All 42 recorded frames, including synchronous readback, passed the one-second target: worst full-detail **879.99 ms**, automatic LOD **121.89 ms**. Reviewers audited the recorded benchmark and saved outputs, not a fresh timing run. This result applies to the recorded test setup, not every machine.
