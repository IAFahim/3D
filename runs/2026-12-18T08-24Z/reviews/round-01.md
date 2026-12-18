# Round 1 · Needs work (0/3)

Three independent non-author OpenAI reviewers assessed the same frozen revision. This is not a game-ready or release approval.

- **Reviewer A — Needs work.** The raised ridge cap disappears, the eaves resemble uniform wood, and the right gable loses the timber post and woven texture. Same-camera roof luma contrast measured 6.29 vs 30.69 in the front reference; right weave measured 5.40/5.47 vs 19.91/19.11. Cold-opened six visual files and replayed the collider in both formats.
- **Reviewer B — Needs work.** Ridge relief and woven panels lose visual definition, the packed Attributes and Emission maps are not sampled, and no runnable target-engine interaction is included. Front/right weave contrast fell from 21.54/19.91 to 5.79/5.40; top ridge contrast fell from 20.95 to 4.28. Native and GLB geometry, collision and the benchmark evidence checked out within their scope.
- **Reviewer C — Needs work.** The ridge and layered eaves, right-side timber/wicker, and the hatch framing read flatter than the original. Inspected 48-frame preview loops, cold-load formats, and independent hatch, ray and reset checks. Verified existing reference-renderer records, not new device timings.

## What passed

- Cold Blender and glTF openings at 1,004 / 716 / 428 triangles. The separate 428-triangle proxy passed 722 forward/reverse hatch samples, detach/reset and perimeter checks. The raised building is a storage granary, not an occupied building or walkable room.
- The named CPU Mesa GLES benchmark rendered 1,024 instances in a 32 × 32 grid at 1920 × 1080, 28 measured frames. Slowest automatic (LOD2) frame 256.95 ms; slowest forced LOD0 frame 366.94 ms. This is not device or in-game evidence. The overhead card failed all 1,024 color checks and must fall back to LOD2.

## Next revision

Restore the reference's ridge, eave layering, gable post/weave and hatch contrast without disturbing the silhouette or proven collision. Map the palette inputs without adding unwanted emission, demonstrate the portable interaction in a runnable reference environment, and requalify affected LODs, previews and performance. No previous approval carries forward.

[Exact asset files and checksums](round-01/manifest.json)
