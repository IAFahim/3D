# South downpipe visual ties — scoped PASS, draft not approved

Three local modeled ties join the existing south downpipe to the lower pier and upper gallery column, using the existing rooflight palette and mesh/UV topology. Original gaps are 74.5 mm (lower) and 134.5 mm (upper); ties use a 28 × 40 mm cross section, lengths 84.5 / 144.5 / 144.5 mm, with about 5 mm contact overlap on each end. This is simulated visual attachment, not real structure strength or drainage qualification.

| Original | Corrected |
|---|---|
| ![](original-lower.png) | ![](candidate-lower.png) |
| ![](original-upper.png) | ![](candidate-upper.png) |

[Matched detail sheet](matched-details.png): original left, corrected right. Actual Blender CPU Cycles 480 × 360, 32 samples, fixed camera/light/seed; low-sample grain, not full render approval.

## Exact localized evidence

- Parent draft `d12624608f01cd43378f8d0af9433fb201584264`; original GLB SHA-256 `50a88d15c3e057a83a2c70af68515edd877d8f9545cd46a8c5b5a47a3c26b541`, Blender `d582beec826be2896d8d8d437570b67ee00d01f2aedd8f960862a6534198b794`.
- Corrected exterior GLB `9fb167bb972ac7c0119ff57502e0400777067316458ef30b9d46bedee4ac92ee`, editable Blender `b44cfa96791f1ab614b417896bf43dd1a347e0f2b77d6c5d22937b6c04f697ed`. Unchanged optional classroom GLB `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58`.
- All recorded 798 original Blender object records, 22 material records, four packed images and zero actions exact across cold reopen; three new meshes only. Existing 716 GLB owners, 2,152 accessors, 2,155 buffer views, original 544,636-byte BIN prefix, packed images/material/texture mappings and scene roots preserved. New attribute/index payloads match selected reopened export. [Original fingerprint](original-fingerprint.json.gz) · [Candidate](candidate-fingerprint.json.gz).
- Actual Godot 4.8 stock [0/54 required contacts (exit 10)](stock-red.log) → [candidate 54/54 (exit 0)](candidate-green.log). Both arms retain 54 original surface hits, 27 clear original gap samples and 54 omission controls; candidate contact overlap 4.999876–5.000114 mm. [Stock gap audit](audit.log). Two south floor masks (775 positions each, 1,550) unchanged, previous north masks another 1,550 unchanged. North tie 54 contacts/54 omissions and south gutter18/north9 unchanged. [North original](north-current.log) · [north candidate](north-candidate.log) · [gutter original](gutter-current.log) · [gutter candidate](gutter-candidate.log).
- Exact four prior Room 2 native logs reproduced byte-for-byte: two open core/kit routes 1,728 actual movement increments each, 81 focus rays and 18 wrong-room controls; each closed leaf stops at 77. [Core open](room2-core-open.log) · [Kit open](room2-kit-open.log) · [Core closed](room2-core-closed.log) · [Kit closed](room2-kit-closed.log).

## Three independent scoped reviews — PASS

All three reviewed the same immutable GLB, Blender, sealed 38-file evidence and matched sheet. Reviewer 1 independently verified all hashes, parsed protected source/GLB records and graft, all visuals and native regression receipts. Reviewer 2 independently verified all hashes/old fields, public input continuity, exact native contacts and omissions, all four visuals and prior Room2 byte-identical outputs. Reviewer 3 independently verified all hashes, source/topology and visuals and repeated actual Godot4.8 native contact, omission, standing, north/gutter and Room2 tests in an isolated workspace; all replay receipts matched. All three scoped verdicts PASS, no new geometric blocker identified in this repair. Sealed review manifest SHA-256 `2df3a12e0ec609790da11af31e3297b55a41dc3de0b811a10dde61b59f59193f`, checklist `9ed224a2c0fa8a1e2889af9c4d745da8e587e33d97baa94ea1dc6761cf3149fc`. Raw evidence is preserved separately from summary.

## Replay

Use original GLB/Blender from the parent branch with exact hashes above, source from current model folder and the unchanged optional kit. In a clean local working directory, copy the parent exterior as `original.glb` and `current.glb` for native replay; current corrected exterior as `candidate.glb`, parent source as `original.blend`, current as `candidate.blend`, optional kit as `kit.glb`. Run Blender reopen/fingerprint and selected export through the provided scripts; export graft preserves earlier payload. Match `render.py` for four original/candidate lower/upper views. For Godot, import exact models in an isolated project then `godot --headless --path . -s res://south-ties.gd -- current require-contact` (exit10), candidate (exit0); `gutter-regression.gd` and `north-ties-regression.gd` current/candidate; `chalkboard-719-regression.gd` core/kit open/closed with fixed-fps120.

**Full building HOLD:** no independent new reference alignment, broader LOD, runtime GIFs, timed 1,024-instance renderer, full historical 614/49/70 replay or whole-building review. No structural, hydraulic, shipped controller, accessibility or release claim. Model remains an editable textured draft.
