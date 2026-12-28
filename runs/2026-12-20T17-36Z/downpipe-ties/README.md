# Char Shaluk north downpipe visual ties — scoped draft repair

Original exterior `302c6ddd43c1f4746c9c0db3f2b5c746fa347adc6f9317f0aa0cf3c95e6a5e36`, source `de47cf39ac450960590a70553a519f16b0d65d1ed9cee2299865c9ea9ebd99ed`; candidate exterior `c42b03e4d6f0ca34f517c98ac3ca504675fb26dfab5bd21af3fbf9c87bda5a18`, source `00b5876527431984e15427b58a855570a89658fa718a1f48480ce8a91619eeb8`. Classroom kit unchanged `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58`. Three independent scoped repair reviews passed.

Three solid visual wall ties bridge measured gaps between the existing shaft and lower pier/upper masonry. Bounds x0.17–0.23 m, y1.18–1.22 / 3.68–3.72 / 4.78–4.82 m, z−7.9595 to −7.845 (lower) or −7.915 m (upper). Each 60 × 40 mm tie extends 114.5 or 44.5 mm along z, modeled 5 mm contact embed at both ends. The lower 104.5 mm and upper 34.5 mm original surface gaps remain as original surfaces around the new local ties. All original 712 exterior owners, 541,420-byte prior BIN prefix, material/metadata and optional classroom kit bytes preserved. Reopened protected 794 Blender object records, 22 materials, four images and old UV/packed path descriptors exact; only three new source meshes, reopened selected export matches appended GLB.

| Lower before | Lower after |
| --- | --- |
| ![](lower-before.png) | ![](lower-after.png) |

| First upper before | First upper after |
| --- | --- |
| ![](upper-before.png) | ![](upper-after.png) |

Actual matched isolated Blender 4.3.2 Cycles 480×360, 48 samples, fixed camera/light/seed. The third tie at y4.8 m is outside these two crops and is independently verified by native contact rays, not claimed directly rendered. Existing north roof connector preserved.

Godot 4.8 imported actual triangle colliders, both with optional kit. 54 original-surface endpoint hits and 27 bidirectional original-gap samples per arm, 0→54 candidate tie-end hits, 54 original absent and own-tie excluded controls per arm, max end error 0.210 µm. Fixed-position collision overlap maps near lower pier and upper wall: 775 upright capsule samples per floor/arm (3,100 total), 260/375 blocked, exact previous/candidate hashes. Not a reachable walking map or support check at those standing positions. Prior top gutter regression repeated: nine north samples per arm preserve 40.4997 mm gutter gap and 5.94997–5.95093 mm existing connector overlap; nine south samples per arm preserve 80.4999 mm untouched gap. Earlier actual Room 2 core and furnished access rerun on candidate: each 1,728 supported movements, 17.279995 m, 81 same-room focus tests, 18 wrong-room partition tests; both closed leaf controls block at sample 77. Results exact to earlier logs.

[Actual logs](native-logs.txt) · [Source edit](repair-source.py) · [GLB append](graft.py) · [Native tie contact](downpipe-ties.gd) · [Gutter regression](gutter-regression.gd) · [Room 2 regression](chalkboard-regression.gd) · [Project](project.godot). Replay with before and after exteriors as original.glb and candidate.glb, optional classroom as kit.glb; import using project.godot. Run downpipe-ties and gutter-regression with original and candidate args. Run chalkboard-regression with kit/core and open/closed args (candidate only, compared to previous published exact Room2 results).

**Draft, not approved.** Visual modeled attachment only, not actual downpipe clamp engineering, structural supports, hydraulic behavior, all routes, continuous sweep or whole-building approval.
