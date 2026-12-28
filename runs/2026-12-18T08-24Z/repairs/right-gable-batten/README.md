# Barguna right-gable batten: scoped draft correction

**Draft, not approved.** This is a separate LOD0 candidate derived from the original round-1 checkpoint `8c1c737deaad606e14ba35f006f379c14670dd90`. The historical round-1 source, views, LODs, collision and review result remain intact.

Adds a single closed right central timber batten (10 unique vertices, 16 triangles) to align the visible gable framing with the original reference. Uses the existing PixPal timber palette/UV. All 18 existing GLB mesh owners and original 90,708-byte binary prefix are exact, and all 21 previous Blender objects, three material graphs, five packed images and hatch metadata are preserved. The new GLB payload is 1,056 bytes.

Native Godot 4.8 direct GLTFDocument checks: 10 center gable rays now hit the new batten, 10 adjacent rays unchanged, 10 omission controls restore the previous gable hits; 15 roof and 10 floor contact samples, minimum modeled overlaps 0.99993 mm and 4.00001 mm, and all 25 contact omission controls clear. These are localized named-mesh tests, not full-building collision or structural proof.

[Right before](right-before.png) · [Right after](right-after.png) · [Front after](front-after.png) · [Top after](top-after.png). Matched actual 724×724 CPU Cycles32 orthographic views: an 11-pixel timber stripe now occupies the expected central right-view position, right alpha unchanged; front changes are confined to the narrow far-right strip except four RGB differences ≤2; top only one RGB pixel differs ≤2. The actual material is flatter than the reference, and roof ridge, hatch, weave, other LODs and whole-building review remain unfinished.

Three independent scoped reviewers passed this exact batten candidate. This is not a second complete review round, a release, or approval of the building. The original round-1 verdict remains Needs work.
