# Aftabnagar upper lounge sofa supports — scoped localized repair

Exact exterior unchanged `75a289105ddfb6fbaa240651f2deff9eb403b0ead7407be6d0602ad5bd1ffdc7`. Before optional kit `0666914dddf81fc2947cfdb5c1cfd5c8fb11f7c40da279561dc9eb8a70527be5`, editable source `b5874c1f7a495af9fd7a54f18e2e0e86e9d33a7aada4813c5cd7b305c4bf`; after optional kit `d1661b50031c8e552bb59fe96e59ff70035b507550ad508652fc7bdafa0d5d5a`, source `d371056037a7b96d531cbe8142fd98e607f1baaf55913f8ec5c5bd74b305c4bf`. Three independent scoped reviews passed.

The two seat undersides at y3.520/6.640 m were 168 mm above the respective parquet y3.352/6.472 m. Each now has four 75 × 170 × 75 mm timber feet centered at x−4.60/−3.76,z2.53/4.60 m, with 1 mm deliberate embed each end. Original eighty-one optional nodes/mesh owners, source BIN prefix (81,140 bytes), original materials, texture data, and unrelated exterior exact. Reopened source protects 1,427 objects, 22 material graphs, six actions and four packed images; only eight added support meshes, sharing the existing timber material and source-foot topology/UV. Reopened selected export matches exact native kit append.

| Isolated floor 1 before | Isolated floor 1 after |
| --- | --- |
| ![](before.png) | ![](after.png) |

Actual matched Blender 4.3.2 Cycles 480×360 render, fixed camera/seed/light; only floor 1 sofa, parquet and supports shown. Floor 2 identical support geometry and separate native verification, not a second render.

Godot 4.8:
- Actual floor/seat ray owners and heights: 80 hits each arm; baseline 0 → candidate 80 named support-end hits, max 0.282 µm numerical error, 80 matching baseline absence and candidate own-foot-excluded absence controls.
- 2,691 sampled upright capsule overlap positions per floor/arm against optional furnishing colliders only (5,382 per arm), exact shared mask SHA c36246e73fe2a4e600f6cec9a0ca998cc83a881fd4098a24fd45f3f0a98adf7c, 2,035 blocked each floor/arm. This is not whole-room occupancy.
- Four matched full-exterior/kit open routes, 1,687 native supported samples each (6,748 total), 16.859978/16.859994 m, exact corresponding outcomes, maximum 12.418 mm foot-center gap, native floor flag required. Four closed controls hit the actual named leaf at 754 samples each.
- Both variants, both floors, 185 sampled leaf/handle box poses per floor/arm (740 total) against kit colliders, zero intersections.

[Actual logs](native-logs.txt) · [Source edit](repair-source.py) · [Kit graft](graft.py) · [Reopen verification](reopen.py) · [Native support](supports.gd) · [Route](route.gd) · [Door poses](sweep.gd) · [Project](project.godot). Import exact files named exterior.glb, original.glb and candidate.glb in a clean project. Run supports and sweep separately for original/candidate, then route for each variant × floor 1/2 × open/closed. Before variant is the already corrected balcony-aisle model, not the pre-aisle original rug overlap.

**Draft, not approved.** Local geometric attachment and sampled tests, no load-bearing/structural certification, continuous sweep, arbitrary player controller, historical proof replay, performance or whole-building approval.
