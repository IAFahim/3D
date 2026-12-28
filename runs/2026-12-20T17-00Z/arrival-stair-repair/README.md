# Ullahpara arrival stair side repair — scoped draft correction

Unchanged optional interior SHA-256 `05c17a86e3ba78eae2c04df3a91a93b829ee54bc803e4e532338bcdf622c9cb9`. Before exterior `0c0dc660865ef761e4f6472b377c018ff4785043ee592ca951aef74ddc5dafcb` and editable source `a3ddee204ecd8bdd5ae149c6b986948e03c0389c57967ed80041cf88495dbc8f`; after exterior `3249536f47c546b02ab3c8a21e1025c9f3a515bf819646a9f032abb375fbb8d3` and source `12cb2d6634c3861087be20987faeb054f4e27c15d004ea622c6dc84a397b5917`. Three independent scoped repair reviewers passed.

Three adjacent 20 mm overlaps duplicate 0.0336 m² of coplanar exposed side surfaces. Only the covered inside face of each lower tread is moved inward 20 mm to abut the higher tread. All original tread tops and outer outline remain the same in their exposed intervals. Each removed volume is contained within the neighboring higher tread, so their geometric union is unchanged. Three source objects have four local Y vertex changes each (12 total); source topology, UVs, material and transforms preserved. Reopened protected fingerprints match SHA-256 `9b7e621d4d7088a5ed8a120a3f43ee2bf61c8d4dc6d7038185f25ec47f147249` for 285 protected objects, 20 material graphs, 4 packed images and 8 actions. Exact selected re-export matches corresponding GLB triangle attributes; 96 BIN bytes actually changed in the intended 144-byte position allowlist plus three accessor min-Zs; unrelated nodes, meshes, accessors and buffer bytes unchanged.

![Actual isolated before](before.png)
![Actual isolated after](after.png)

Matched Blender 4.3.2 Cycles CPU 480 × 360, 48 samples, fixed camera/light/seed, isolated four treads only. Dark pixels (max RGB < 24 on this isolated view) 641 → 0; three black side streaks visibly disappear. This is not whole-scene visual review.

Godot 4.8 actual imported native triangle colliders: 54 original duplicate side samples → zero after, 36 adjacent controls per variant. Full exterior, with/without optional furnishings: each of four arms preserves 605 exact exposed top/deck owner/height ray samples (2,420 total), maximum numerical height error 13.113 nm. These are static support checks. The exploratory common motor still ends on the mound-facing collider after four step events in all four arms; final z interval 7.078487–7.079146 m. Neither full stair traversal nor return, nor a specific physical accessibility failure using another controller, is established. Do not treat same failure as successful full route parity.

[Native logs](native-logs.txt) retain first exploratory failure and final four attempts. Replay with exact before/after GLBs named original.glb and candidate.glb, optional kit.glb, and included project.godot in an isolated Godot project; import, then run stair-sides.gd for original and candidate, stair-tops.gd across original/candidate with core/kit, and stair-route.gd with variant core/kit plus full. The route fixture is intentionally exploratory and its present failure is recorded, not a passing gate. Source editing/reopen and paired isolated render scripts are included as evidence; no full historical 625-point replay.

**Draft, not approved.** Localized visual and static support repair only. No complete movement, human accessibility, structural, timed renderer or whole-building approval.

[Current full draft overview](../model/current-draft.png) rendered from the reopened candidate using its existing Court overview camera (720 × 540, Blender Cycles CPU 48 samples). This is an actual draft preview, not independent full visual or benchmark approval.
