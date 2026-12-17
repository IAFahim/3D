# Surma Veranda · Sylhet Bangla Baton

**17 December 2026 · 01:00 UTC · Round 3 candidate.** A fictional, single-storey Sylhet house built for a game, not a measured site, building plan or structural certification.

![A complete turn around the textured GLB](orbit.gif)

[Editable parametric source](source/build.py) · [Full GLB](model/LOD0.glb) · [Interactive GLB](model/interactive.glb) · [LOD1](model/LOD1.glb) · [LOD2](model/LOD2.glb) · [Collider](model/collision.glb) · [Animated collider](model/interactive-collision.glb)

| View | Generated reference | Matched 3D render |
|---|---|---|
| Front | ![Generated front of Surma Veranda](reference/front.png) | ![Textured 3D front](render/front.png) |
| Right | ![Generated right of Surma Veranda](reference/right.png) | ![Textured 3D right](render/right.png) |
| Top | ![Generated hipped roof and entrance from above](reference/top.png) | ![Textured 3D overhead](render/top.png) |

All pairs are transparent 840 × 840 PNGs, framed at 12.60 m, or 66.667 px/m. Front/right use the same grade and elevation target. Ortho eyes and axes are in [cameras.json](cameras.json). The PNGs are independent generated design plates, not mesh screenshots and not projected onto the 3D asset. Each receives the documented registration and alpha cleanup described in the source record. The selected panels are period-inspired art, not measured plans. [Original front/top triptych](reference/raw-triptych.png) · [Independent right elevation](reference/raw-right-r3.png) · [Both right-reference candidates](benchmark/right-reference-candidates.json) · [Exact per-view scales, source hashes and landmark residuals](reference/registration.json) · [Displayed measurements](benchmark/checks.json).

### What the references agree on

The continuous four-way slate-grey galvanized hip roof with a centered 2.26 m ridge, dark timber grid with lime infill, low masonry base, deep full-front veranda, center entrance and divided transom are carried through to the model. There are four turquoise shutter pairs on the front; two on the right; three entrance risers; and two visible aligned timbers at each veranda return. Front and side shutters share the 1.59 m sill and 2.79 m head seen in the reconciled reference. The rear and left are new design inferences, not unobserved claims about a real property.

Alpha-mask intersection over union at 50% threshold: **front 97.18%, right 91.31%, top 96.82%**. The right comparison now uses an independently generated orthographic side with neither a perspective deck nor an extra copper pipe. It remains illustrative. In the 840px registered pair, the measured right reference apex is 10.44 px higher and 4.36 px right of the nominal model; the first tread starts 13.44 px farther inward and 3.51 px lower. The artwork’s plinth edge, post widths and several colours also differ. Front and right retain a shared 3.376 m eave datum. The three steps still rise 160 mm and run 300 mm each, with an unchanged 0.48 m plinth and clearer contrasting tread tops. The overhead render shows only two treads: the upper one lies under the front eave and gutter, although the source illustration shows three. The original Round 2 side and both complete, unwarped Round 3 alternatives are retained.

