# Buriganga native entrance fixture — scoped draft proof

Godot 4.8.stable.official.6b1d9928d, 120 Hz, original model geometry unchanged. Exterior SHA-256 `94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945`; optional fittings `2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c`. Exact [script](entrance-route.gd) SHA-256 `b9081899f51ae93e34cfd8b13f58830a6c9ba8f4af07067f103e4928a65c4060`. Three independent source, asset and receipt reviews passed within the scoped test.

Import the two GLBs as exterior.glb and kit.glb in a temporary project with joined-arch-project.godot copied as project.godot and entrance-route.gd copied as entrance.gd. Run each command below under Godot 4.8 headless. Final runtime logs have no engine errors or warnings; an earlier script parse error (test_move argument) and environment cache diagnostics were resolved before the final cases. The initial import's editor-settings/cache warnings are not a claim of a clean editor environment.

Both positives: 19.94 m nominal route; 1,944 support-checked progressing iterations per run (3,888 combined), two native swept ascents per run; native downward collision and approved center floor-ray ownership per counted iteration. On the descending edge there are 37 center-ray gap exceptions per run, up to 100.049 mm, while native collision support is present. All four negative cases stop as expected: missing-floor cases are required-support rejections, not physical fall or unwalkability proofs. Total 4,506 checked progress iterations across the six cases. No timing, Unity, full-footprint or whole-building approval; the already published two-arch result was not joined to this test.

## `godot --headless --path . --script entrance.gd -- full 3.35 core`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
ROUNDTRIP kit=false x=3.35 ticks=1947 floor_checks=1944 order=[0, 1, 2, 3, 2, 1, 0] native_stepups=2 edge_samples=37 max_center_gap=0.10004279345274 max_lateral=0.00000009536743 end=(3.35, 0.895092, 4.5)
```

## `godot --headless --path . --script entrance.gd -- full 3.35 kit`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
STEP 2 owner=Native_Portico floor and second rise origin=(3.35, 0.994888, 2.589406) land=(3.35, 1.095105, 2.329406) net_rise=0.10021674633026
ROUNDTRIP kit=true x=3.35 ticks=1947 floor_checks=1944 order=[0, 1, 2, 3, 2, 1, 0] native_stepups=2 edge_samples=37 max_center_gap=0.10004940211773 max_lateral=0.00000009536743 end=(3.35, 0.895091, 4.5)
```

## `godot --headless --path . --script entrance.gd -- missing_threshold 3.35 core`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

BLOCK missing kit=false mode=missing_threshold owner=Native_Compacted earth beneath ruin pos=(3.35, 0.895059, 3.129992) floor_checks=136
```

## `godot --headless --path . --script entrance.gd -- missing_portico 3.35 kit`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(3.35, 0.895102, 3.319475) land=(3.35, 0.995139, 3.059475) net_rise=0.10003727674484
BLOCK missing kit=true mode=missing_portico owner= pos=(3.35, 0.995058, 2.399474) floor_checks=184
```

## `godot --headless --path . --script entrance.gd -- edge 2.05 core`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(2.05, 0.895102, 3.319561) land=(2.05, 0.995115, 3.059561) net_rise=0.10001242160797
BLOCK jamb kit=false tick=149 owner=Native_Outer sheltered portico face west jamb pos=(2.05, 0.995004, 2.75487) floor_checks=149
```

## `godot --headless --path . --script entrance.gd -- edge 4.65 kit`

Exit 0:

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

STEP 1 owner=Native_Ground threshold 100 mm origin=(4.65, 0.895102, 3.319474) land=(4.65, 0.99514, 3.059474) net_rise=0.10003757476807
BLOCK jamb kit=true tick=149 owner=Native_Outer sheltered portico face east jamb pos=(4.65, 0.995092, 2.755099) floor_checks=149
```

