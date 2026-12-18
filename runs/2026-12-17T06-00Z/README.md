# Barind Courtyard House · Rajshahi

17 December 2026 · 06:00 UTC · Round 4 candidate, not approved. [Production brief](https://github.com/IAFahim/3D/blob/d11584ebf210e3d67bb0a0cd2fbf3972539ea9b7/README.md)

![A full turn around the earthen courtyard room](orbit.gif)

[Editable Blender scene](model/Barind.blend) · [Game mesh](model/LOD0.glb) · [Moving entry](model/interactive.glb) · [Collision](model/collision.glb) · [Moving collision](model/interactive-collision.glb) · [Checksums](SHA256SUMS)

A fictional living and sleeping room facing a shared courtyard, not the whole compound. Cooking, washing and the court itself are outside this asset. A burnt-brick plinth supports the ochre earthen walls; four timber posts carry the verandah beam below a corrugated two-pitch roof. The raised entry faces the court, with teal louvers on opposing walls. The material and layout study draws on [Rajshahi huts](https://pdfs.semanticscholar.org/9fbb/65809998de47428f92ead952eb14e3c143f8.pdf) and [Alponagram vernacular construction](https://eprints.utm.my/107797/1/ShafiqueRahman2023_AStudyofVernacularBuildingMaterialsinBangladesh.pdf). This is game geometry, not a survey, code review or structural design.

## From reference to mesh

| Independent generated reference | Matched LOD0 render |
|---|---|
| ![Front reference](reference/front.png) | ![Front GLB](render/front.png) |
| ![Right reference](reference/right.png) | ![Right GLB](render/right.png) |
| ![Roof reference](reference/top.png) | ![Roof GLB](render/top.png) |

The [original transparent sheet](reference/generated-orthographic-atlas.png) predates the mesh. [Calibration](reference/calibrate.py) straightens the front pitch taper and re-registers the generated eaves, footing and stair planes with piecewise, nonuniform resampling. All pixels derive from the unchanged sheet. No mesh renders substitute for targets. All three transparent pairs are 864 × 648, 72 px/m. [Cameras](cameras.json): Blender X right, Y rear, Z up; glTF (X,Z,−Y). Front from −Y, side from +X, plan from +Z with front down; origin x432, elevation ground y524, plan origin y324. Renders use re-imported GLBs and Cycles. The orbit uses 48 distinct 7.5° views, 90 ms each. End-to-start mean change 11.01 against 8.88–12.38 between other frames.

[Coverage checks](benchmark/checks.json) use alpha ≥128. Silhouette IoU is 99.39% front, 98.24% right, 99.34% plan; mean absolute RGB differences on common coverage are 24.73, 13.20, 25.22 on 0–255. [Landmarks](benchmark/landmarks.json) below are inclusive pixel ranges from alpha and teal segmentation, not claims of exact identity.

| Landmark | Reference | Render |
|---|---|---|
| Entry frame x / y | 390–473 / 333–484 | 390–473 / 331–485 |
| Left opening x / y | 225–285 / 347–428 | 224–285 / 346–428 |
| Right opening x / y | 582–641 / 347–427 | 578–639 / 346–428 |
| Gable opening x / y | 433–502 / 342–427 | 433–502 / 342–427 |
| Gable ridge / base y | 216 / 523 | 216 / 523 |
| Gable eave tips x | 228–633 | 230–633 |
| Eave top y at side pixels x233, x630 | 310, 310 | 309, 309 |
| Front base y at x150, x432, x704 | 523, 523, 523 | 523, 523, 523 |
| Side tread top y at x196, x218, x241 | 511, 499, 486 | 511, 499, 486 |
| Roof depth y, above left bay | 122–525 | 122–525 |
| Exposed stair width x | 387–476 | 387–476 |
| Front nosing peaks y | 486, 499, 512 | 487, 499, 512 |
| Side timber cheek band y | 311–321 | 311–321 |
| Median louver pitch | 8 px | 8 px |

The original illustration gave the front stair a different grade from the plinth, showed three exposed tread bands from above, and gave the side roof unequal eaves. The calibration projects a level grade, three equal rises and symmetric pitches at 72 px/m. It omits one extra painted front nosing band rather than creating a fourth rise. In the plan image, the eave covers the upper tread along with the whole room, veranda and doorway; the two visible painted bands come from the lower two on the original sheet. See the [tread close-up](render/tread-detail.png). Each window has ten pitched blades, 105 mm spacing front and rear, 110 mm on gables. A clean palette simplifies mottled plaster, aged tin and brick weathering; frame and sill colors differ slightly from the drawing.

[Façade at 3×](benchmark/facade.png) compares the reference above with the re-imported GLB below. Each lintel sits flush with the plaster and spans the full 240 mm wall depth, with 160 mm height and 150 mm bearing on both jambs. [Checks](benchmark/facade.json) confirm all 84 seat samples across seven openings. Above the three visible windows and the door, local green-channel contrast against the wall is within two levels of the reference. Bevels on both sides of each door leaf define the recessed panels without changing the swing envelope. The eight sampled vertical panel edges land within two pixels of their targets; mean absolute contrast error is 6.88 on a 0–255 scale.

## Entry and shelter

![Roof and upper timber hidden to show the opened room](render/cutaway.png)

| Closed | 45° | 90° |
|---|---|---|
| ![Closed entry](render/door-closed.png) | ![Partly open](render/door-half.png) | ![Fully open](render/door-open.png) |

The 8.64 × 5.60 m roof rises to 4.287 m. The 8 × 5 m plinth meets three 1.26 m wide, 175 mm high, 300 mm deep steps, reaching 3.409 m forward of center. The verandah is 1.23 m deep. Inside the 240 mm walls the clear room is 7.42 × 3.29 m. Both slopes drain outwards beyond the plinth; the unguttered front drip is 1.53 m beyond the door and the outer steps can get wet. Oblique ray tests check open air paths through all six louver sets at full detail, not ventilation rates or wind-driven rain.

The packed scene has 24 separately editable groups. The inward door leaves have paired brass ring pulls and recessed timber panels. Externally rebated stops close the side jamb gaps without crossing the swing. The entry opens inward at 90°/s, then closes at the same speed. Blender uses linear hinge keys on frames 1, 25 and 49 at 24 fps; the GLBs sample the same motion at 96 Hz with glTF LINEAR quaternion tracks. [Three-quarter-open](render/door-three-quarter.png) has the same decoded pixels as [that angle on the return stroke](render/door-return-three-quarter.png). For interaction use the two matching animated GLBs, not the fixed closed LODs; hold them at 1 s to walk through. The interactive visual uses three draws. Use the fixed shell and two separate kinematic leaves, not one convex hull across the opening. The matching collision leaves include the co-moving pull envelopes; the aperture is not sized from the bare door slabs.

[Entry parity](benchmark/entry-parity.json) reopens all three files in Blender and tests 103 poses across the opening and closing strokes, including fractional frames. Maximum angle error: 0.000015°. Editable and visible opening widths differ by at most 0.00032 mm; the collision proxy differs by up to 4.25 mm across the stroke. At 0.75 s and 1.25 s all three are at 67.5°: the two visual openings are 513.50 mm and the collision opening is 509.71 mm. At 0.25 s and 1.75 s both visuals are 50.31 mm and collision is 48.46 mm. Every visibility ray from the front at x = 0.29 m and z = 1 m agrees in all three; it is blocked at these in-between times and clear at full open.

[Clearance](benchmark/clearance.json) covers the full leaf including pulls and pivot pins. For 361 samples per leaf through 90°, radius × 0.125° in radians bounds each inter-sample displacement (≤1.051 mm including collision). The visual minimum margins are 1.28 mm at the centerline, 3.50 mm against the jamb and 8.50 mm against the stop. Pins seat at floor and head. At 90° the clear aperture is 831.61 mm visually and 830.00 mm in the proxy. A continuous 740 × 2,065 mm envelope clears at center and at both ±40 mm offsets. Checks cover the stops with 24 lateral sightline rays, stairs with 75 support rays, and the route with 21 floor/head rays per mesh.

Two 150 mm porch cheek beams bear between the transverse post beam and the earthen walls. All 18 bearing rays verify both ends, with a reference-matched thickness in side view. The [gable detail](render/gable-detail.png) shows the slope-cut timber laths bearing into the side wall and meeting the roof underside. All 120 seating rays confirm contact. Each corrugated roof pitch is a closed, consistently wound shell, including the profile behind the ridge cap: zero unpaired edges, Euler characteristic two and positive volume. [Geometry](benchmark/geometry.json) reports no positive-area same-facing coplanar overlaps. The [reopened Blender scene](benchmark/edit-proof.png) is independently checked against the GLB front view.

## Runtime package

| Mesh | Triangles | Vertices | Materials / visual draws | GLB bytes |
|---|---:|---:|---:|---:|
| [LOD0](model/LOD0.glb) | 10,630 | 18,818 | 1 / 1 | 765,948 |
| [LOD1](model/LOD1.glb) | 1,532 | 2,884 | 1 / 1 | 137,664 |
| [LOD2](model/LOD2.glb) | 788 | 1,424 | 1 / 1 | 80,568 |
| [Collision](model/collision.glb) | 836 | 1,520 | 0 / 0 | 42,996 |

Static visual meshes each embed 21,850 texture bytes. [Material code](source/mesh.py) pins all three supplied 128² PixPal files, embeds BaseColor and Emission unchanged, and packs Attributes as ORM (white occlusion, roughness byte 234 − 0.27G, metal byte 0.36R; no scrolling). Nearest-filtered UVs at texel centers plus linear vertex tint keep palette edges clean. The detailed bond uses split faces rather than brick boxes. LOD1 removes individual ribs, blade geometry, pulls and bond; LOD2 simplifies windows and omits interior rafters.

Switch by projected longest footprint at [320 px](benchmark/LOD0-LOD1.png), [88 px](benchmark/LOD1-LOD2.png) and [16 px](benchmark/LOD2-impostor.png). Worst silhouette IoU across eight angles at these cuts: 99.84%, 99.98%, 98.57%. [Offline transition test](benchmark/switch.gif) blends premultiplied coverage with smoothstep over ±8%. The [billboard](billboard/) has 16 azimuths per ring at 15° and [55°](billboard/high/) elevation, plus [top](billboard/top.png). Each is a transparent 208² card covering 11.7 m, centered on glTF (0,1.95,0). Angle zero is front; +90° is right. Blend adjacent yaw cells, rotate top in plane for yaw, and keep LOD2 outside ±5° of supported elevations. Worst midpoint IoU at 16 px: [88.33% low](benchmark/impostor-azimuth-mid.png), [90.81% high](benchmark/impostor-azimuth-high.png), [100% overhead](benchmark/impostor-overhead.png). These are offline assets and switch tests, not a shipped engine controller.

## 1,024 visible buildings · 32 × 32

[Raw repeated timings](benchmark/timings.json) · [Mixed timings](benchmark/mixed.json). Wall milliseconds, 1920 × 1080. Each row starts with a fresh EGL setup and no pre-draw, then one uncached overhead frame, ten fixed frames and ten distinct moving frames (tilt 4–8.95°, yaw 1–4.6°). Camera, clear, actual instanced draws, full RGBA readback and finish are timed; setup/upload and PNG encoding reported separately. No reused frame. All 84 measured frames took less than one second here.

| Screenshot | Setup | First | Fixed median / p95 / max | Moving median / p95 / max | Encode |
|---|---:|---:|---:|---:|---:|
| [Repeated full](benchmark/forced.png) | 100.77 | 525.59 | 433.66 / 696.35 / 721.03 | 564.38 / 830.06 / 856.83 | 55.30 |
| [Repeated auto](benchmark/auto.png) | 34.75 | 100.42 | 42.30 / 42.95 / 42.98 | 67.55 / 73.85 / 74.57 | 60.28 |
| [Mixed full](benchmark/mixed-forced.png) | 251.32 | 572.94 | 367.23 / 538.92 / 556.74 | 533.10 / 688.75 / 708.25 | 67.84 |
| [Mixed auto](benchmark/mixed-auto.png) | 78.27 | 368.80 | 63.36 / 77.25 / 79.89 | 91.27 / 111.42 / 118.66 | 91.53 |

Linux AMD EPYC 9V74, software llvmpipe LLVM 19.1.7 256-bit, Mesa 25.0.7-2+deb13u1 GLES 3.2, RGBA8 depth24, no MSAA, backface culling, fixed PBR approximation without shadows. Not a device or frame-rate guarantee. Auto chose LOD2, never cards. Repeated: 9.9 m pitch, 323.7696 m vertical span, ≥530 covered pixels per cell, one draw submitting 10,885,120 / 806,912 triangles. Mixed: 342 Barind, 341 Delta and 341 Conch, 12.7 m pitch, 415.3408 m span, ≥314 pixels per cell, three draws submitting 9,645,244 / 1,061,298 triangles. Counts use the uncropped overhead alpha buffer.

## Rebuild

In a writable copy of this run, with the three repository textures two levels up, Python 3.12.16, NumPy 2.3.5, Pillow 13, Blender 4.3.2 and the EGL runtime above:

```sh
sha256sum -c SHA256SUMS
export PYTHONDONTWRITEBYTECODE=1 BARIND_INTERMEDIATES="$(mktemp -d)" OPENBLAS_NUM_THREADS=1
python source/build.py
python source/audit.py --report
HOME=/ blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- ortho checks orbit billboard lod edit entry details
cp "$BARIND_INTERMEDIATES/edit-proof.png" benchmark/
python source/clearance.py
python source/landmarks.py
python source/facade.py
HOME=/ blender -b -t 1 --factory-startup --python-exit-code 1 -P source/parity.py
export LP_NUM_THREADS=6 MESA_SHADER_CACHE_DISABLE=true
taskset -c 0,1,5,6,7,8 python source/benchmark.py
python source/verify.py
```

Adjust CPU affinity on other systems. Renders, Blender metadata and timings may vary. For the mixed rerun, populate an external directory with [these exact GLB hashes](source/mixed-pins.json) for LOD0–2 in subdirectories [delta](https://github.com/IAFahim/3D/tree/77ed413fa01788c7dfb0f67127354f13f5a4e2b7/runs/2026-12-16T22-00Z/model) and [conch](https://github.com/IAFahim/3D/tree/868cfac0636e534ff9d4521d77008e8b3e60a714/runs/2026-12-17T00-00Z/model), repeat the benchmark command with `--mixed-dir /path/to/directory`, then verify. No previous model is bundled.
