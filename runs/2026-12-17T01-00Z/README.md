# Surma Veranda · Sylhet Bangla Baton

**17 December 2026 · 01:00 UTC · Round 4 candidate · pending independent review.** A fictional, single-storey Sylhet house built for a game, not a measured site, building plan or structural certification.

![A complete turn around the textured GLB](orbit.gif)

[Editable parametric source](source/build.py) · [Full GLB](model/LOD0.glb) · [Interactive GLB](model/interactive.glb) · [LOD1](model/LOD1.glb) · [LOD2](model/LOD2.glb) · [Collider](model/collision.glb) · [Animated collider](model/interactive-collision.glb)

| View | Generated reference | Matched 3D render |
|---|---|---|
| Front | ![Generated front of Surma Veranda](reference/front.png) | ![Textured 3D front](render/front.png) |
| Right | ![Generated right of Surma Veranda](reference/right.png) | ![Textured 3D right](render/right.png) |
| Top | ![Generated hipped roof and entrance from above](reference/top.png) | ![Textured 3D overhead](render/top.png) |

All pairs are transparent 840 × 840 PNGs, framed at 12.60 m, or 66.667 px/m. Front/right use the same grade and elevation target. Ortho eyes and axes are in [cameras.json](cameras.json). The reference PNGs are independently generated design plates, not mesh screenshots and not projected onto the 3D asset. Each receives the documented registration and alpha cleanup described in the source record. The selected panels are period-inspired art, not measured plans. [Original front/top triptych](reference/raw-triptych.png) · [New independent side illustration](reference/raw-right-r4-a.png) · [New independent overhead](reference/raw-top-r4.png) · [Right comparison](benchmark/right-reference-candidates.json) · [Plan comparison](benchmark/top-reference-candidates.json) · [Exact transforms and hashes](reference/registration.json) · [Measurements](benchmark/checks.json).

### What changed and what is still imperfect

