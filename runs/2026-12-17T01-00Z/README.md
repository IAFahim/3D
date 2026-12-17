# Surma Veranda · Sylhet Bangla Baton

**17 December 2026 · 01:00 UTC · Round 5 candidate · pending independent review.** A fictional, single-storey Sylhet house built for a game, not a measured site, building plan or structural certification.

![A complete turn around the textured GLB](orbit.gif)

[Editable parametric source](source/build.py) · [Full GLB](model/LOD0.glb) · [Interactive GLB](model/interactive.glb) · [LOD1](model/LOD1.glb) · [LOD2](model/LOD2.glb) · [Collider](model/collision.glb) · [Animated collider](model/interactive-collision.glb)

| View | Generated reference | Matched 3D render |
|---|---|---|
| Front | ![Generated front of Surma Veranda](reference/front.png) | ![Textured 3D front](render/front.png) |
| Right | ![Generated right of Surma Veranda](reference/right.png) | ![Textured 3D right](render/right.png) |
| Top | ![Generated hipped roof and entrance from above](reference/top.png) | ![Textured 3D overhead](render/top.png) |

All pairs are transparent 840 × 840 PNGs, framed at 12.60 m, or 66.667 px/m. Front/right use the same grade and elevation target. Ortho eyes and axes are in [cameras.json](cameras.json). The reference PNGs are independently generated design plates, not mesh screenshots and not projected onto the 3D asset. Each receives the documented registration and alpha cleanup described in the source record. The selected panels are period-inspired art, not measured plans. [Original front/top triptych](reference/raw-triptych.png) · [New independent side illustration](reference/raw-right-r4-a.png) · [New independent overhead](reference/raw-top-r5.png) · [Right comparison](benchmark/right-reference-candidates.json) · [Plan comparison](benchmark/r5-reference-selection.json) · [Exact transforms and hashes](reference/registration.json) · [Measurements](benchmark/checks.json).

### Round 5 changes and remaining differences

Round 5 fixes the low-detail eave support and gives the four room doors real mounted hardware. Each door has two pinned butt hinges, fixed and moving hinge straps, a two-sided lever with mortised mounts, and a latch face and keeper. The fixture closes and opens actual child meshes from the animated GLB, not alternate illustrations. Corrugations are physically finer and use additional brightness headroom from the same PixPal atlas. There are no extra materials or textures.

