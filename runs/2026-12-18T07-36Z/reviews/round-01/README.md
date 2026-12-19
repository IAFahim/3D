# Sonali One-Room Learning School · round 1/5

**Needs work. Three independent reviews. Not approved.** The [input manifest](manifest.json) records the sealed inputs. This checkpoint includes exact portable models and previews; editable authoring and raw receipts are not in this checkpoint.

[Meshes](model) · [Collision](collision) · [Billboard](card) (automatic switching disabled) · [Orbit](previews/Sonali-School-360-Orbit.gif) · [LOD zoom](previews/Sonali-Near-Far-Near-LOD-Verified.gif) · [Original transparent references](../../model)

| Reviewer | Verdict and findings |
| --- | --- |
| 1 | Needs work. Missing sash divisions and front shading fidelity, empty classroom, incomplete matched references and portable runtime selector. |
| 2 | Needs work. Roof-post punctures up to 24.5 mm in sampled locations; missing sash divisions and occupied teaching space. Update collision bindings and show the actual runtime. |
| 3 | Needs work. Denser samples found 27.24 mm post punctures. All four corners have duplicate coplanar faces in every LOD; dark strips appear in the right view. Outer approach support and runtime switching are incomplete. |

The 1,024-building benchmark passed after load at 1080p on Mesa llvmpipe (334 ms automatic LOD2, 427 ms forced LOD0; 30/30 frames each under one second). This does not establish a startup or target-device pass. Independent checks passed 22,488 moving-part angles and 36 detach/reset cases; registered silhouettes were within 100 mm.

Next: fit post tops to the roof underside, resolve all four wall joins, restore sash divisions on the moving leaves, and verify the classroom, approach and runtime before approval.
