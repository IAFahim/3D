# Delta · Four-post do-chala

**16 December 2026 · 22:00 UTC · Round 5 candidate** · An invented coastal Bangladesh homestead study, not a survey or a construction drawing.

![48 rendered views around the finished shell](orbit.gif)

[Full model](model/LOD0.glb) · [Reduced](model/LOD1.glb) · [Distant](model/LOD2.glb) · [Collider](model/collision.glb) · [Editable geometry](source/build.py) · [Camera rig](cameras.json)

## Elevations

| View | Generated reference | Modeled in 3D |
|---|---|---|
| Front | ![Generated front](reference/front.png) | ![Rendered front](render/front.png) |
| Right | ![Generated right](reference/right.png) | ![Rendered right](render/right.png) |
| Top | ![Generated roof](reference/top.png) | ![Rendered roof](render/top.png) |

All three reference and three matched render panels are transparent 810 × 810 PNGs. Each model view is a direct Blender Cycles import of the same textured GLB at 90 px/m. The [Round 2 triptych](reference/raw/ortho-sheet.png) was generated with the Round 1 model elevations as visual guidance. It is generated art, not an independent survey, a reused model render, or a texture on the GLB. [Registration](source/register.py) finds one uniform scale and XY translation per panel, with no separate X/Y scaling or local warps. [Every annotated landmark and fit residual](benchmark/registration.json) is retained.

The triptych front is retained; the [right](reference/raw/right.png) and [top](reference/raw/top.png) were independently regenerated with their own matching Round 1 model view as conditioning to remove composition drift from the strip. They are not the render files. At 50% alpha, intersection/union is 97.88% front (4.28 px landmark RMS), 98.61% right (2.43 px landmark RMS), 99.52% top (0.76 px landmark RMS). These are alignment measurements, not a claim of identical color or construction details. The reference artwork has fine zinc patina, wood grain and masonry variation; the game mesh represents the same material families with real folded panels, timber framing and brick courses but an intentionally restrained texture palette. The rear and left elevations are plausible design inferences. In the [same front image windows](benchmark/front-material-study.json), average sRGB improved from 96/58/37 to 133/80/51 for the door (reference 141/86/52) and from 132/84/62 to 164/108/79 for masonry (reference 185/116/82). Louver red-channel standard deviation rose from 13.20 to 22.93 (reference 39.42). The Round 3 measured gains, preserved in this revision, come from front fill, restrained warmer atlas tints and lit slat lips, not photo-based material replacement.

## How it fits together

![Roof and veranda frame removed to reveal the floor, six windows and open doors](render/shell.png)

The 7.20 × 5.40 m room sits on a 0.51 m plinth. Three 170 mm rises and 300 mm treads lead onto a 1.65 m deep veranda. The 2 m stair sits between the two middle posts, with 2.848 m clear between their inner faces. Headroom below the beam is 2.21 m. Behind a pair of inward-opening timber leaves, the framed opening is 1.41 m wide × 2.025 m high. A 0.71 m swing arc per leaf fits inside the unpartitioned 6.92 × 5.12 m room. Opposed banks of inclined louvers provide ventilation and indirect daylight; no glazed windows or artificial lights are assumed. Two courtyard windows and one left gable window mirror the front and right. This is a single room within a family compound, not a house plan with kitchen and sanitation inside it.

The gable sheds to front and rear. At the front it overlaps the lower pitch by 0.29 m; the lean-to falls 455 mm over 1.725 m, spilling past the posts. These are drip edges, not concealed gutters. The twin doors are shown shut in the static asset and open in the cutaway. For animation, split the index groups “Door leaf L” and “Door leaf R” into independent nodes; rotate inwards from the GLB-space pivots (±0.693, 0.51, 2.677) around ±Y. Transform the corresponding collider groups together with the leaves. The interior is intentionally unfurnished.

[Triangle probes](benchmark/physical-probes.json) close the two gables and find the same 2.720 m veranda-beam underside in visual and collision meshes. Relative to each hinge, the farthest vertex radius leaves 2.226 mm center-plane clearance per leaf over the entire 0–90° swing; the entire moving hardware and all handle/door vertices clear the wood jamb by ≥3 mm and the nearest fixed plates by ≥1 mm. At full open, 48 longitudinal probes verify a 1.08 m clear central corridor up to 1.99 m above the floor; the same rays hit the shut leaves. These checks do not certify construction, flood elevation or cyclone resistance.