The elevations retain the verified Round 4 reference selection. The front is the original; the right is the independently generated transparent replacement A (the interrupted private right illustration did not survive); the overhead is a separately generated transparent Round 5 refinement retaining two exposed treads. Its narrower projection and lower lip better describe the actual stair even though the full silhouette score declined slightly. A focused new edit of the right reference was checked but rejected: it overshot the intended roof correction and invented a fourth rise. No source was touched up with geometry or mesh renders. Each selected plate uses one uniform scale and translation with no local warps. Keep the safe three-riser design rather than blindly fitting conflicting concept projections. See [Round 4](https://github.com/IAFahim/3D/tree/ab60a76a001b1dbe5b62e139479b0634506f0ecf/runs/2026-12-17T01-00Z) and the [exact prior plate hashes and roof samples](benchmark/r4-baseline.json).

The building has four pairs of shutters in front, two on the right, a center door with transom, raised masonry base, open timber veranda and a single four-way hip roof with a 2.26 m ridge. The opposite elevations and room layout are inferences, not claims about a real property.

| Transparent 840 px view | Current alpha IoU | Remaining silhouette differences |
|---|---:|---|
| Front | 97.18% | Reference apex y219 vs actual y216; step bottom y617 vs y606. |
| Right | 93.91% | Reference apex y196 vs actual y216; lower tip x128 vs x109; main porch-bay profile remains about 18 px too short. |
| Plan | 96.14% | Two treads are visible in both. Stair lip y715 → y729 vs actual y730. Width 127 → 118 px vs actual 98 px on row 712 (counted from one). Compared with the prior top, whole-image alpha IoU fell 0.40 percentage points and mean opaque RGB error fell 24.13 → 21.20. |

The first stair, second stair and covered upper tread retain the same three physical 160 mm rises and 300 mm treads. Their vertical exposure is 25, 10 and 0 unblocked rays out of 25 each. Post seats and occupied room footprints remain the same. The color, spout profile, right roof shape, illustrated stair width and fine masonry still differ. [Raw Round 5 overhead](reference/raw-top-r5.png) · [Selection rationale and exact registration](benchmark/r5-reference-selection.json).

| Roof crop metric | Front | Right | Overhead |
|---|---:|---:|---:|
| Measured dominant rib lag, model R4 → R5 | 12 → 7 px | 12 → 6 px | 12 → 8 px |
| Same metric, selected art | 7 px | 6 px | 9 px |
| Mean absolute adjacent-pixel luma, model R4 → R5 | 2.94 → 4.96 | 5.99 → 10.24 | 2.09 → 4.47 |
| Same contrast metric, selected art | 7.88 | 12.83 | 9.87 |

Luma is BT.709-weighted 8-bit sRGB in opaque matched crops, not a radiometric material test. These are measured from the actual 48-sample final renders; the roof still has weaker contrast than the originals, especially overhead (Round 4 art measured 11.28; the new genuine top measures 9.87). The more closely spaced modeled ribs retain the supplied palette colors, the same paint shader and well-behaved LOD transitions. The shape and color disagreement is explicitly unresolved.

Architecture rationale: [Saha, Sobhan, Nahyan and Mazumder, *Vernacular Architecture as Cultural Heritage: An Interpretation of Urban Vernacular ‘Bangla Baton’ Houses of Sylhet City, Bangladesh*, figs. 8–9](https://geografie.ubbcluj.ro/ccau/jssp/arhiva_1_2021/04JSSP012021.pdf) describes the semi-outdoor veranda, spatial progression, timber structure, lime-plastered bamboo infill and masonry half-walls. This is a compact interpretation for a fictional Sylhet neighborhood. The metal roof drains to all four sides; the open timber veranda and atmospheric recesses distinguish it from the previous raised two-pitch coastal homestead and dense Old Dhaka row building.

## Walk through it

![Open leaves and room plan with roof and veranda framing cut away](render/shell.png)

The occupied enclosure measures 8.60 × 5.75 m outside the walls; the side enclosure starts behind a 1.64 m-deep full-width front veranda. A 1.46 m stair sits in the clear central bay. The 1.254 m trimmed entrance opens into a straight 1.86 m-wide hall with two compact visitor/working rooms at the front and two private rooms behind. Sanitation, separate cooking, and weather/flood/cyclone certification are out of scope; the four rooms are left empty to dress in-game. All four room doors lead off the hall and rotate against the nearest junction without blocking the main route. The visual shutters have alternating slate-like inclined louvers with real light/air slots; opposed banks are present on the exterior, and adjacent wall banks give each room more than one side of daylight/air. The small rear louver and front divided transom ventilate the central hall. The side return beam and double post profile support the single roof over the porch, not a detached awning. All 26 named exterior studs on each near LOD cross the masonry visually and overlap their wall by 9 mm, with their lower ends seated on the 0.48 m plinth. The short rail and end faces sit inside the measured wall extents rather than hovering beside them. Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends. Both front leaves retain 3 mm of hardware seating into the timber and 5 mm of grip seating into the fixing plate. The six existing pivots match across visual and collision proxies. Each room door has two fixed/moving knuckle assemblies, 28 mm of fixed strap seated past the jamb and 3 mm of moving strap into the leaf. The unchanged collision proxy deliberately omits small hardware protrusions. Real grips have 4–5 mm pad seats and 5 mm lever seats. A latch/keeper is present in the nominal closed position; no functional lock, scripted trigger or retention behavior is implied. Visual and collision sweeps were checked at 181 angles per door, while all playable openings and floor levels stayed intact.

[Closed door](render/room-door-closed.png) · [45° from the same animation](render/room-door-45deg.png) · [90° open](render/room-door-90deg.png) · [Closed again](render/room-door-reclosed.png) · [Hardware close-up](render/room-hardware-detail.png) · [Exact GLB geometry evidence](benchmark/round-5-exact.json)

The packed [interactive model](model/interactive.glb) uses the full source geometry and a clip named **Open all six doors and close**. At 0 s all doors are shut; at 1 s all are open; at 2 s all are shut again. Each pivot is a named node. Animate its paired collision node the same way in the engine; the separate [collision](model/collision.glb) is a closed-door, side-by-side static proxy for static instances. Use it double-sided. The single-primitive LOD0 is the exact proxy-free instancing model and the matching render input. It is deliberately static so the performance test does not gain six additional per-instance draws.

[Geometry report](benchmark/geometry.json) confirms no positive-area same-facing coplanar overlaps on any of the three render meshes or the collider at 0.21 micrometre plane tolerance. [Physical report](benchmark/physical.json) measures the stepped approach, central headroom, visual and collision path witnesses, expansion of all six actual leaf index ranges over 181 angle positions, louver air slots, 52 measured seated stud witnesses across both near LODs and downhill roof sections. An open galvanized trough under the front eave catches the projection over the entrance, falls 26 mm over 4.8 m on each side, and releases via two angled open spouts at x=±4.989 m off the plinth, clear of the steps. Seventeen vertical eave-drop witnesses and both downhill outlet sections are measured on the exact GLB. There is no closed pipe that would require assuming water can pass through a solid surface. [Rechecked physical joints](benchmark/round-4-geometry.json) check all 264 one-sided LOD1 louver faces are visible from outside, all four entry handle assemblies (181 poses each), and the physical veranda joints. The outer rafters now turn at the actual hip and overlap the roof lining by 7 mm at all 120 sampled points on the two near LODs. Their raised ties make contact while the rafters clear the lower horizontal beam. Both narrow side frame headers seat 64 mm into the wall and 9 mm into the face beam and leave 2.575 m of headroom. The architectural checks test the game asset, not code compliance or load bearing.

[Approach and step detail](render/entry-detail.png) · [Open trough and right-side outlet close-up](render/gutter-detail.png)

## Game package and transitions

| Asset | Triangles | Vertices | Material slots | GLB bytes |
|---|---:|---:|---:|---:|
| LOD0 | 14,602 | 26,706 | 1 | 1,074,736 |
| LOD1 | 3,570 | 6,392 | 1 | 276,712 |
| LOD2 | 808 | 1,528 | 1 | 84,376 |
| collision | 732 | 1,336 | 0 | 38,088 |

The unchanged Imphenzia PixPal base color and emission maps are embedded byte-for-byte, and the supplied attributes map is read and checked before deriving PBR metal/roughness. Each visual LOD contains 21,849 embedded texture bytes and uses one indexed primitive, one material, one atlas, and center-sampled palette UVs. A repeated instance reuses the uploaded texture and mesh. The ground-level pivot, GLB +Y up and front +Z-facing direction, and metric scale are shared. LOD1 keeps the outward-facing louver profiles and large roof flashing while dropping small corrugation, masonry and room detail; it retains the eave gutter. On the high-detail roof, finer corrugations model continuous metal sheets. Cooler zinc uses a brighter original atlas swatch to keep rib contrast out of saturation, without adding any texture slot. [Same-coordinate roof sRGB patches](benchmark/round-5-exact.json) show measured lighting and colour differences, not a claim of exact colour identity. LOD2 retains the stair, porch opening, hip roof, window colors, base and all main post shapes. The LOD2 eave is a closed 20-triangle fascia with a 140 mm return, a rear wall, and a visible underside. The shortest of 39 measured overlaps with the actual roof envelope is 14.78 mm. It is intentionally simplified, not a drainage simulation. It is a far-only visual asset; enter the live interior at LOD0.

Start switching around a 320 px projected longest footprint from LOD0 to LOD1, around 88 px from LOD1 to LOD2, and below about 16 px from LOD2 to the impostor. [Paired 320px](benchmark/LOD0-LOD1.png) · [Paired 88px](benchmark/LOD1-LOD2.png) · [Paired 16px](benchmark/LOD2-impostor.png) · [Smooth switch preview](benchmark/switch.gif). Minimum paired silhouette IoU for the three comparisons: **99.96%, 99.10%, 99.36%**. The low [15-degree](billboard/00.png) and high [55-degree](billboard/high/00.png) view rings have 16 azimuths each. Their camera-facing card spans 15 m around (0, 2.68, 0). Blend adjacent azimuths in premultiplied alpha. Use the separate [overhead](billboard/top.png) card looking directly down, rotate with camera yaw and keep the entrance at the bottom in its local orientation. Keep the mesh outside the supported elevation intervals; fade within the ±5° bands rather than stretching the low card into the steep view. [Low azimuth midpoint samples](benchmark/impostor-azimuth-mid.png) · [High azimuth midpoint samples](benchmark/impostor-azimuth-high.png) · [Straight overhead comparison](benchmark/impostor-overhead.png). These are offline transition checks, not a game-engine integration claim.

## 1,024-building overhead fixture

| Mode | Startup | First full frame | Fixed: median / p95 / max | Moving: median / p95 / max | Screenshot encoding |
|---|---:|---:|---:|---:|---:|
| Forced LOD0 | 126.38 | 871.23 | 632.16 / 670.50 / 676.94 | 860.02 / 915.96 / 927.69 | 162.36 |
| Automatic LOD2 | 34.74 | 93.84 | 46.39 / 51.42 / 51.56 | 61.41 / 78.65 / 80.25 | 79.28 |

Times are milliseconds, including camera setup, clear, complete draw, all RGBA pixels read back and a finish. Startup and screenshot encoding are separate. Two fresh EGL contexts rendered one uncached first frame, ten fixed frames, and ten additional moving views each. **All 42 timed frames finished within 1.000 s**. 32 × 32 nonoverlapping instances, 1920 × 1080, one true instanced draw each, complete textured geometry in forced detail. [Forced screenshot](benchmark/forced.png) · [Automatic screenshot](benchmark/auto.png) · [All timed samples, hardware, settings, bounds and input hashes](benchmark/timings.json). AMD EPYC 9V74 80-Core Processor, Linux x86-64, 5 software threads, llvmpipe (LLVM 19.1.7, 256 bits) / OpenGL ES 3.2 Mesa 25.0.7-2+deb13u1; 11.5 m pitch, 376.096 m vertical span, ≥675 rendered px in every grid cell. The forced and automatic draws submit 14,952,448 and 827,392 triangles respectively. No shadows or postprocessing. The fixed benchmark selects LOD2 automatically; no impostors substitute for forced LOD0. This is a repeated-instance fixture and a named reference runtime, not a frame-rate guarantee on another device or a mixed city.

The earlier timing measurements are retained separately in their immutable revision; the added room hardware and denser roof raise the forced-detail vertex and triangle cost. The current worst cases are **927.69 ms forced** and **93.84 ms automatic**. No prior timing value is substituted here.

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
taskset -c 0,6,7 blender -b -t 3 --factory-startup --python-exit-code 1 -P source/render.py -- orbit billboard lod shell entry rain doors
python -B source/r4_plates.py
python -B source/r5_plates.py
python -B source/r5_audit.py
python -B source/verify.py
~~~

[Exact building brief at 01:00 UTC](https://github.com/IAFahim/3D/blob/e28d8cb57d1d1be61eea13b7cb01faa55dd64106/README.md). This candidate awaits independent review. Models and assets stay on the dated branch even after approval; the main branch receives only the listing and status.
