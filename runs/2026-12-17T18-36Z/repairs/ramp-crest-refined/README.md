# Haat Pavilion — refined ramp-crest repair

**Draft · not approved.** Localized geometry correction for the Haat Pavilion rural produce-market game asset. Three independent scoped reviews passed for the actual files below, not the whole building.

- [Refined exterior GLB](Haat-Pavilion.glb)
- [Refined editable Blender source](Haat-Pavilion.blend)
- [Original dated exterior](../../model/Haat-Pavilion.glb), [original source](../../model/Haat-Pavilion.blend), [unchanged trading fixtures](../../model/Trading-Fixtures.glb)
- [Matched detailed before](render/ramp-before.png) / [after](render/ramp-after.png) and [overview before](render/overview-before.png) / [after](render/overview-after.png)
- [Native fixture](native/natural-route.gd), [project](native/project.godot), [actual results and rejected earlier alternative](native/results.md)
- [File manifest](manifest.json)

## Exact localized correction

Original ramp x±0.74 m, z3.58→2.59 m, y0→0.225 m. The deck top y0.2235 m began at z2.75 m, producing a geometric instantaneous lip of 34.864 mm. The refined deck is notched only over the ramp width, depth153.39994 mm; the final6.6 mm of ramp head is trimmed so the unchanged bulk slope meets the deck at z2.596600056 m, y0.223499991 m. The toe, original steep 1:4.4 grade, deck outside the notch, plinth, roof, rails and trading fixtures remain unchanged.

Both target pieces are closed, outward-oriented manifold meshes: deck16 welded vertices/28 triangles/42 opposed edges, ramp6/8/12. In the merged shell,20 original target triangles are replaced by36; all2,628 protected shell triangles retain exact oriented positions/normals/UVs and original order. The seven other GLB owners, original234,316-byte BIN prefix and all material/texture metadata are preserved. The refined source reopens identically; selected export SHA-256 `98a03972677476e62610b3e88981bc8232b80603e096ecb0e6c72fc411bb01e9` matched before/after reopen. All1,314 protected editable shell polygons and eight other objects remain unchanged. Added GLB data is not an optimization.

## Native and visual evidence

Godot4.8 direct GLTFDocument, actual imported triangle colliders, fixed120 Hz fixture. Original and refined each checked90 central ramp surface rays and20 outside-deck rays. Sampled height change across z2.751/2.749 m was35.17467 mm originally,0.454485 mm refined (the unchanged slope's height change over2 mm). Exact original core and kit attempts blocked before the join. A first alternative with a coplanar flat tail crossed outbound but failed descending; it was rejected. Refined core and kit each completed10.6 m actual roundtrip,1,070 movements/1,071 supported samples, maximum foot gap6.90944 mm and minimum native contact normalY0.956304, returning to starting x/z. No teleport or manual lift after spawn. Missing test-grade and omitted exact eight ramp triangles are negative controls; core counter-route630 movements/631 supports passes, loaded trading counter blocks on its actual collider at584 moves.

The render pair uses the same Blender4.3.2 Cycles CPU16 samples, seed73, cameras, lighting and full model visibility. The main lip is visibly removed, and the small pre-existing plinth nose/material seam remains. All alpha matched; detail142,836/153,600 RGB pixels exact and outside the declared local ROI max-channel change≤2; overview196,283/196,608 exact, outside ROI≤2. No external reference images or new material assets added.

The steep original ramp is **not accessibility-certified**. Test-only grade belongs solely to the native fixture. This is not construction, structural, weather, performance, production controller, independent-reference round or whole-building approval.

## Replay

Copy the original exterior from `../../model/Haat-Pavilion.glb` as `original.glb`, this refined exterior as `candidate.glb` and `../../model/Trading-Fixtures.glb` as `Trading.glb` beside `native/project.godot`. Run from the repair folder:

```sh
godot --headless --path native --script natural-route.gd --fixed-fps 120 -- original surface
godot --headless --path native --script natural-route.gd --fixed-fps 120 -- candidate surface
godot --headless --path native --script natural-route.gd --fixed-fps 120 -- candidate full
godot --headless --path native --script natural-route.gd --fixed-fps 120 -- candidate kit
```

Additional modes: `nograde`, `noramp`, `corecounter`, `kitcounter`. These are bounded native test fixtures, not shipped controls.