Architecture rationale: [Saha, Sobhan, Nahyan and Mazumder, *Vernacular Architecture as Cultural Heritage: An Interpretation of Urban Vernacular ‘Bangla Baton’ Houses of Sylhet City, Bangladesh*, figs. 8–9](https://geografie.ubbcluj.ro/ccau/jssp/arhiva_1_2021/04JSSP012021.pdf) describes the semi-outdoor veranda, spatial progression, timber structure, lime-plastered bamboo infill and masonry half-walls. This is a compact interpretation for a fictional Sylhet neighborhood. The metal roof drains to all four sides; the open timber veranda and atmospheric recesses distinguish it from the previous raised two-pitch coastal homestead and dense Old Dhaka row building.

## Walk through it

![Open leaves and room plan with roof and veranda framing cut away](render/shell.png)

The occupied enclosure measures 8.60 × 5.75 m outside the walls; the side enclosure starts behind a 1.64 m-deep full-width front veranda. A 1.46 m stair sits in the clear central bay. The 1.254 m trimmed entrance opens into a straight 1.86 m-wide hall with two compact visitor/working rooms at the front and two private rooms behind. Sanitation, separate cooking, and weather/flood/cyclone certification are out of scope; the four rooms are left empty to dress in-game. All four room doors lead off the hall and rotate against the nearest junction without blocking the main route. The visual shutters have alternating slate-like inclined louvers with real light/air slots; opposed banks are present on the exterior, and adjacent wall banks give each room more than one side of daylight/air. The small rear louver and front divided transom ventilate the central hall. The side return beam and double post profile support the single roof over the porch, not a detached awning. All 26 named exterior studs on each near LOD now cross the masonry visually and overlap their wall by 9 mm, with their lower ends seated on the 0.48 m plinth. The short rail and end faces sit inside the measured wall extents rather than hovering beside them. Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends. Both leaves now have a 3 mm hardware seating into the timber on each face and 5 mm of grip seating into each fixing plate.

The packed [interactive model](model/interactive.glb) uses the full source geometry and a clip named **Open all six doors and close**. At 0 s all doors are shut; at 1 s all are open; at 2 s all are shut again. Each pivot is a named node. Animate its paired collision node the same way in the engine; the separate [collision](model/collision.glb) is a closed-door, side-by-side static proxy for static instances. Use it double-sided. The single-primitive LOD0 is the exact proxy-free instancing model and the matching render input. It is deliberately static so the performance test does not gain six additional per-instance draws.

[Geometry report](benchmark/geometry.json) confirms no positive-area same-facing coplanar overlaps on any of the three render meshes or the collider at 0.21 micrometre plane tolerance. [Physical report](benchmark/physical.json) measures the stepped approach, central headroom, visual and collision path witnesses, expansion of all six actual leaf index ranges over 181 angle positions, louver air slots, 52 measured seated stud witnesses across both near LODs and downhill roof sections. An open galvanized trough under the front eave catches the projection over the entrance, falls 26 mm over 4.8 m on each side, and releases via two angled open spouts at x=±4.989 m off the plinth, clear of the steps. Seventeen vertical eave-drop witnesses and both downhill outlet sections are measured on the exact GLB. There is no closed pipe that would require assuming water can pass through a solid surface. [Round 3 geometry witnesses](benchmark/round-3-geometry.json) check all 264 one-sided LOD1 louver faces are visible from outside, all four entry handle assemblies (181 poses each), and the physical veranda joints. The outer rafters now turn at the actual hip and overlap the roof lining by 7 mm at all 120 sampled points on the two near LODs. Their raised ties make contact while the rafters clear the lower horizontal beam. Both narrow side frame headers seat 64 mm into the wall and 9 mm into the face beam and leave 2.575 m of headroom. The architectural checks test the game asset, not code compliance or load bearing.

[Approach and step detail](render/entry-detail.png) · [Open trough and right-side outlet close-up](render/gutter-detail.png)

## Game package and transitions

| Asset | Triangles | Vertices | Material slots | GLB bytes |
|---|---:|---:|---:|---:|
| LOD0 | 12,005 | 21,531 | 1 | 872,680 |
| LOD1 | 3,570 | 6,392 | 1 | 276,712 |
| LOD2 | 792 | 1,498 | 1 | 83,200 |
| collision | 732 | 1,336 | 0 | 38,088 |

The unchanged Imphenzia PixPal base color and emission maps are embedded byte-for-byte, and the supplied attributes map is read and checked before deriving PBR metal/roughness. Each visual LOD uses one indexed primitive, one material, one atlas, and center-sampled palette UVs. A repeated instance reuses the uploaded texture and mesh. The ground-level pivot, GLB +Y up and front +Z-facing direction, and metric scale are shared. LOD1 keeps the outward-facing louver profiles and large roof flashing while dropping small corrugation, masonry and room detail; it retains the eave gutter. On the high-detail roof, cool zinc weathering changes gradually across sheet groups using the supplied palette, without adding any texture slot. [Same-coordinate roof sRGB patches](benchmark/roof-color.json) show measured lighting and colour differences, not a claim of exact colour identity. LOD2 retains the stair, porch opening, hip roof, window colors, base and all main post shapes. It retains the gutter as a thin fascia silhouette instead of the full profile. It is a far-only visual asset; enter the live interior at LOD0.

Start switching around a 320 px projected longest footprint from LOD0 to LOD1, around 88 px from LOD1 to LOD2, and below about 16 px from LOD2 to the impostor. [Paired 320px](benchmark/LOD0-LOD1.png) · [Paired 88px](benchmark/LOD1-LOD2.png) · [Paired 16px](benchmark/LOD2-impostor.png) · [Smooth switch preview](benchmark/switch.gif). Minimum paired silhouette IoU for the three comparisons: **99.96%, 98.70%, 99.36%**. The low [15-degree](billboard/00.png) and high [55-degree](billboard/high/00.png) view rings have 16 azimuths each. Their camera-facing card spans 15 m around (0, 2.68, 0). Blend adjacent azimuths in premultiplied alpha. Use the separate [overhead](billboard/top.png) card looking directly down, rotate with camera yaw and keep the entrance at the bottom in its local orientation. Keep the mesh outside the supported elevation intervals; fade within the ±5° bands rather than stretching the low card into the steep view. [Low azimuth midpoint samples](benchmark/impostor-azimuth-mid.png) · [High azimuth midpoint samples](benchmark/impostor-azimuth-high.png) · [Straight overhead comparison](benchmark/impostor-overhead.png). These are offline transition checks, not a game-engine integration claim.

## 1,024-building overhead fixture

| Mode | Startup | First full frame | Fixed: median / p95 / max | Moving: median / p95 / max | Screenshot encoding |
|---|---:|---:|---:|---:|---:|
| Forced LOD0 | 173.36 | 722.82 | 465.98 / 512.23 / 536.30 | 676.83 / 762.13 / 774.72 | 74.94 |
| Automatic LOD2 | 39.16 | 104.04 | 42.37 / 45.31 / 46.92 | 60.42 / 104.32 / 133.28 | 67.68 |

Times are milliseconds, including camera setup, clear, complete draw, all RGBA pixels read back and a finish. Startup and screenshot encoding are separate. Two fresh EGL contexts rendered one uncached first frame, ten fixed frames, and ten additional moving views each. **All 42 timed frames finished within 1.000 s**. 32 × 32 nonoverlapping instances, 1920 × 1080, one true instanced draw each, complete textured geometry in forced detail. [Forced screenshot](benchmark/forced.png) · [Automatic screenshot](benchmark/auto.png) · [All timed samples, hardware, settings, bounds and input hashes](benchmark/timings.json). AMD EPYC 9V74 80-Core Processor, Linux x86-64, 5 software threads, llvmpipe (LLVM 19.1.7, 256 bits) / OpenGL ES 3.2 Mesa 25.0.7-2+deb13u1; 11.5 m pitch, 376.096 m vertical span, ≥675 rendered px in every grid cell. The forced and automatic draws submit 12,293,120 and 811,008 triangles respectively. No shadows or postprocessing. The fixed benchmark selects LOD2 automatically; no impostors substitute for forced LOD0. This is a repeated-instance fixture and a named reference runtime, not a frame-rate guarantee on another device or a mixed city.

The exact earlier failed dense-weather experiment and the Round 2 timings are retained with their own immutable review checkpoint. Neither is used as a measurement of the revised Round 3 mesh.

## Rebuild

Work on a copy. Install Python 3.12, NumPy 2.3.5, Pillow, Blender 4.3.2, and Mesa EGL/GLES3. Retain the three repository-root palette files and the registered reference PNGs. Source geometry, animation pivots, cameras, media generation and integration tests are included. Set `DELTA_INTERMEDIATES` to an absolute scratch path if intermediate rendered frames should stay outside the worktree.

~~~sh
python -B source/build.py
python -B source/register.py reference/raw-triptych.png --right-elevation reference/raw-right-r3.png
python -B source/doors.py
python -B source/audit.py --report
python -B source/physics.py
python -B source/r3_audit.py
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true python -B source/benchmark.py
for jobs in "checks ortho" "shell entry rain" "billboard" "orbit" "lod"; do
  blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- $jobs
done
python -B source/verify.py
~~~

[Exact building brief at 01:00 UTC](https://github.com/IAFahim/3D/blob/e28d8cb57d1d1be61eea13b7cb01faa55dd64106/README.md). This candidate awaits independent review. Models and assets stay on the dated branch even after approval; the main branch receives only the listing and status.
