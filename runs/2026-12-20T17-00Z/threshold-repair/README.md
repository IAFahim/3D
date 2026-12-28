# Ullahpara recessed plinth threshold correction

**Draft, not approved.** The three actual original brick plinth boxes shared identical coplanar top faces with their inset finished threshold caps at 0.24 m. The measured local common area totals approximately 74.61 m². In the exact old GLB (SHA-256 `34d34e9bde2be68b7fe5da4ce7bd0689dd2d2d3924b5dd4693e509921fc1dc0a`), 48 interior samples hit both separate owners at the same height.

Only the top topology of three plinths changes: each keeps its original eight vertices and five side/bottom quads, adds a ring at 0.24 m around the exact unchanged cap footprint, a bevel recessed to a 1 mm inset, and a recessed central top at 0.22 m. Each plinth is a closed oriented 16-vertex, 14-face mesh; the original cap lower face remains at 0.20 m, giving 20 mm modeled overlap and no unsupported exposed floor. Each target's 10 original oriented side/bottom POSITION/NORMAL/UV triangles remain bit-exact. All 260 original nodes, 252 mesh identities (only three mesh primitives updated), original animation/material/texture/sampler metadata and 460,540-byte BIN prefix preserved. Optional interiors SHA-256 `05c17a86e3ba78eae2c04df3a91a93b829ee54bc803e4e532338bcdf622c9cb9` are unchanged. 

Final exterior SHA-256 `0c0dc660865ef761e4f6472b377c018ff4785043ee592ca951aef74ddc5dafcb`. Reopened Blender source SHA-256 `a3ddee204ecd8bdd5ae149c6b986948e03c0389c57967ed80041cf88495dbc8f` preserves all 288 objects, 285 unrelated object records, 20 material graphs, eight actions, four packed image contents and relative paths. Selected-only native Blender re-export SHA-256 `01759a11186eccc8d5c5212be4e4aad88d210e8b758040e7489aa808b88a6208` is byte-identical after reopening, and all three appended target triangle sets match the corresponding selected export. No geometry or material alteration beyond the three intended plinth top topology changes. Three independent scoped reviews passed.

## Matched isolated pair render

Rendered the actual original and corrected North plinth/cap pair with identical 480 × 360 camera and lighting, hiding other meshes intentionally for diagnostic clarity. The old coplanar floor renders black; the corrected floor retains the intended visible threshold color. At fixed zero-based pixel ROI x=[160,320), y=[20,120), near-black defined as maximum RGB channel strictly less than 8/255, 15,994 of 16,000 sampled pixels were near-black before and 0 afterward. Median RGB changes from (0,0,0) to (189,162,137). This is a static cutaway comparison, not a whole-room or temporal flicker benchmark.

| Before | After |
| --- | --- |
| ![Original isolated pair](before.png) | ![Corrected isolated pair](after.png) |

## Actual native Godot 4.8 receipts

Exact current model and original [eee092ed](https://github.com/IAFahim/3D/blob/eee092ed49d8c5ea6657a86f127b142d1896c443/runs/2026-12-20T17-00Z/model/Ullahpara-Courtyard-Exterior.glb) imported. Six actual plinth/cap colliders were selected from 252 imported meshes. Each model: 48 interior separate-layer rays, 24 outer ring rays and 2,883 exposed combined top rays. Duplicate hits 48→0, cap at 0.24 m unchanged, recessed plinth top at 0.22 m. The sampled union height remains 0.24 m, maximum error 24.438 nm in both arms.

Copy exterior from the preceding exact draft as original.glb and current exterior as candidate.glb, [project](project.godot) and [threshold.gd](threshold.gd) into a temporary Godot 4.8 project; import headless then run original and candidate cases.

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS mode=original pairs=3 duplicate=48 interior=48 ring=24 combined=2883 max_y_error=0.0000000244379
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS mode=candidate pairs=3 duplicate=0 interior=48 ring=24 combined=2883 max_y_error=0.0000000244379
```

No earlier private 44-sample or historic 625-position fixture replay, full room route/capsule/kit collision action, structural safety, Unity, timing, LOD or whole-building approval is claimed.
