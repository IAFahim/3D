# Surma Veranda · independent review round 1

**Needs work — not approved.** Each of three critics independently checked the same sealed archive, SHA-256 `dde7ceba88df32f3b0908eb43f419317d1a602353c93e6ce6ca93ac15c7f7385`. This checkpoint is on its dated branch only.

| Critic | Verdict | Verified issues |
|---|---|---|
| A | Needs work | Shared true-orthographic eave differs by approximately 16 px across reference elevations. The top stair projection also differs by 11 px. Timber breaks are missing through the masonry band. |
| B | Needs work | The reference elevations and top projection do not reconcile. Right façade studs terminate above the brickwork instead of continuing to the plinth. |
| C | Needs work | Confirmed reference mismatch and floating end trim on both long walls in LOD0/1. Front eave discharges onto the entry steps without a drip diversion. Roof tone is brighter than the references. |

The sealed test evidence passes all 42 rendered/read-back frames at 1920×1080 with all 1,024 buildings visible. Worst case: **746.926 ms** forced LOD0 and **93.186 ms** automatic. Geometry counts are 11,966 / 3,002 / 788 visual triangles, 732 collider. Three exact texture sources, six working doors, 33 isolated impostor cards, and a 48-frame orbit are present. Performance does not override failed design checks.

Next: reconcile the generated reference set before rebuilding; attach end trims to the structure, extend the timber into the lower band, prevent roof drip onto the stair, compare all three views again, and re-run the exact benchmark. Never merge model assets into `main`.
