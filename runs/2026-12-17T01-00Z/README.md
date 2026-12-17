# Surma Veranda · Sylhet Bangla Baton

**17 December 2026 · 01:00 UTC · Round 2 candidate.** A fictional, single-storey Sylhet house built for a game, not a measured site, building plan or structural certification.

![A complete turn around the textured GLB](orbit.gif)

[Editable parametric source](source/build.py) · [Full GLB](model/LOD0.glb) · [Interactive GLB](model/interactive.glb) · [LOD1](model/LOD1.glb) · [LOD2](model/LOD2.glb) · [Collider](model/collision.glb) · [Animated collider](model/interactive-collision.glb)

| View | Generated reference | Matched 3D render |
|---|---|---|
| Front | ![Generated front of Surma Veranda](reference/front.png) | ![Textured 3D front](render/front.png) |
| Right | ![Generated right of Surma Veranda](reference/right.png) | ![Textured 3D right](render/right.png) |
| Top | ![Generated hipped roof and entrance from above](reference/top.png) | ![Textured 3D overhead](render/top.png) |

All pairs are transparent 840 × 840 PNGs, framed at 12.60 m, or 66.667 px/m. Front/right use the same grade and elevation target. Ortho eyes and axes are in [cameras.json](cameras.json). The PNGs are independent generated design plates, not mesh screenshots and not projected onto the 3D asset. Each receives the documented registration and alpha cleanup described in the source record. The three panels are period-inspired art, not measured plans. [Original unwarped triptych](reference/raw-triptych.png) · [Exact per-view scales, source hashes and landmark residuals](reference/registration.json) · [Displayed measurements](benchmark/checks.json).

### What the references agree on

The continuous four-way slate-grey galvanized hip roof with a centered 2.26 m ridge, dark timber grid with lime infill, low masonry base, deep full-front veranda, center entrance and divided transom are carried through to the model. There are four turquoise shutter pairs on the front; two on the right; three entrance risers; and two visible aligned timbers at each veranda return. Front and side shutters share the 1.59 m sill and 2.79 m head seen in the reconciled reference. The rear and left are new design inferences, not unobserved claims about a real property.

Alpha-mask intersection over union at 50% threshold: **front 97.18%, right 92.58%, top 96.82%**. Round 2 restores a single shared eave datum for the front and right, and aligns the transparent top reference to the full stair nose. The shared eave remains at 3.376 m; the nominal roof ridge is now 5.83 m, the plinth advances 150 mm, and the stair rises and treads remain 3 × 160 mm and 300 mm. The right panel’s first tread differs by 3.27 px laterally and 0.25 px vertically. The generated top nose still projects 7.80 px farther than the model, and the generated front plinth edge is about 7.10 px high. Both differences stay visible, with no local image warp.

