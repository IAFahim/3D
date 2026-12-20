# Char Shaluk Gallery Shelter & School

**Draft · not approved** · Rural infrastructure · 2026-12-20 17:36 UTC.

This fictional Bangladeshi river-island school doubles as a community shelter in the game setting. The upper classrooms, cross-vent openings and shaded gallery sit over an open undercroft. A three-flight switchback ramp leads to the +2.76 m gallery, and a separate sixteen-tread stair provides a second approach. The original shape combines a wide corrugated roof, pale painted masonry, welded rails, rain gutters, and shaded classroom fronts. It isn't a real site, construction specification, flood-safety determination, or accessibility certification.

![Native preview of this model, not an independent reference](Chars-Preview.jpg)

| File | Contents |
| --- | --- |
| [Char Shaluk exterior GLB](model/Chars-Exterior.glb) | Textured exterior, room shells, open undercroft, fixed rails, ramp and stairs. |
| [Editable Blender source](model/Chars-Gallery-Shelter.blend) | Packed atlas inputs, named structural elements and individual classroom door leaves, separate optional furnishings and render-only rig. |
| [Optional classroom GLB](interior/Chars-Optional-Classroom.glb) | Desks, benches and chalkboards. Load at the exterior origin; the base traversal works without it. |

Model units are metres. Blender is Z-up with front toward negative Y; GLB uses the standard glTF Y-up conversion. The plot is 22.9 × 21.9 m. Three 11.04 m ramp flights each rise 0.92 m (1:12 nominal). The visible classroom leaves are stored open and separately selectable; a game can rig local hinge travel, but embedded door animation, breakable parts, and complete travel testing are not included in this checkpoint.

## Verified

The editable file and both textured GLBs reopen in fresh Blender processes. Godot 4.8 exercised the exact exterior both with and without the optional classroom kit using a 0.46 m × 1.79 m controller proxy. Both assemblies passed all 614 checks, including the ramp, all three classroom thresholds, and descent to grade. The separate stair cleared 49 checks; the open undercroft route cleared 70. Removing ramp flight 2 or closing the third classroom door blocked the intended route; the gallery rail blocked a straight walk toward the drop. An earlier export placed the rear classroom wall above the roof sheet at 84 of 192 fixed downward samples; in this draft, the roof is the top hit at all 192. These are bounded game-space geometry and traversal checks, not physical-safety or cross-engine claims.

The [World Bank’s description of dual-use Bangladesh shelters](https://www.worldbank.org/en/results/2022/08/29/shelter-from-the-storm-protecting-bangladesh-s-coastal-communities-from-natural-disasters) and [Bangladesh Local Government Engineering Department’s RIVER project documents](https://oldweb.lged.gov.bd/UploadedDocument/ProjectLibraryGallery/1970/RIVER_SEP.pdf#page=52) support the broad context. No reference images, plans, or third-party geometry were copied. Materials use the committed [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) CC0 textures. Base Color and Emission are exact packed atlas inputs, and the Blender project also packs the source attributes; the equivalent glTF metallic/roughness atlas is derived on export.

## Open

Independent transparent orthographic references, matched render pairs, orbit and LOD-zoom GIFs, portable LODs and billboard, full interaction review, 1,024-instance benchmark, and all independent review rounds remain open. The preview is an actual render of this editable draft, not an independent source reference. Nothing has passed the release gate.
