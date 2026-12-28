# Aftabnagar apartment-door hinge attachment repair (draft)
Scope: the six already modeled fixed steel hinges on the three rain-lane apartment doors. This is an attachment correction, not a structural, building-wide or shipped collision approval.

## Change and evidence
- The original six hinge meshes ended at Z=2.611000061 m; the matching masonry jamb begins at Z=2.619999886 m. Actual source geometry and triangle intersections established a 9.0 mm detached gap.
- Extended the existing fixed hinge face to Z=2.625 m, overlapping the jamb by 5.0 mm. The opposite face, leaf, handle, pivot, material, UV, textures, other mesh owners and all existing animation keys remain unchanged.
- All 24 source vertices (4 on each intended hinge) changed on exactly one axis; the other 1,411 mesh records and all 1,427 object records, six actions, 22 audited material records and four original packed texture references are protected. The matching exterior GLB has 1,341 original nodes and 1,335 meshes; only six position accessor bounds and the six intended sets of Z coordinates changed. Reopened source export matches the affected GLB triangle/position/normal/UV tuples exactly.
- Godot 4.8 headless native triangle colliders imported the full 1,335-mesh exterior in both arms. 54 contact samples, 162 physics rays, and 108 removed-hinge negative rays passed per arm: original gap 9.0001 mm, corrected overlap 5.0001 mm. This is a bounded native contact fixture, not shipped collision or a full traversal/movement replay.
- Independent reviewers recomputed triangle contact, negative controls, original/repaired geometry and local opening separation. The continuous ideal-box analytical leaf margin is only about 0.076 mm; the existing contact/animation tracks were not modified. This is not a guarantee of physical clearance, structural integrity, or a continuous native swept-collider result.
- Three independent scoped reviewers passed the final exact Blender + GLB identity, including the original relative packed texture paths. The optional apartment/interior kit remains unchanged.
- Matched close-up Cycles CPU renders (400×300, 16 samples, identical camera/light/seed) show existing steel hinge and wall junction. The final-source after-render has identical pixels to the pre-path-correction render, verifying the path fix did not change rendered geometry or material. This is a detail comparison, not a new full-building render or a frame-time benchmark.

## Exact artifacts
- Base draft: e3044405966a583b06c1a4b8393ab45a99b7d419
- Final Blender SHA-256: 410e1c0bd75591bcfbed43a846c092385eb0c3b19e0b58b9aa64e5755a6da9a0
- Final exterior GLB SHA-256: 75a289105ddfb6fbaa240651f2deff9eb403b0ead7407be6d0602ad5bd1ffdc7
- Reopened selected source hinge export SHA-256: d66e55227f4260b88d54a8a56e4804b6d14f640e3fe44dce0de8d877e9e0ad5d

Draft, not approved. The original full visual/interaction/LOD/benchmark/review gates remain open.