Architecture rationale: [Saha, Sobhan, Nahyan and Mazumder, *Vernacular Architecture as Cultural Heritage: An Interpretation of Urban Vernacular ‘Bangla Baton’ Houses of Sylhet City, Bangladesh*, figs. 8–9](https://geografie.ubbcluj.ro/ccau/jssp/arhiva_1_2021/04JSSP012021.pdf) describes the semi-outdoor veranda, spatial progression, timber structure, lime-plastered bamboo infill and masonry half-walls. This is a compact interpretation for a fictional Sylhet neighborhood. The metal roof drains to all four sides; the open timber veranda and atmospheric recesses distinguish it from the previous raised two-pitch coastal homestead and dense Old Dhaka row building.

## Walk through it

![Open leaves and room plan with roof and veranda framing cut away](render/shell.png)

The occupied enclosure measures 8.60 × 5.75 m outside the walls; the side enclosure starts behind a 1.64 m-deep full-width front veranda. A 1.46 m stair sits in the clear central bay. The 1.254 m trimmed entrance opens into a straight 1.86 m-wide hall with two compact visitor/working rooms at the front and two private rooms behind. Sanitation, separate cooking, and weather/flood/cyclone certification are out of scope; the four rooms are left empty to dress in-game. All four room doors lead off the hall and rotate against the nearest junction without blocking the main route. The visual shutters have alternating slate-like inclined louvers with real light/air slots; opposed banks are present on the exterior, and adjacent wall banks give each room more than one side of daylight/air. The small rear louver and front divided transom ventilate the central hall. The side return beam and double post profile support the single roof over the porch, not a detached awning. All 26 named exterior studs on each near LOD now cross the masonry visually and overlap their wall by 9 mm, with their lower ends seated on the 0.48 m plinth. The short rail and end faces sit inside the measured wall extents rather than hovering beside them. Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends.

The packed [interactive model](model/interactive.glb) uses the full source geometry and a clip named **Open all six doors and close**. At 0 s all doors are shut; at 1 s all are open; at 2 s all are shut again. Each pivot is a named node. Animate its paired collision node the same way in the engine; the separate [collision](model/collision.glb) is a closed-door, side-by-side static proxy for static instances. Use it double-sided. The single-primitive LOD0 is the exact proxy-free instancing model and the matching render input. It is deliberately static so the performance test does not gain six additional per-instance draws.

[Geometry report](benchmark/geometry.json) confirms no positive-area same-facing coplanar overlaps on any of the three render meshes or the collider at 0.21 micrometre plane tolerance. [Physical report](benchmark/physical.json) measures the stepped approach, central headroom, visual and collision path witnesses, expansion of all six actual leaf index ranges over 181 angle positions, louver air slots, 52 measured seated stud witnesses across both near LODs and downhill roof sections. An open galvanized trough under the front eave catches the projection over the entrance, falls 26 mm over 4.8 m on each side, and releases via two angled open spouts at x=±4.989 m off the plinth, clear of the steps. Seventeen vertical eave-drop witnesses and both downhill outlet sections are measured on the exact GLB. There is no closed pipe that would require assuming water can pass through a solid surface. The architectural checks test the game asset, not code compliance or load bearing.

[Approach and step detail](render/entry-detail.png) · [Open trough and right-side outlet close-up](render/gutter-detail.png)

## Game package and transitions

| Asset | Triangles | Vertices | Material slots | GLB bytes |
|---|---:|---:|---:|---:|
| LOD0 | 11,953 | 21,417 | 1 | 868,156 |
| LOD1 | 3,518 | 6,278 | 1 | 272,188 |
| LOD2 | 792 | 1,498 | 1 | 83,092 |
| collision | 732 | 1,336 | 0 | 37,980 |

The unchanged Imphenzia PixPal base color and emission maps are embedded byte-for-byte, and the supplied attributes map is read and checked before deriving PBR metal/roughness. Each visual LOD uses one indexed primitive, one material, one atlas, and center-sampled palette UVs. A repeated instance reuses the uploaded texture and mesh. The ground-level pivot, GLB +Y up and front +Z-facing direction, and metric scale are shared. LOD1 keeps the louver profiles and large roof flashing while dropping small corrugation, masonry and room detail; it retains the eave gutter. On the high-detail roof, oxidation changes gradually across sheet groups using the supplied palette, without adding any texture slot. [Same-coordinate roof sRGB patches](benchmark/roof-color.json) retain the before and after evidence. LOD2 retains the stair, porch opening, hip roof, window colors, base and all main post shapes. It retains the gutter as a thin fascia silhouette instead of the full profile. It is a far-only visual asset; enter the live interior at LOD0.

Start switching around a 320 px projected longest footprint from LOD0 to LOD1, around 88 px from LOD1 to LOD2, and below about 16 px from LOD2 to the impostor. [Paired 320px](benchmark/LOD0-LOD1.png) · [Paired 88px](benchmark/LOD1-LOD2.png) · [Paired 16px](benchmark/LOD2-impostor.png) · [Smooth switch preview](benchmark/switch.gif). Minimum paired silhouette IoU for the three comparisons: **99.96%, 98.73%, 99.36%**. The low [15-degree](billboard/00.png) and high [55-degree](billboard/high/00.png) view rings have 16 azimuths each. Their camera-facing card spans 15 m around (0, 2.68, 0). Blend adjacent azimuths in premultiplied alpha. Use the separate [overhead](billboard/top.png) card looking directly down, rotate with camera yaw and keep the entrance at the bottom in its local orientation. Keep the mesh outside the supported elevation intervals; fade within the ±5° bands rather than stretching the low card into the steep view. [Low azimuth midpoint samples](benchmark/impostor-azimuth-mid.png) · [High azimuth midpoint samples](benchmark/impostor-azimuth-high.png) · [Straight overhead comparison](benchmark/impostor-overhead.png). These are offline transition checks, not a game-engine integration claim.

## 1,024-building overhead fixture

| Mode | Startup | First full frame | Fixed: median / p95 / max | Moving: median / p95 / max | Screenshot encoding |
|---|---:|---:|---:|---:|---:|
| Forced LOD0 | 368.18 | 819.26 | 441.18 / 483.75 / 495.25 | 625.42 / 783.65 / 797.24 | 131.82 |
| Automatic LOD2 | 74.36 | 103.05 | 39.02 / 41.39 / 41.55 | 59.89 / 68.13 / 68.39 | 68.90 |

Times are milliseconds, including camera setup, clear, complete draw, all RGBA pixels read back and a finish. Startup and screenshot encoding are separate. Two fresh EGL contexts rendered one uncached first frame, ten fixed frames, and ten additional moving views each. **All 42 timed frames finished within 1.000 s**. 32 × 32 nonoverlapping instances, 1920 × 1080, one true instanced draw each, complete textured geometry in forced detail. [Forced screenshot](benchmark/forced.png) · [Automatic screenshot](benchmark/auto.png) · [All timed samples, hardware, settings, bounds and input hashes](benchmark/timings.json). AMD EPYC 9V74 80-Core Processor, Linux x86-64, 5 software threads, llvmpipe (LLVM 19.1.7, 256 bits) / OpenGL ES 3.2 Mesa 25.0.7-2+deb13u1; 11.5 m pitch, 376.096 m vertical span, ≥675 rendered px in every grid cell. The forced and automatic draws submit 12,239,872 and 811,008 triangles respectively. No shadows or postprocessing. The fixed benchmark selects LOD2 automatically; no impostors substitute for forced LOD0. This is a repeated-instance fixture and a named reference runtime, not a frame-rate guarantee on another device or a mixed city.

[Rejected dense weather-mesh timing](benchmark/rejected-dense-weather-timings.json): the first candidate subdivided every roof sheet into three weathering bands and exceeded the gate. The final roof gives most sheet groups one continuous finish and uses sparse two-band patches; no change to the 1,024-instance test fixture.

## Rebuild

Work on a copy. Install Python 3.12, NumPy 2.3.5, Pillow, Blender 4.3.2, and Mesa EGL/GLES3. Retain the three repository-root palette files and the registered reference PNGs. Source geometry, animation pivots, cameras, media generation and integration tests are included. Set `DELTA_INTERMEDIATES` to an absolute scratch path if intermediate rendered frames should stay outside the worktree.

~~~sh
python -B source/build.py
python -B source/register.py reference/raw-triptych.png
python -B source/doors.py
python -B source/audit.py --report
python -B source/physics.py
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true python -B source/benchmark.py
for jobs in "checks ortho" "shell entry rain" "billboard" "orbit" "lod"; do
  blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- $jobs
done
python -B source/verify.py
~~~

[Exact building brief at 01:00 UTC](https://github.com/IAFahim/3D/blob/e28d8cb57d1d1be61eea13b7cb01faa55dd64106/README.md). Review and publication apply only to the dated branch; this candidate has not passed the independent panel.
