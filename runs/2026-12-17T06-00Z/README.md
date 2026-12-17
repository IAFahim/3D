# Barind Courtyard House · Rajshahi

17 December 2026 · 06:00 UTC · Round 1 candidate, not approved. [Production brief](https://github.com/IAFahim/3D/blob/d11584ebf210e3d67bb0a0cd2fbf3972539ea9b7/README.md)

![A full turn around the earthen courtyard room](orbit.gif)

[Editable Blender scene](model/Barind.blend) · [Game mesh](model/LOD0.glb) · [Moving entry](model/interactive.glb) · [Collision](model/collision.glb) · [Moving collision](model/interactive-collision.glb) · [Checksums](SHA256SUMS)

A fictional living and sleeping room facing a shared courtyard, not the whole compound. Cooking, washing and the court itself are outside this asset. A burnt-brick plinth supports the ochre earthen walls; four timber posts carry the verandah beam below a corrugated two-pitch roof. The raised entry faces the court, with teal louvers on opposing walls. The material and layout study draws on [Rajshahi huts](https://pdfs.semanticscholar.org/9fbb/65809998de47428f92ead952eb14e3c143f8.pdf) and [Alponagram vernacular construction](https://eprints.utm.my/107797/1/ShafiqueRahman2023_AStudyofVernacularBuildingMaterialsinBangladesh.pdf). This is game geometry, not a survey, code review or structural design.

## From reference to mesh

| Independent generated reference | Matched LOD0 render |
|---|---|
| ![Front reference](reference/front.png) | ![Front GLB](render/front.png) |
| ![Right reference](reference/right.png) | ![Right GLB](render/right.png) |
| ![Roof reference](reference/top.png) | ![Roof GLB](render/top.png) |

The [original transparent sheet](reference/generated-orthographic-atlas.png) predates the mesh. [Calibration](reference/calibrate.py) straightens the front pitch taper and registers landmarks with piecewise, nonuniform resampling. No mesh renders substitute for targets. All three transparent pairs are 864 × 648, 72 px/m. [Cameras](cameras.json): Blender X right, Y rear, Z up; glTF (X,Z,−Y). Front from −Y, side from +X, plan from +Z with front down; origin x432, elevation ground y524, plan origin y324. Renders use re-imported GLBs and Cycles. The orbit uses 48 distinct 7.5° views, 90 ms each. End-to-start mean change 11.02 against 8.89–12.40 between other frames.

[Coverage checks](benchmark/checks.json) use alpha ≥128. Silhouette IoU is 97.29% front, 95.55% right, 98.37% plan; mean absolute RGB differences on common coverage are 25.61, 14.65, 25.18 on 0–255. [Landmarks](benchmark/landmarks.json) below are inclusive pixel ranges from alpha and teal segmentation, not claims of exact identity.

| Landmark | Reference | Render |
|---|---|---|
| Entry frame x / y | 390–473 / 333–481 | 390–473 / 331–485 |
| Left opening x / y | 225–285 / 347–428 | 224–285 / 346–428 |
| Right opening x / y | 582–641 / 347–427 | 578–639 / 346–428 |
| Gable opening x / y | 433–502 / 342–427 | 433–502 / 341–427 |
| Gable ridge / base y | 215 / 523 | 216 / 523 |
| Gable eave tips x | 228–643 | 230–633 |
| Roof depth y, above left bay | 120–523 | 122–525 |
| Exposed stair width x | 385–478 | 387–476 |
| Median louver pitch | 8 px | 8 px |

The mesh uses symmetric eaves and equal stair runs. In the drawing three tread bands are visible overhead; at true scale the roof conceals the upper tread and leaves two exposed. All three rises are visible from the side. The roof also hides the room, verandah and doorway in plan. Each window has ten pitched timber blades, 105 mm spacing front and rear, 110 mm on gables. The clean palette simplifies mottled plaster, aged tin and brick weathering. Straight pull handles replace the painted loops; projecting lintels and drips are explicit.

## Entry and shelter

![Roof and upper timber hidden to show the opened room](render/cutaway.png)

| Closed | 45° | 90° |
|---|---|---|
| ![Closed entry](render/door-closed.png) | ![Partly open](render/door-half.png) | ![Fully open](render/door-open.png) |

The 8.64 × 5.60 m roof rises to 4.287 m. The 8 × 5 m plinth meets three 1.26 m wide, 175 mm high, 300 mm deep steps, reaching 3.409 m forward of center. The verandah is 1.23 m deep. Inside the 240 mm walls the clear room is 7.42 × 3.29 m. Both slopes drain outwards beyond the plinth; the unguttered front drip is 1.53 m beyond the door and the outer steps can get wet. Oblique ray tests check open air paths through all six louver sets at full detail, not ventilation rates or wind-driven rain.

The packed scene has 20 separately editable groups. The entry opens inward and closes on frames 1/25/49 at 24 fps. For interaction use the two matching animated GLBs, not the fixed closed LODs; hold them at 1 s to walk through. The interactive visual uses three draws. The collision meshes are simplified triangle proxies; use the fixed shell and two separate kinematic leaves, not one convex hull across the opening.

[Clearance](benchmark/clearance.json) covers the full leaf including pulls and pivot pins. At 361 samples per leaf across 90°, swept vertex bounds include an allowance of radius × 0.125° in radians (≤1.048 mm). Remaining LOD0 minimum centerline margin per leaf is 1.65 mm and jamb margin 4.33 mm. Pins seat at floor and head. Open width between pulls is 776 mm. Checks include a 740 × 2,065 mm clear walking envelope, 75 step support rays and 21 floor/head rays per mesh. [Geometry](benchmark/geometry.json) reports no positive-area same-facing coplanar overlaps. The [reopened Blender scene](benchmark/edit-proof.png) is also checked against the GLB front view.

## Runtime package

| Mesh | Triangles | Vertices | Materials / visual draws | GLB bytes |
|---|---:|---:|---:|---:|
| [LOD0](model/LOD0.glb) | 7,882 | 14,686 | 1 / 1 | 600,564 |
| [LOD1](model/LOD1.glb) | 1,460 | 2,744 | 1 / 1 | 132,080 |
| [LOD2](model/LOD2.glb) | 740 | 1,324 | 1 / 1 | 76,604 |
| [Collision](model/collision.glb) | 740 | 1,324 | 0 / 0 | 37,640 |

Static visual meshes each embed 21,850 texture bytes. [Material code](source/mesh.py) pins all three supplied 128² PixPal files, embeds BaseColor and Emission unchanged, and packs Attributes as ORM (white occlusion, roughness byte 234 − 0.27G, metal byte 0.36R; no scrolling). Nearest-filtered UVs at texel centers plus linear vertex tint keep palette edges clean. The detailed bond uses split faces rather than brick boxes. LOD1 removes individual ribs, blade geometry, pulls and bond; LOD2 simplifies windows and omits interior rafters.

Switch by projected longest footprint at [320 px](benchmark/LOD0-LOD1.png), [88 px](benchmark/LOD1-LOD2.png) and [16 px](benchmark/LOD2-impostor.png). Worst silhouette IoU across eight angles at these cuts: 99.84%, 99.93%, 98.57%. [Offline transition test](benchmark/switch.gif) blends premultiplied coverage with smoothstep over ±8%. The [billboard](billboard/) has 16 azimuths per ring at 15° and [55°](billboard/high/) elevation, plus [top](billboard/top.png). Each is a transparent 208² card covering 11.7 m, centered on glTF (0,1.95,0). Angle zero is front; +90° is right. Blend adjacent yaw cells, rotate top in plane for yaw, and keep LOD2 outside ±5° of supported elevations. Worst midpoint IoU at 16 px: [88.33% low](benchmark/impostor-azimuth-mid.png), [90.81% high](benchmark/impostor-azimuth-high.png), [100% overhead](benchmark/impostor-overhead.png). These are offline assets and switch tests, not a shipped engine controller.

## 1,024 visible buildings · 32 × 32

[Raw repeated timings](benchmark/timings.json) · [Mixed timings](benchmark/mixed.json). Wall milliseconds, 1920 × 1080. Each row starts with a fresh EGL setup and no pre-draw, then one uncached overhead frame, ten fixed frames and ten distinct moving frames (tilt 4–8.95°, yaw 1–4.6°). Camera, clear, actual instanced draws, full RGBA readback and finish are timed; setup/upload and PNG encoding reported separately. No reused frame. All 84 measured frames took less than one second here.

| Screenshot | Setup | First | Fixed median / p95 / max | Moving median / p95 / max | Encode |
|---|---:|---:|---:|---:|---:|
| [Repeated full](benchmark/forced.png) | 214.29 | 586.62 | 351.79 / 395.96 / 418.45 | 631.74 / 766.97 / 856.25 | 55.96 |
| [Repeated auto](benchmark/auto.png) | 34.85 | 103.35 | 39.79 / 41.03 / 41.41 | 61.59 / 82.47 / 83.22 | 54.34 |
| [Mixed full](benchmark/mixed-forced.png) | 125.02 | 529.76 | 354.18 / 465.14 / 543.86 | 557.81 / 703.97 / 756.32 | 65.24 |
| [Mixed auto](benchmark/mixed-auto.png) | 77.13 | 111.21 | 50.59 / 138.06 / 207.23 | 79.69 / 104.10 / 118.44 | 64.53 |

Linux AMD EPYC 9V74, software llvmpipe LLVM 19.1.7 256-bit, Mesa 25.0.7-2+deb13u1 GLES 3.2, RGBA8 depth24, no MSAA, backface culling, fixed PBR approximation without shadows. Not a device or frame-rate guarantee. Auto chose LOD2, never cards. Repeated: 9.9 m pitch, 323.7696 m vertical span, ≥530 covered pixels per cell, one draw submitting 8,071,168 / 757,760 triangles. Mixed: 342 Barind, 341 Delta and 341 Conch, 12.7 m pitch, 415.3408 m span, ≥314 pixels per cell, three draws submitting 8,705,428 / 1,044,882 triangles. Counts use the uncropped overhead alpha buffer.

## Rebuild

In a writable copy of this run, with the three repository textures two levels up, Python 3.12.16, NumPy 2.3.5, Pillow 13, Blender 4.3.2 and the EGL runtime above:

```sh
sha256sum -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1 BARIND_INTERMEDIATES="$(mktemp -d)" OPENBLAS_NUM_THREADS=1
python source/build.py
python source/audit.py --report
blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- ortho checks orbit billboard lod edit entry
cp "$BARIND_INTERMEDIATES/edit-proof.png" benchmark/
python source/clearance.py
python source/landmarks.py
export LP_NUM_THREADS=6 MESA_SHADER_CACHE_DISABLE=true
taskset -c 0,1,5,6,7,8 python source/benchmark.py
python source/verify.py
```

Adjust CPU affinity on other systems. Renders, Blender metadata and timings may vary. For the mixed rerun, populate an external directory with [these exact GLB hashes](source/mixed-pins.json) for LOD0–2 in subdirectories [delta](https://github.com/IAFahim/3D/tree/77ed413fa01788c7dfb0f67127354f13f5a4e2b7/runs/2026-12-16T22-00Z/model) and [conch](https://github.com/IAFahim/3D/tree/868cfac0636e534ff9d4521d77008e8b3e60a714/runs/2026-12-17T00-00Z/model), repeat the benchmark command with `--mixed-dir /path/to/directory`, then verify. No previous model is bundled.
