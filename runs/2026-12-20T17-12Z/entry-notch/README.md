# Aftabnagar · entrance tread repair

**Draft, not approved.** The concrete deck and the upper sand tread shared a top surface over 1.0395 m². In the original street view the tread read as a dark ledge. The repair cuts a notch in the concrete only where the step already fills the volume. It keeps the full tread, both concrete side returns and the walking heights.

| Before | After |
|---|---|
| ![Original deck covering part of the tread](before.png) | ![Upper sand tread visible after the repair](after.png) |

The cameras, closed-door pose, kit, sampling and lighting match. The doorway remains dark. This comparison shows the change in this view, not a lighting or flicker test.

- [Editable Blender file](../model/Aftabnagar-Rain-Lane.blend) · [exterior GLB](../model/Aftabnagar-Exterior.glb) · [unchanged optional kit](../model/Aftabnagar-Optional-Core.glb)
- [Original input files](https://github.com/IAFahim/3D/tree/f83b8b14af8cc5193cc73a32381e08a6a4b64a39/runs/2026-12-20T17-12Z/model)
- [Godot 4.8 results](comparison.json) · [folder checksums](../SHA256SUMS)

Only **Rain lane clear deck 0** changed. All 1,434 other editable objects, 22 materials, four packed images and six actions were preserved. The exterior keeps the original binary prefix and appends data for the changed primitive, preserving the other 1,334 meshes. No new texture or reference assets.

## What was checked

Three independent scoped reviews accepted this change only. The matched Godot fixture found 25 dual surface hits before and zero after, with the upper tread present in all 25. Five boundary controls, 2,695 support and clearance samples, four supported positions and ten stepped forward/reverse capsule casts retained their results. The checks use explicit lifts, not the original full 89-position character route.

The first check rejected a surface-owner tie at x=2.35, z=6.10. Both the original and corrected decks meet the pre-existing lightwell plinth at the same height there. The final check requires both owners separately as well as the full collision mask. The maximum measured height difference at the controls was 0.0298 µm against a 1 µm tolerance. The separate plinth overlap remains open.

## Reproduce the local check

Use a disposable folder. Put the original exterior and optional kit at its root. Put the new exterior in a subfolder named `candidate`. Copy this folder into `candidate/entry-notch`. From that folder run:

```sh
godot --headless --path . --script entry_proof.gd -- stock
godot --headless --path . --script entry_proof.gd -- corrected
python3 compare.py
```

The two local JSON reports contain absolute paths, so their raw hashes vary with the working directory. Compare the measurements and model hashes. The recorded comparison describes the original verification run. No claim is made about structural safety, step-free access, dynamic doors, whole-building interaction, LOD or timing.