The main rafter tails stop 10 mm behind the plan extent of the lean-to and the front purlin stops 29 mm behind it. Both bear on the inboard wall plate; the main roof continues over them. Their greatest GLB Z coordinates are 2.690 m and 2.671 m versus the lean-to’s minimum Z of 2.700 m; disjoint Z intervals rule out the previously reported timber intrusion. Each leaf is coupled to its jamb by three exposed, surface-mounted hinges. At each, two fixed knuckles and one interleaved moving knuckle surround a separate 6.4 mm pin. The mounts project 2 mm ahead of the wood jamb along the exposed mounting-face sightline; the metal-ID probes test this against neighboring bare wood and also identify each pin head, fixed barrel, and moving barrel. The 18 mm barrel has 1 mm axial separation at each rotation joint and ≥0.125 mm radial clearance to its pin at every angle (conservative bound using the polygonal bore's incircle). [Earlier vs. current mesh ray witness](benchmark/hinge-before-after.json). The timber and both pulls stay clear throughout the 0–90° movement; only the intended mounting-plate seats and hinge axes meet.

The [exact exported face test](benchmark/hinge-coplanarity.json) found 96 fixed hinge connector/knuckle pairs, 30 moving strap/elbow pairs, and 40 other same-facing overlapping pairs in Round 4. Round 5 sets connector and elbow endcaps back 0.7 mm while retaining their bonded overlap, recesses the corner trim ends, leaves no duplicate interface cap at the ridge, and joins each main verge into a single profiled strip with noncoincident ends. The final scan reports zero same-facing positive-area coplanar overlaps in all three visual LODs and the collision mesh. All 12 original hinge first-hit rays return one surface at the unchanged depth. The test excludes opposing joined surfaces or zero-area edge contacts.

[Left hinge, oblique](render/hinge-left.png) · [Right hinge, oblique](render/hinge-right.png).

[Inside door pulls](render/pulls.png) are genuinely recessed into both leaves: each pocket is 96 × 170 mm, 29 mm deep below the reveal, with 19 mm clear behind its flush grip. The sightline test samples the pocket, handle and leaf face on both sides. The cutaway opens both leaves using their actual GLB groups. Front reference stair nosings are painted roughly 188–194 px wide while the plan reads about 182 px; retention of the 2.0 m stair (180 px at this camera scale, 182 px at the noses) respects that plan and the verified unobstructed approach rather than adding a flare just to match the front artwork.

Architecture references: [Banglapedia, Rural Architecture](https://en.banglapedia.org/index.php?title=Architecture,_Rural) and [Standard guideline for rural housing in disaster-prone areas of Bangladesh, p. 65](https://www.hbrcbd.org/wp-content/uploads/2023/12/standard_guideline_for_rural_housing_in_disaster_prone_areas_bangladesh1.compressed_0.pdf). The raised base, tin, masonry and open veranda inform the study; proportions and color choices are specific to this design.

## Game package

| Asset | Triangles | Vertices | Material slots | Embedded texture bytes | GLB bytes | Draws per batch |
|---|---:|---:|---:|---:|---:|---:|
| LOD0 | 9,042 | 16,968 | 1 | 21,849 | 689,548 | 1 |
| LOD1 | 1,604 | 2,952 | 1 | 21,849 | 140,220 | 1 |
| LOD2 | 618 | 1,092 | 1 | 21,849 | 67,180 | 1 |
| Collision | 340 | 592 | 0 | 0 | 17,292 | 0 |

One indexed primitive per visual mesh. Removed 146 duplicated internal roof-fold endcaps at the midpoint where the pitches meet, while retaining the exterior caps. GLB axes are Y up, +Z facing the door; origin on grade beneath the enclosed room's center. Use double-sided collision triangles for the separate static proxy. The [PixPal CC0](https://imphenzia.com/imphenzia-pixpal) base color and emission PNGs are embedded verbatim. Attributes R/G are adapted to glTF metallic/roughness in [mesh.py](source/mesh.py), with nearest sampling at texel centers and linear vertex tints. The chosen daylight inks are non-emissive. All three LODs share the same maps; the reference runtime uploads one 196,608-byte decoded RGBA set per scene.

Use longest projected footprint as a starting size rule. At 320 px simplify the folded sheet, brick courses, shutters and joinery; at 88 px retain the massing, stair, posts, door and shutter shapes. Below 16 px, use the [low-angle](billboard/00.png) or [raised-angle](billboard/high/00.png) atlas. Each ring has 16 azimuths spaced 22.5° clockwise from front toward right, baked from LOD0 at 13° and 55° elevation. Its card spans 12 m and centers on GLB (0, 2.13, 0.83); blend adjacent azimuths using premultiplied alpha rather than snapping. Use the [overhead image](billboard/top.png) when directly above, keeping the stairs at the bottom and matching camera yaw. Keep LOD2 outside each elevation's supported range and fade into cards over the last few degrees approaching the bake (use, for example, ±5° around each elevation, or 85–90° for the overhead). The overhead is not interchangeable with a low-angle card.

[320 px](benchmark/LOD0-LOD1.png) · [88 px](benchmark/LOD1-LOD2.png) · [16 px](benchmark/LOD2-impostor.png) · [Filtered switch preview](benchmark/switch.gif) · [13° yaw midpoints](benchmark/impostor-azimuth-mid.png) · [55° yaw midpoints](benchmark/impostor-azimuth-high.png) · [Top-view pair](benchmark/impostor-overhead.png)

The pair strips show the closer representation above the cheaper one. Minimum silhouette IoU across eight directions was 99.79%, 99.32% and 97.33%. The switch animation uses premultiplied smoothstep blending across ±8% of each size threshold at 45°; the three panes show all thresholds simultaneously. In the independent yaw midpoint renders, blending adjacent cards retained ≥93.51% silhouette at 13° and ≥92.40% at 55°; the directly overhead comparison measured 1.000 silhouette IoU and mean absolute RGB difference of 2.902 on a 0–255 scale. Edges can soften slightly during the blend. These are offline transition tests, not engine integration. The fixed benchmark below deliberately leaves forced LOD0 unfiltered at every distance.

## 1,024-instance render fixture

| Mode | Load | First | Static median / p95 / max | Moving median / p95 / max | Encode |
|---|---:|---:|---:|---:|---:|
| [Forced LOD0](benchmark/forced.png) | 155.10 | 711.32 | 402.24 / 423.72 / 427.33 | 722.69 / 862.00 / 879.99 | 66.13 |
| [Automatic LOD2](benchmark/auto.png) | 36.65 | 89.27 | 37.37 / 39.73 / 41.05 | 50.77 / 96.17 / 121.89 | 53.69 |

All times are **milliseconds**. Each mode uses a fresh offscreen EGL context, one uncached first frame, ten fixed views, then ten moving views. Timed from camera setup and clear to synchronous, complete RGBA readback and finish, excluding startup and encoding. All 42 frames met 1,000 ms here. This is one repeated asset, **not** real-time FPS, a mixed district, or a performance guarantee for other hardware. LOD1 is one primitive but was not selected in this fixed camera benchmark.

- AMD EPYC 9V74, Linux x86-64, five llvmpipe software threads, LLVM 19.1.7, Mesa 25.0.7-2+deb13u1, OpenGL ES 3.2. RGBA8, depth24, one sample, back-face culling, nearest palette filtering, direct sun and hemispherical fill, no shadows or postprocessing. [Actual runtime and shaders](source/benchmark.py).
- 1920 × 1080 overhead orthographic, 310.688 m vertical span, 32 × 32 cells on 9.5 m centers, all in view. GLB scene bounds (−151.267, 0, −150.240) to (151.267, 4.784, 152.514) m. All 1,024 cells had at least 696 covered pixels. Each instance spans 28.69 px. One real indexed instanced draw per frame, 9,259,008 triangles forced or 632,832 automatic. No billboards used in these timings.
- [Every timing, driver, input hash and count](benchmark/timings.json) · [Mesh, camera-pair, orbit and transition checks](benchmark/checks.json). The orbit advances 7.5° × 48, 4.32 s, no duplicate final frame. The measured seam and frame differences are recorded in the checks JSON.

## Rebuild

From this dated directory in a checkout with the three unmodified repository-root PixPal maps. Python 3.12, NumPy 2.3.5, Pillow, Blender 4.3.2 with glTF importer, ImageMagick 7 for uniform registration, EGL and GLES3. The existing generated panels are inputs, not outputs of the renderer. The optional registration script checks the source PNG digests and retains the raw originals. The building source is parametric Python; no proprietary editor or external texture URLs are required.

~~~sh
python -B source/build.py
python -B source/register.py --true-top --true-right
python -B source/probes.py
for jobs in "checks ortho" "billboard" "orbit" "lod" "shell pulls hinges"; do
  blender -b -t 6 --factory-startup --python-exit-code 1 -P source/render.py -- $jobs
done
LP_NUM_THREADS=5 LIBGL_ALWAYS_SOFTWARE=1 MESA_SHADER_CACHE_DISABLE=true python -B source/benchmark.py
python -B source/verify.py
~~~

Run in a copy to retain the recorded timings. Set DELTA_INTERMEDIATES to an absolute scratch path before the render and verification commands to keep working frames outside the checkout. To replay the cap/strap check, pass the exact Round 4 LOD0.glb (b171fb27fd3f2b368252b36edb3378fe4e269470) to source/hinge_coplanarity.py. To reproduce the mounting fix comparison, give source/hinge_regression.py the exact Round 3 LOD0.glb from commit 8f35328ea5deb1d0e8fdceeeb647ac794daa135b. The optional same-region color comparison takes the [Round 2 front render](https://github.com/IAFahim/3D/blob/f6991abb36f50044d5f4163142740fe279b83568/runs/2026-12-16T22-00Z/render/front.png) as input to source/material_study.py. Model generation checks all three map digests; verification inspects triangle winding, UV centers, texture bytes, alpha, GLB hashes against timed inputs, the decoded GIF loop and 24 LOD comparisons.

[Starting brief](https://github.com/IAFahim/3D/blob/4f155c11d0af9709de082ca6cf0f758f8acb7642/README.md) · [1,024-instance amendment applied to this run](https://github.com/IAFahim/3D/blob/84fea4320adf0e4c8533ee1b7838e1799faa6325/README.md)