This candidate replaces the earlier side design with newly generated illustration A, produced from the last public right, front and plan drawings. Alternatives B and C are preserved, not combined; their roofs were too shallow. A separate plan illustration corrects stair visibility. The pre-interruption right image was not recovered. Its measurements do not apply to the replacement. None of the new illustrations was cut from model renders. Each plate uses only one uniform scale and translation, with no local warping. The original front drawing stays intact. All six GLBs were reconstructed exactly from the design and zinc-finish recipe. Compared to [Round 3](https://github.com/IAFahim/3D/tree/804852537fe92045980ee247809788860b87161e/runs/2026-12-17T01-00Z), only the roof tint changes in LOD0, LOD1 and the interactive visual model; the silhouette, walk route, doors, hardware and all collision remain unchanged. The unchanged cameras, new charts and new timings refer to these exact files.

The building has four pairs of shutters in front, two on the right, a center door with transom, raised masonry base, open timber veranda and a single four-way hip roof with a 2.26 m ridge. The opposite elevations and room layout are inferences, not claims about a real property.

| 840 px view | Round 3 mask IoU | Current mask IoU | Remaining discrepancies |
|---|---:|---:|---|
| Front | 97.18% | 97.18% | Step bottom reaches y617 in the art vs y606 in the mesh. |
| Right | 91.31% | 93.91% | At y430 the two posts occupy 18 px in the new art vs 15 px in the model, down from 28 px before. The corrected bay remains 18 px too short vertically at x240. The image apex is 20 px higher (y196 vs 216), and the stair tip is 19 px farther inward (x128 vs 109). These last two residuals are worse than before. |
| Plan | 96.82% | 96.54% | Two exposed tread bands now agree with the sheltered stair, but the drawn stair is still wider (127 vs 98 px at y712) and ends 15 px short (y715 vs y730). |

IoU uses alpha at least 128. The three physical 160 mm rises and 300 mm treads stay intact. Their vertical exposure is 25, 10 and 0 unblocked rays out of 25 each; the gutter and front eave cover the upper tread. The overhead concept now shows only the two exposed strips. This is a design study, **not** an exact match. The eave-spout profile, weathering, colors and fine masonry still differ from the concept. The same top roof patch as Round 3 measures RGB standard deviations 2.89 / 6.24 / 9.02 vs 4.25 / 5.82 / 6.13 in the prior mesh and 14.20 / 14.26 / 14.42 in the new illustration. The blue channel has stronger rib contrast but the red remains particularly flat. No claim of complete material agreement.

Architecture rationale: [Saha, Sobhan, Nahyan and Mazumder, *Vernacular Architecture as Cultural Heritage: An Interpretation of Urban Vernacular ‘Bangla Baton’ Houses of Sylhet City, Bangladesh*, figs. 8–9](https://geografie.ubbcluj.ro/ccau/jssp/arhiva_1_2021/04JSSP012021.pdf) describes the semi-outdoor veranda, spatial progression, timber structure, lime-plastered bamboo infill and masonry half-walls. This is a compact interpretation for a fictional Sylhet neighborhood. The metal roof drains to all four sides; the open timber veranda and atmospheric recesses distinguish it from the previous raised two-pitch coastal homestead and dense Old Dhaka row building.

## Walk through it

![Open leaves and room plan with roof and veranda framing cut away](render/shell.png)

The occupied enclosure measures 8.60 × 5.75 m outside the walls; the side enclosure starts behind a 1.64 m-deep full-width front veranda. A 1.46 m stair sits in the clear central bay. The 1.254 m trimmed entrance opens into a straight 1.86 m-wide hall with two compact visitor/working rooms at the front and two private rooms behind. Sanitation, separate cooking, and weather/flood/cyclone certification are out of scope; the four rooms are left empty to dress in-game. All four room doors lead off the hall and rotate against the nearest junction without blocking the main route. The visual shutters have alternating slate-like inclined louvers with real light/air slots; opposed banks are present on the exterior, and adjacent wall banks give each room more than one side of daylight/air. The small rear louver and front divided transom ventilate the central hall. The side return beam and double post profile support the single roof over the porch, not a detached awning. All 26 named exterior studs on each near LOD cross the masonry visually and overlap their wall by 9 mm, with their lower ends seated on the 0.48 m plinth. The short rail and end faces sit inside the measured wall extents rather than hovering beside them. Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends. Both leaves now have a 3 mm hardware seating into the timber on each face and 5 mm of grip seating into each fixing plate.

The packed [interactive model](model/interactive.glb) uses the full source geometry and a clip named **Open all six doors and close**. At 0 s all doors are shut; at 1 s all are open; at 2 s all are shut again. Each pivot is a named node. Animate its paired collision node the same way in the engine; the separate [collision](model/collision.glb) is a closed-door, side-by-side static proxy for static instances. Use it double-sided. The single-primitive LOD0 is the exact proxy-free instancing model and the matching render input. It is deliberately static so the performance test does not gain six additional per-instance draws.

[Geometry report](benchmark/geometry.json) confirms no positive-area same-facing coplanar overlaps on any of the three render meshes or the collider at 0.21 micrometre plane tolerance. [Physical report](benchmark/physical.json) measures the stepped approach, central headroom, visual and collision path witnesses, expansion of all six actual leaf index ranges over 181 angle positions, louver air slots, 52 measured seated stud witnesses across both near LODs and downhill roof sections. An open galvanized trough under the front eave catches the projection over the entrance, falls 26 mm over 4.8 m on each side, and releases via two angled open spouts at x=±4.989 m off the plinth, clear of the steps. Seventeen vertical eave-drop witnesses and both downhill outlet sections are measured on the exact GLB. There is no closed pipe that would require assuming water can pass through a solid surface. [Rechecked physical joints](benchmark/round-4-geometry.json) check all 264 one-sided LOD1 louver faces are visible from outside, all four entry handle assemblies (181 poses each), and the physical veranda joints. The outer rafters now turn at the actual hip and overlap the roof lining by 7 mm at all 120 sampled points on the two near LODs. Their raised ties make contact while the rafters clear the lower horizontal beam. Both narrow side frame headers seat 64 mm into the wall and 9 mm into the face beam and leave 2.575 m of headroom. The architectural checks test the game asset, not code compliance or load bearing.

[Approach and step detail](render/entry-detail.png) · [Open trough and right-side outlet close-up](render/gutter-detail.png)

## Game package and transitions

| Asset | Triangles | Vertices | Material slots | GLB bytes |
|---|---:|---:|---:|---:|
| LOD0 | 12,005 | 21,531 | 1 | 872,680 |
| LOD1 | 3,570 | 6,392 | 1 | 276,712 |
| LOD2 | 792 | 1,498 | 1 | 83,200 |
| collision | 732 | 1,336 | 0 | 38,088 |

The unchanged Imphenzia PixPal base color and emission maps are embedded byte-for-byte, and the supplied attributes map is read and checked before deriving PBR metal/roughness. Each visual LOD contains 21,849 embedded texture bytes and uses one indexed primitive, one material, one atlas, and center-sampled palette UVs. A repeated instance reuses the uploaded texture and mesh. The ground-level pivot, GLB +Y up and front +Z-facing direction, and metric scale are shared. LOD1 keeps the outward-facing louver profiles and large roof flashing while dropping small corrugation, masonry and room detail; it retains the eave gutter. On the high-detail roof, cool zinc weathering changes gradually across sheet groups using the supplied palette, without adding any texture slot. [Same-coordinate roof sRGB patches](benchmark/roof-color.json) show measured lighting and colour differences, not a claim of exact colour identity. LOD2 retains the stair, porch opening, hip roof, window colors, base and all main post shapes. It retains the gutter as a thin fascia silhouette instead of the full profile. It is a far-only visual asset; enter the live interior at LOD0.

Start switching around a 320 px projected longest footprint from LOD0 to LOD1, around 88 px from LOD1 to LOD2, and below about 16 px from LOD2 to the impostor. [Paired 320px](benchmark/LOD0-LOD1.png) · [Paired 88px](benchmark/LOD1-LOD2.png) · [Paired 16px](benchmark/LOD2-impostor.png) · [Smooth switch preview](benchmark/switch.gif). Minimum paired silhouette IoU for the three comparisons: **99.96%, 98.70%, 99.36%**. The low [15-degree](billboard/00.png) and high [55-degree](billboard/high/00.png) view rings have 16 azimuths each. Their camera-facing card spans 15 m around (0, 2.68, 0). Blend adjacent azimuths in premultiplied alpha. Use the separate [overhead](billboard/top.png) card looking directly down, rotate with camera yaw and keep the entrance at the bottom in its local orientation. Keep the mesh outside the supported elevation intervals; fade within the ±5° bands rather than stretching the low card into the steep view. [Low azimuth midpoint samples](benchmark/impostor-azimuth-mid.png) · [High azimuth midpoint samples](benchmark/impostor-azimuth-high.png) · [Straight overhead comparison](benchmark/impostor-overhead.png). These are offline transition checks, not a game-engine integration claim.

## 1,024-building overhead fixture

| Mode | Startup | First full frame | Fixed: median / p95 / max | Moving: median / p95 / max | Screenshot encoding |
|---|---:|---:|---:|---:|---:|
| Forced LOD0 | 273.82 | 803.92 | 515.53 / 557.30 / 560.06 | 671.67 / 737.33 / 751.69 | 144.62 |
| Automatic LOD2 | 40.80 | 98.69 | 45.22 / 56.95 / 59.83 | 59.52 / 76.84 / 77.80 | 91.24 |

Times are milliseconds, including camera setup, clear, complete draw, all RGBA pixels read back and a finish. Startup and screenshot encoding are separate. Two fresh EGL contexts rendered one uncached first frame, ten fixed frames, and ten additional moving views each. **All 42 timed frames finished within 1.000 s**. 32 × 32 nonoverlapping instances, 1920 × 1080, one true instanced draw each, complete textured geometry in forced detail. [Forced screenshot](benchmark/forced.png) · [Automatic screenshot](benchmark/auto.png) · [All timed samples, hardware, settings, bounds and input hashes](benchmark/timings.json). AMD EPYC 9V74 80-Core Processor, Linux x86-64, 5 software threads, llvmpipe (LLVM 19.1.7, 256 bits) / OpenGL ES 3.2 Mesa 25.0.7-2+deb13u1; 11.5 m pitch, 376.096 m vertical span, ≥675 rendered px in every grid cell. The forced and automatic draws submit 12,293,120 and 811,008 triangles respectively. No shadows or postprocessing. The fixed benchmark selects LOD2 automatically; no impostors substitute for forced LOD0. This is a repeated-instance fixture and a named reference runtime, not a frame-rate guarantee on another device or a mixed city.

The earlier timing measurements are retained in their dated commits only. No prior timing value is substituted here.

## Rebuild

Work on a copy, not on a sealed review candidate. This sample command uses the CPU IDs of the measurement environment; on another machine choose available CPUs and report the change. Verify the manifest with `sha256sum -c SHA256SUMS` from this run directory. Install Python 3.12, NumPy 2.3.5, Pillow 13.0.0, Blender 4.3.2, and Mesa EGL/GLES3. Retain the three repository-root palette files and the registered reference PNGs. Source geometry, animation pivots, cameras, media generation and integration tests are included. Set `DELTA_INTERMEDIATES` to an absolute scratch path if intermediate rendered frames should stay outside the worktree.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B source/build.py
python -B source/doors.py
python -B source/audit.py --report
python -B source/physics.py
python -B source/r4_audit.py
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true taskset -c 0,1,3,5-8 python -B source/benchmark.py
blender -b -t 2 --factory-startup --python-exit-code 1 -P source/render.py -- checks ortho
taskset -c 0,6,7 blender -b -t 3 --factory-startup --python-exit-code 1 -P source/render.py -- orbit billboard lod shell entry rain
python -B source/r4_plates.py
python -B source/verify.py
~~~

[Exact building brief at 01:00 UTC](https://github.com/IAFahim/3D/blob/e28d8cb57d1d1be61eea13b7cb01faa55dd64106/README.md). This candidate awaits independent review. Models and assets stay on the dated branch even after approval; the main branch receives only the listing and status.
