# Delta · Four-post do-chala

**16 December 2026 · 22:00 UTC** · An invented coastal Bangladesh homestead study, not a survey or a construction drawing.

![48 rendered views around the finished shell](orbit.gif)

[Full model](model/LOD0.glb) · [Reduced](model/LOD1.glb) · [Distant](model/LOD2.glb) · [Collider](model/collision.glb) · [Editable geometry](source/build.py) · [Camera rig](cameras.json)

## Elevations

| View | Generated reference | Modeled in 3D |
|---|---|---|
| Front | ![Generated front](reference/front.png) | ![Rendered front](render/front.png) |
| Right | ![Generated right](reference/right.png) | ![Rendered right](render/right.png) |
| Top | ![Generated roof](reference/top.png) | ![Rendered roof](render/top.png) |

All six panels are transparent 810 × 810 PNGs. Each model view is a direct Blender Cycles import of the same textured GLB at 90 px/m. The generated triptych was split, scaled and padded per panel using [these explicit transforms](source/register.sh). It did not arrive at a common pixel scale. There is no tracing over the 3D render, no reprojected reference texture, and no local warping of the drawing.

**Differences to judge.** The illustration tapers the ridge in front, shows some veranda floor in elevation and implies slightly different eave depths in plan. This model keeps two straight pitches consistent with the gable, a horizontal ridge and a distinct lean-to; a true level camera cannot show the upper face of a horizontal floor. At 50% alpha the silhouette intersection/union is 91.2% front, 85.1% right and 96.2% overhead. The right wall starts about 27 px farther forward than in the drawing; the front sill is about 28 px lower. The three quarter and reverse views are inferred, not additional generated references. The palette models the material families rather than reproducing every stain in the illustration.

## How it fits together

![Roof and veranda frame removed to reveal the floor, six windows and entrance](render/shell.png)

The 7.20 × 5.40 m room sits on a 0.51 m plinth. Three 170 mm rises and 300 mm treads lead onto a 1.65 m deep veranda. The 2 m stair sits between the two middle posts, with 2.848 m clear between their inner faces. Headroom below the beam is 2.21 m. Behind a pair of inward-opening timber leaves, the framed opening is 1.41 m wide × 2.025 m high. A 0.71 m swing arc per leaf fits inside the unpartitioned 6.92 × 5.12 m room. Opposed banks of inclined louvers provide ventilation and indirect daylight; no glazed windows or artificial lights are assumed. Two courtyard windows and one left gable window mirror the front and right. This is a single room within a family compound, not a house plan with kitchen and sanitation inside it.

The gable sheds to front and rear. At the front it overlaps the lower pitch by 0.29 m; the lean-to falls 455 mm over 1.725 m, spilling past the posts. These are drip edges, not concealed gutters. The twin doors are shown shut in the static asset. The separate triangle collider includes the shut door as a named index group: disable that group only if the game opens the leaves. It is not a door animation, code certification, flood elevation assessment or cyclone rating.

