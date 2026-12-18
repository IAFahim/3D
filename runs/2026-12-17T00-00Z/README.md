# Conch Court · Old Dhaka shophouse

17 December 2026, 00:00 UTC · Round 1 candidate. A fictional workshop and upstairs home, not a survey or a construction drawing.

![48 views around the shophouse](orbit.gif)

[Full GLB](model/LOD0.glb) · [LOD1](model/LOD1.glb) · [LOD2](model/LOD2.glb) · [Collision](model/collision.glb) · [Editable source](source/build.py) · [Cameras and hinges](cameras.json)

| View | Generated reference | Textured model |
| --- | --- | --- |
| Street | ![Front study](reference/front.png) | ![Facing the shop](render/front.png) |
| Right | ![Side study](reference/right.png) | ![Long side and drain](render/right.png) |
| Above | ![Roof study](reference/top.png) | ![Roof and open court](render/top.png) |

**How these compare.** The [generated triptych](reference/raw/ortho-sheet.png) came first. It and the three isolated source panels are retained in palette-optimized form. The generator drew the narrow roof and the two elevations at different scales. The [registration script](source/register.py) scales each *whole* panel horizontally and vertically onto the 6 × 10 m wall grid with the balcony and roof projections included. It does not repaint openings, replace views with renders, or locally deform the artwork. Width/height multipliers: 0.960/0.816 front, 0.843/0.816 right, 1.525/1.225 top. [Recorded landmarks and errors](benchmark/registration.json).

Both sides of each pair are transparent 864-square PNGs at a common 72 pixels per metre. Each right-hand image is a direct orthographic Blender render of the full GLB. At 50% opacity the silhouette intersections over union are 95.21%, 97.48% and 98.68%. These measure outlines, not exact visual equivalence. The shop shutter stops about 12 pixels higher so the passage clears a standing person. The rear stack is inset into the cornice; its centre is 13 pixels from the drawing. The head of the lightwell flares to 2.30 × 2.00 m, matching its four painted corners within 3 pixels each. A vertical camera sees the real court floor rather than the perspective brick walls suggested by the drawing. The modeled red brick, shutter blades and wooden joinery simplify painted surface wear. The rear and left façades and interiors are design inferences.

## A shop at the street, a home upstairs

| Ground floor, upper storey hidden | Upper floor, roof hidden |
| --- | --- |
| ![Ground-floor cutaway](render/ground.png) | ![Upper floor cutaway](render/upper.png) |

The front bench faces the lane. Customers enter on the right of the bench with 850 mm between the worktop and the track; family members use the separate green door. The shop continues around the court on the left. At the 150 mm plinth, the residential entrance opens into a 1.24 m landing before the first tread. Eighteen equal rises (177.8 mm), seventeen 270 mm treads, continuous handrails, an open stairwell and a guarded landing lead to a 3.35 m upper floor. A route around the back of the well reaches the living area and two balcony doors. All three corbels sit below the cantilever. The projecting slab is 950 mm from the wall to its outer edge.

