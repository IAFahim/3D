# Sonali assembled apron-to-classroom native route

Scoped evidence only against the immutable, already published round-two [draft](https://github.com/IAFahim/3D/tree/febaa1e315d96b068970735ce10bd6c571d794fc/runs/2026-12-18T07-36Z/reviews/round-02). No model, source, image, collision, or LOD was modified. These are Godot 4.8.stable native headless fixture results, not a shipped game controller.

`ASSETS.tsv` maps the six exact published assets to fixture filenames; `ASSETS.sha256` validates all six. The fixture loads the visual and separate authored collision assets with GLTFDocument, creates native triangle mesh colliders only from the actual collision proxies, and starts a single CharacterBody3D on the authored, packaged apron grade (synthetic/unsurveyed, not measured terrain; no additional artificial grade, lift or intermediate teleport). The configured capsule is radius 0.23 m, height 1.79 m, floor snap 0.04 m and safe margin 0.0005 m; 120 Hz, commanded xz step at most 0.01 m. All accepted horizontal movements require positive progress, the real native floor flag, and a center-foot ray on either the authored apron or COL_S06; center-foot gap limit 0.025 m. The route is x=3.27, z=5.2 to -4.0 and back, with the authored door visual/proxy set to the same static -95° rotation around their exact native Y hinge, then restored to the initial zero-degree pose. The core arm includes the optional apron but excludes optional classroom furnishings; the kit includes both, using the published classroom collision proxy (shelf and board), not independent colliders generated from every visual furnishing.

| Arm | Actual result |
|---|---|
| open-core | PASS: 18.4 m, 1,841 movement calls, 1,842 support checks including start; maximum gap 1.818 mm |
| open-kit | PASS: 18.4 m, 1,841 movement calls, 1,842 support checks including start; maximum gap 1.818 mm |
| closed-core | PASS: physical COL_D1 stop at z=0.047052; 519 attempted movement calls, including the final stalled attempt (not 519 accepted movements), 520 support queries including initial and stalled poses |
| closed-kit | PASS: identical physical closed-door outcome; same counts |
| omitted-core | PASS: removing only the authored apron collider yields no initial floor flag or supporting center ray |
| omitted-kit | PASS: same missing apron support with optional classroom present |

Both positive arms return to z=5.2 and traverse the same named floor sequence SONALI_APRON_WALKABLE_GRADE → COL_S06 → SONALI_APRON_WALKABLE_GRADE. The first closed-control run stopped physically but the final movement frame did not expose a side slide collision; the old harness therefore failed its progress classification. `sonali_route.first.gd` and `closed-core.first.log` retain that initial result. The final fixture adds a closed-only native test_move using the same capsule and a separate ray; both independently identify COL_D1 on the stalled attempt. Open paths were rerun on the final script and their logs were byte-identical to the initial open runs. Closed and omission core/kit logs have identical bytes because the physical outputs are identical and these PASS lines do not print the mode; each named arm was invoked separately and exited successfully.

## Reproduce

Copy this proof folder into a writable local directory, and copy the six exact asset paths from the pinned public draft into that directory with the fixture filenames listed in ASSETS.tsv. Verify `sha256sum -c ASSETS.sha256`. In that directory, run the exact Godot 4.8 fixture:

```sh
for mode in open-core open-kit closed-core closed-kit omitted-core omitted-kit; do
  godot --headless --path . --script sonali_route.gd -- "$mode" > "replay-$mode.log" 2>&1 || exit 1
done
```

The proof covers only the tested straight center route on the unsurveyed packaged geometry, sampled native movement/floor support, the two static leaf poses and specified negative controls. It does not establish continuous hinge sweep safety, authored door animation, full-room or wheelchair accessibility, roof/reference/daylight/billboard/LOD readiness, performance, structural safety or overall building approval. The existing round-two “Needs work” disposition remains.

Three independent scoped reviews passed on the exact six assets, fixture and actual logs.