Architecture references: [Banglapedia, Rural Architecture](https://en.banglapedia.org/index.php?title=Architecture,_Rural) and [Standard guideline for rural housing in disaster-prone areas of Bangladesh, p. 65](https://www.hbrcbd.org/wp-content/uploads/2023/12/standard_guideline_for_rural_housing_in_disaster_prone_areas_bangladesh1.compressed_0.pdf). The raised base, tin, masonry and open veranda inform the study; proportions and color choices are specific to this design.

## Game package

| Asset | Triangles | Vertices | Material slots | Embedded texture bytes | GLB bytes | Draws per batch |
|---|---:|---:|---:|---:|---:|---:|
| LOD0 | 7,096 | 13,942 | 1 | 21,849 | 568,652 | 1 |
| LOD1 | 1,628 | 3,032 | 1 | 21,849 | 143,056 | 1 |
| LOD2 | 622 | 1,100 | 1 | 21,849 | 67,460 | 1 |
| Collision | 216 | 396 | 0 | 0 | 11,804 | 0 |

One indexed primitive per visual mesh. GLB axes are Y up, +Z facing the door; origin on grade beneath the enclosed room's center. Use double-sided collision triangles for the separate static proxy. The [PixPal CC0](https://imphenzia.com/imphenzia-pixpal) base color and emission PNGs are embedded verbatim. Attributes R/G are adapted to glTF metallic/roughness in [mesh.py](source/mesh.py), with nearest sampling at texel centers and linear vertex tints. The chosen daylight inks are non-emissive. All three LODs share the same maps; the reference runtime uploads one 196,608-byte decoded RGBA set per scene.

Use longest projected footprint as a starting size rule. At 320 px simplify the folded sheet, brick courses, shutters and joinery; at 88 px retain the massing, stair, posts, door and shutter shapes. Below 16 px, use the [eight-view impostor](billboard/00.png) at 45° intervals from front toward right, cut from the LOD0 render at 13° elevation. Its card spans 12 m and centers on GLB (0, 2.13, 0.83); blend adjacent angles rather than snapping. Use [overhead](billboard/top.png) near the vertical, keeping the stairs at the bottom and matching camera yaw. For oblique elevations outside the bake range, retain LOD2.

[320 px](benchmark/LOD0-LOD1.png) · [88 px](benchmark/LOD1-LOD2.png) · [16 px](benchmark/LOD2-impostor.png) · [Filtered switch preview](benchmark/switch.gif)

In the paired strips the first row is the closer representation; the row beneath it is the cheaper one. Minimum silhouette overlap in eight directions was 99.79%, 99.14% and 97.33%, respectively. Fine ribs and brick courses disappear at the first switch. The motion preview demonstrates filtered, premultiplied, smoothstep blending across ±8% of each threshold at 45°; its three panes show the three thresholds simultaneously. It is an offline transition test, not an engine integration. Avoid an abrupt switch or subpixel metal ridges on distant assets; the fixed benchmark below deliberately leaves forced LOD0 unfiltered at all distances.

## 1,024-instance render fixture

| Mode | Load | First | Static median / p95 / max | Moving median / p95 / max | Encode |
|---|---:|---:|---:|---:|---:|
| [Forced LOD0](benchmark/forced.png) | 198.34 | 515.65 | 324.42 / 369.89 / 381.81 | 418.00 / 495.82 / 511.23 | 109.47 |
| [Automatic LOD2](benchmark/auto.png) | 42.55 | 104.15 | 39.48 / 41.49 / 41.61 | 53.10 / 55.19 / 55.70 | 84.26 |

All times are **milliseconds**. Each mode uses a fresh offscreen EGL context, one uncached first frame, ten fixed views, then ten moving views. Timed from camera setup and clear to synchronous, complete RGBA readback and finish, excluding startup and encoding. All 42 frames met 1,000 ms here. This is one repeated asset, **not** real-time FPS, a mixed district, or a performance guarantee for other hardware. LOD1 is one primitive but was not selected in this fixed camera benchmark.

- AMD EPYC 9V74, Linux x86-64, five llvmpipe software threads, LLVM 19.1.7, Mesa 25.0.7-2+deb13u1, OpenGL ES 3.2. RGBA8, depth24, one sample, back-face culling, nearest palette filtering, direct sun and hemispherical fill, no shadows or postprocessing. [Actual runtime and shaders](source/benchmark.py).
- 1920 × 1080 overhead orthographic, 310.688 m vertical span, 32 × 32 cells on 9.5 m centers, all in view. GLB scene bounds (−151.267, 0, −150.258) to (151.267, 4.784, 152.514) m. All 1,024 cells had at least 696 covered pixels. Each instance spans 28.75 px. One real indexed instanced draw per frame, 7,266,304 triangles forced or 636,928 automatic. No billboards used in these timings.
- [Every timing, driver, input hash and count](benchmark/timings.json) · [Mesh, camera-pair, orbit and transition checks](benchmark/checks.json). The orbit advances 7.5° × 48, 4.32 s, no duplicate final frame. Decoded seam difference is 10.16/255 versus 7.60–11.89 for the remaining steps.

## Rebuild

From this dated directory in a checkout with the three unmodified repository-root PixPal maps. Python 3.12, NumPy 2.3.5, Pillow, Blender 4.3.2 with glTF importer, EGL and GLES3. The existing generated panels are inputs, not outputs of the renderer. The optional registration script takes the original uncut PNG and checks its SHA-256. The building source is parametric Python; no proprietary editor or external texture URLs are required.

~~~sh
python -B source/build.py
blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- checks ortho billboard orbit lod shell
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true python -B source/benchmark.py
python -B source/verify.py
~~~

Run in a copy to retain the recorded timings. Set DELTA_INTERMEDIATES to an absolute scratch path before the render and verification commands to keep working frames outside the checkout. Model generation checks all three map digests; verification inspects triangle winding, UV centers, texture bytes, alpha, GLB hashes against timed inputs, the decoded GIF loop and 24 LOD comparisons.

[Starting brief](https://github.com/IAFahim/3D/blob/4f155c11d0af9709de082ca6cf0f758f8acb7642/README.md) · [1,024-instance amendment applied to this run](https://github.com/IAFahim/3D/blob/84fea4320adf0e4c8533ee1b7838e1799faa6325/README.md)
