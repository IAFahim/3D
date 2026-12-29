# South gutter visual connector — scoped PASS, draft not approved

The south downpipe end and the adjacent insulated fascia were separated by approximately 80.500 mm. A single rooflight-material connector, copied from the already published north connector's mesh/material topology and UVs, now bridges that interval. This is a modeled visual attachment, not an assessment of rainwater flow, real construction, physical connection strength or whole-building readiness.

| Original, in context | Corrected, in context |
|---|---|
| ![](original-full.png) | ![](candidate-full.png) |
| ![](original-isolated.png) | ![](candidate-isolated.png) |

Four matched actual Blender 4.3.2 CPU Cycles renders; 480 × 360, 48 samples, seed 73, no denoising. Isolated views intentionally hide unrelated mesh owners. The original and candidate use identical camera/light settings per view. The complete previous model and optional classroom remain the context.

## Source and exact native evidence
- Parent draft `a4e9c657f006e622ab45ae6ecb6574ad9a51de66`; original Blender SHA-256 `00b5876527431984e15427b58a855570a89658fa718a1f48480ce8a91619eeb8`; original GLB `c42b03e4d6f0ca34f517c98ac3ca504675fb26dfab5bd21af3fbf9c87bda5a18`.
- Corrected Blender `d582beec826be2896d8d8d437570b67ee00d01f2aedd8f960862a6534198b794`; GLB `50a88d15c3e057a83a2c70af68515edd877d8f9545cd46a8c5b5a47a3c26b541`; optional kit unchanged `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58`.
- Cold-reopened source fingerprints: all 797 recorded original object fields, 22 material node/link records, four packed image descriptors and byte hashes, and zero actions unchanged; one new 8-vertex 6-quad mesh. These are measured fields, not a guarantee of every internal Blender byte.
- Exact source export graft preserves all 715 old GLB nodes and meshes, 2,148 accessors, 2,151 views and original 543,796-byte BIN prefix. All original material, texture and sampler data remain identical; added owner 716, 24 exported vertices and 12 triangles. Independent transformed bounds scan intersects only previous fascia owner 349 and south pipe owner 351. Four existing packed image paths remain relative. Optional Draco library was unavailable and the exporter warned about texture sampler selection; the completed uncompressed export's normalized rooflight material matches exactly.
- Actual Godot 4.8 strict red `0/18` required contact ends (exit 10), corrected `18/18` (exit 0), native embed about 6.00004 mm at both ends. Nine north and nine original south surface samples and eighteen omitted attachment controls per arm. [Stock red](stock-red.log) · [Candidate green](candidate-green.log).
- Earlier north ties: both models preserve 54 original surface samples, 27 clear-gap samples, 54 tie ends, 54 exclusion controls; both 775-position floor masks (260 and 375 blocked, 3,100 comparisons across both arms) exact historical hashes. [Original](north-original.log) · [Candidate](north-candidate.log).
- Room 2 candidate core and kit each replay exact prior 1,728 supported increments, 81 focus rays and 18 wrong-room controls; both closed-leaf controls stop at historical attempt 77. [Core open](room2-core-open.log) · [Kit open](room2-kit-open.log) · [Core closed](room2-core-closed.log) · [Kit closed](room2-kit-closed.log).
- Three independent scoped reviews passed on these exact bytes (source/GLB identity, local contact and exclusion, previous north and Room 2 proofs, matched images). No continuous unsampled route, hydraulic or structural approval, Unity check, or whole-building approval.

## Replay
Prepare a clean working folder containing these scripts, `project.godot`, the original parent Blender and GLB copied as `original.blend` and `original.glb`, and the unchanged optional classroom copied as `kit.glb`; use the corrected published files as `candidate.blend` and `candidate.glb`. The input hashes above must match. To reproduce source repair, run Blender background original with `--python repair-source.py`, cold reopen with `--python reopen.py -- candidate`, then Python `graft.py`. Run original/candidate reopen fingerprint generation with `--python reopen.py -- original` or `candidate`. Render each original/candidate variant with `--python render.py -- original full` (or `candidate`, `isolated`). Use a separate Godot replay folder containing only GLBs, GD scripts and project file; do not import Blender files. Import the GLBs with headless editor `--import`, then run the following strict scripts with `godot --headless --path . --script SCRIPT -- ARGS`:

- `south-gutter-contact.gd -- original require-contact` (expected exit 10)
- `south-gutter-contact.gd -- candidate require-contact` (expected exit 0)
- `north-ties-regression.gd -- original` and `candidate`
- `chalkboard-716-regression.gd -- core open`, `core closed`, `kit open`, `kit closed`

[Original and corrected source fingerprints](original-fingerprint.json.gz) ([corrected](candidate-fingerprint.json.gz)) are compressed for transport. File identities are in the run manifest. The model remains a draft.
