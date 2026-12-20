# Aftabnagar Rain-Lane Lightwell Apartments

**Draft · not approved** · modern-homes · 2026-12-20 17:12 UTC.

An original contemporary Dhaka apartment study, not a recreation of a real address. Three stacked compact flats face a screened rain lane and an open planted court. The east stair tower and roof headhouse give the roof a visible, continuous route; a parapet and rails define accessible edges. The street-facing balconies have their own operable leaves. The separately loadable core supplies representative living, sleeping and service fittings on each occupied level; it is not a complete residential fit-out.

![Editable-model preview, not an independent reference](Aftabnagar-Preview.jpg)

| File | Purpose |
| --- | --- |
| [Textured exterior GLB](model/Aftabnagar-Exterior.glb) | Meter-scale structure, door clips, stair and roof access; 16,202 triangles, 1,335 primitives, 18 materials. |
| [Editable Blender file](model/Aftabnagar-Rain-Lane.blend) | Packed textures and named editable exterior, optional core, and preview-only collections. |
| [Optional core GLB](interior/Aftabnagar-Optional-Core.glb) | 900 triangles; place at exactly the exterior's origin, rotation and scale. |

In Blender Z is up, the street is at negative Y, and the ground threshold starts at Z=0; glTF applies its standard Y-up conversion. The level datums are 0.22, 3.34, 6.46 and 9.58 m, with 18 risers per storey. A synchronized demonstration clip and six separate animations are included; each leaf has a named pivot and roughly 92° of travel, with closed, 45° and open source keys. Separate glazing is modeled as removable geometry, not a tested break/reset gameplay interaction.

## Grounding and inputs

[Florentia, Trikon Architects](https://www.trikonarchitects.com/project/florentia/) and [EHL Carnation, Sthapotik](https://sthapotik.com/project/ehl-carnation) informed compact-site porosity, the daylight court and privacy zoning. No reference plans, photographs or meshes are included or copied. The actual materials use the repository's three [CC0 Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) files; the GLBs retain the color and emission images and use a glTF channel conversion of the packed attributes. The original attribute file is retained in the editable source.

## Verified draft checks

The Blender source and both GLBs opened cold. The exterior and assembled core passed sampled support and clearance checks. Opening the model in Godot 4.8 and using a CharacterBody3D, the open-state route passed 89 tracked checkpoints, including 54 stair treads, all three apartment entries and roof access. The closed-state control stopped at the first leaf. This verifies one route in Godot, not Unity or dynamic collision during the full door sweep.

## What is not verified

No independent matched transparent reference set or reference pairs yet. The image above shows the actual model only. The full runtime collision and detach/reset tests, LODs, billboard, orbit and zoom GIFs, 1,024-instance benchmark, and three-critic review are open. This is neither a release asset nor a building-code certification.