The six-metre frontage is a design choice, not the width of a particular street property. Shakhari Bazaar's craft shops below living spaces are documented by the [ADB project study, p. 152](https://www.adb.org/sites/default/files/linked-documents/39298-01-ban-rp-draft.pdf#page=152) and [AIUB research](https://ajse.aiub.edu/index.php/ajse/article/download/28/23/96#page=4). [DUET's Dhaka courtyard study](https://www.duet.ac.bd/storage/journal/volume-8-issue-1-2-december-2022%2801-49%29-1678357682.pdf#page=22) informs the daylight court. This standalone study assumes a side lane and an open rear, not blocked party walls.

Opposing louvered shutters, the balcony and the open well admit daylight and air. A shallow roof fall runs toward the right and rear to a scupper and a dark hollow conductor. The central court falls to a separate grated strip. The roof is not an occupied terrace. Interior fit-out, plumbing below the floor, fittings for utilities, structural certification and compliance with local codes are outside this shell study.

The [exact-mesh checks](benchmark/physical-checks.json) test the approach, landing heights, all treads, headroom and court in the visual and collision meshes. Along 1.16 m of clear stair width the probes find at least 2.10 m of headroom. The open entry clears 830 mm including its grip. The indexed full-detail mesh has 25 pivoting leaves on top and bottom bearings. Analytic quarter-turn checks over their vertices report at least 2.87 mm of clearance on the hinge side of the jamb and 2.85 mm at the opposite stop or half meeting line. Both French doorways clear 1.10 m in the opened horizontal probe. The overhead downpipe checks go through the hollow throat. The four exported meshes have zero same-facing positive-area coplanar overlap pairs in the [triangle scan](source/checks.py); opposing construction contacts and edge touches are not overlaps.

## Game art

| Mesh | Triangles | Vertices | Slots | Embedded images (bytes) | GLB (bytes) | Draws per batch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| LOD0 | 8,582 | 16,243 | 1 | 266,581 | 907,380 | 1 |
| LOD1 | 3,262 | 6,107 | 1 | 266,581 | 510,508 | 1 |
| LOD2 | 1,704 | 3,111 | 1 | 266,581 | 391,740 | 1 |
| Collision | 1,076 | 1,869 | 0 | 0 | 52,952 | 0 |

The origin is at grade beneath the middle of the walls. GLB axes are Y up and +Z toward the street. Source XYZ to GLB is (x, z, −y); use this conversion for the recorded leaf pivots too. The static exports use a single indexed primitive to keep draw counts low. For animation, split the desired component at its mesh extras.startIndexByComponent range (index offsets, not triangle numbers), rotate at the recorded axis point about vertical, and apply the same transform to its proxy. The static collision proxy preserves the stair door group; window and balcony openings have their closed state baked into the simplified proxy. Replace those blocking panels with moving leaf proxies if the game enables balcony access. Use double-sided triangle collision. No moving game logic is embedded in the GLBs.

The [shared material](source/mesh.py) verifies the three root [CC0 PixPal](https://imphenzia.com/imphenzia-pixpal) files by hash. Each 512² atlas holds its 128² source palette at upper left, with a roughness/metal conversion from Attributes. Colour and emission samples for flat inks address texel centres. [Brick coursing](source/masonry.py) uses a tinted warm palette swatch and deterministic bond UVs rather than thousands of brick meshes or a picture of the building. All visual levels share the same three maps (3,145,728 decoded RGBA bytes once in the benchmark). [Buried contact faces](source/compact.py) are culled outside moving component boundaries.

## Screen size and transitions

LOD1 replaces individual vent blades, stone detailing and fine hardware with larger shapes. LOD2 keeps the footprint, true lightwell, steps, balcony, shop opening, bench and cornice while collapsing most window joinery. All three exported outer bounds match. Suggested handoffs by projected longest plan dimension are **320 px**, **88 px** and **16 px**. Filter the change over ±8% of each threshold in premultiplied alpha rather than snapping. The [switch preview](benchmark/switch.gif) shows all three transitions through the same camera angle. This is an offline visual test, not a game-engine integration.

| Matched switch plate | Minimum silhouette IoU, eight views |
| --- | ---: |
| [LOD0 → LOD1](benchmark/LOD0-LOD1.png) | 99.77% |
| [LOD1 → LOD2](benchmark/LOD1-LOD2.png) | 99.17% |
| [LOD2 → distant card](benchmark/LOD2-impostor.png) | 98.95% |

The 33 transparent cards are direct renders of LOD0. Each spans 14.9 m centred on GLB (0.09, 3.63, 0.38). Numbering starts at the street and moves toward the right elevation in 22.5° steps. Use the [low](billboard/00.png) ring around 13°, the [high](billboard/high/00.png) ring around 55° and the [top](billboard/top.png) near overhead, rotating that card with camera yaw. Keep the mesh between elevation bands; for example blend to a ring over the 5° on either side of its source elevation. Between azimuths blend the two nearest premultiplied-alpha cards. At the 16 px limit, the least favorable halfway comparisons against independent LOD2 views covered 85.42% at [13°](benchmark/impostor-azimuth-mid.png) and 90.06% at [55°](benchmark/impostor-azimuth-high.png). Small edges soften between neighboring views. [Overhead](benchmark/impostor-overhead.png) retained 100% silhouette with a 0.77 mean absolute RGB difference on the 0–255 scale. The 360° GIF uses 48 evenly spaced views at 19° elevation and a single palette over 4.32 seconds. [Decoded loop and view checks](benchmark/checks.json).

## Render test · 1,024 copies

Mesa EGL/OpenGL ES 3.2, Mesa 25.0.7-2+deb13u1, llvmpipe LLVM 19.1.7, five software threads on AMD EPYC 9V74. The [fixture](source/benchmark.py) uploads the shipped GLB streams, uses one indexed instanced draw for all 1,024 buildings, then reads back and synchronizes the complete 1920 × 1080 frame. Direct sun and hemispherical fill, nearest atlas filtering, 1× sampling, back-face culling, RGBA8 and depth24; no shadows or postprocessing.

| Mode | Load | First uncached | Static median / p95 / max | Moving median / p95 / max | PNG encode |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Forced LOD0](benchmark/forced.png) | 189.03 | 655.35 | 397.68 / 425.33 / 431.05 | 573.88 / 610.70 / 615.92 | 68.62 |
| [Automatic LOD2](benchmark/auto.png) | 60.52 | 123.50 | 67.22 / 84.34 / 92.40 | 124.43 / 135.21 / 135.28 | 54.73 |

All values are **milliseconds**. Each mode used a fresh EGL context without warm-up draws, then one uncached overhead frame, ten static repeats and ten changing views. Camera setup through full readback and finish was timed; load and encoding are separate. All 42 frames came in under one second. The 32 × 32 grid has 12.7 m centres; vertical span 415.3408 m, bounds (−200.015, 0, −202.015) to (200.024, 7.4, 202.800) m. Both straight-down views contain 1,024 occupied cells with at least 462 covered pixels each. At 28.90 px per building, the automatic mode submitted 1,744,896 triangles instead of 8,787,968. No billboard was used. [Raw timings and exact model hashes](benchmark/timings.json). This is the repeated-instance test on the stated computer, not a mixed-district result, a real-time FPS claim or a guarantee on other hardware.

## Reproduce

From this run folder in a checkout with the three original root textures. Python 3.12 with NumPy and Pillow, Blender 4.3.2 with Cycles and the glTF importer, ImageMagick 7, EGL and GLES3. Work in a copy to keep the original benchmark evidence intact.

~~~sh
python -B source/build.py
python -B source/register.py
python -B source/checks.py
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true python -B source/benchmark.py
for jobs in "checks ortho" "plans" "billboard" "orbit" "lod"; do
  blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- $jobs
done
python -B source/verify.py
~~~

COURT_INTERMEDIATES may be set to an existing absolute scratch folder for the generated frames and switch samples. The checker validates the source atlas inputs, GLB topology probes and sampled clearances, actual model hashes versus timings, true alpha, transition comparisons, and 48 distinct decoded orbit frames. [Pinned brief](https://github.com/IAFahim/3D/blob/0bae4ada27dccc8e3053b9529d013cb1208bb16a/README.md) · [File manifest](SHA256SUMS)
