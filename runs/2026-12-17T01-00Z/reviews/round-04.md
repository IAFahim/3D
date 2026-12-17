# Surma Veranda · Independent review 4 of 5

**Verdict: not approved (0 PASS, 3 FAIL).** This is a dated-branch checkpoint; no merge. All three critics independently reviewed the same sealed package. Archive SHA-256: `34ce748e3c77fa7577b54091e260600982f6290ccd6f88f2f876fb4fc911dafa`. Candidate manifest SHA-256: `18c702181e1460042584d0474a0ace2fa0373f09120bbbe34c17f21c9f10d954`.

## Critic A — Fail

The LOD2 fascia consists of four one-sided triangles at world Z 4.218 m. Every other above-floor triangle ends at or before Z 4.100 m: a visible 118 mm separation. Seat the simplified fascia with a return into the eave and verify near side and underside views. Recreated all three generated PNGs from the retained originals and registration with zero pixel disagreement. The equal-scale elevations disagree: front apex y219, right y196, model y216; the side clear bay is 18 px short, side stair tip x128 rather than x109, top stair width 127 rather than 98 px. Front stair overrun also remains. Overhead corrugation period was 11.76 px in the render versus 8.91 px in the reference; mean adjacent-column variation 2.29 vs 11.28. All six GLBs opened in Blender 4.3, complete orbit and impostors inspected. Winding, six pivots, ground/approach, interior access, ventilation, gutter slope and credible Sylhet craft checked.

## Critic B — Fail

Verified all 94 archive entries and corresponding plate alpha masks (front/right/top IoU 97.184%, 93.913%, 96.544%). The front stair overran grade at y617 vs model y606, side stair tip x128 vs x109, and overhead stair tip y715 vs y730. The overhead stair width was 127 vs 98 px at y712. Coordinate roof and stair silhouettes at the same world-space datum rather than altering the practical 1.46 m stair to fit one drawing. The front/right roof corrugation rendered at about 12 px per period versus 7.07/5.80 px in the artwork; tint alone cannot correct it. Independently decoded the six GLBs, confirmed UVs, texture bindings and motion, and checked the entrance, four internal routes, airflow, gutters, LOD sheets/impostors, 48-angle orbit and 32 transition frames. Switch evidence is offline, not an in-game real-time test.

## Critic C — Fail

Independent interior inspection showed all four interior doors as floating slabs with no visible hinges, latch, or grips. At the west room 1 opening, the leaf spans y0.489–2.518 m and z0.433–1.305 m, inside a floor/lintel of y0.480–2.530 m and frame z0.424–1.316 m, with visible clearance around the full leaf. The front-entry hardware does not address the four room doors. Attach jamb/leaf hinge pieces and grip/latch hardware; verify exposed hardware in animated and static views, including proxy swing clearances. Equal-scale front/right apex and all stair silhouettes still disagree, and thin timber/eave details and brick finish remain less faithful than the plates. Examined all six GLBs, 48-state orbit/wrap, 33 alpha impostors, LOD evidence, clean normal directions, material maps, six synchronized collider swings, veranda routes, natural ventilation and drainage. No real-building certification or live hardware GPU claim.

## Independently repeated performance

All three replays completed all 42 frames in under 1.000 s, using the actual 1,024-instance 32 × 32 grid, full 1920×1080 frame completion/readback and byte-identical output screenshots. Every instance was visible in its cell (minimum 675 pixels in the visibility check). Automatic used LOD2 in the overhead fixture. Times are milliseconds on the CPU software rendering fixture and not a real-time FPS claim.

| Critic | Forced first | Forced worst | Automatic first | Automatic worst |
| --- | ---: | ---: | ---: | ---: |
| A | 830.38 | 965.96 | 90.79 | 90.79 |
| B | 695.39 | 856.43 | 92.13 | 92.30 |
| C | 880.95 | 946.63 | 93.83 | 219.57 |

**Next round:** fix the two structural join issues, reconcile right/top/front stair and roof registration, and improve native roof relief without breaking material identity, LOD transitions or full-detail performance. Exact candidate remains unapproved.
