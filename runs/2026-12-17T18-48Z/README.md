# Uttara Corner Pharmacy
Urban infrastructure · 2026-12-17 18:48 UTC · **Model draft, not approved**

This is a fictional 8 × 6 m Uttara storefront, not a survey or a recreation of a real pharmacy. The independently reopened model is 3.85 m high. It uses the three shared PixPal textures from main.

![Generated front, right and overhead concepts](Concept-views.png)

| Download | Contents |
| --- | --- |
| [Exterior.glb](model/Exterior.glb) | Textured shell, four display bays, separate panes and a pivoted right-hinged door |
| [Interior.glb](model/Interior.glb) | Optional separately loadable floor, wall finish and ceiling lighting |
| [Fixtures.glb](model/Fixtures.glb) | Optional shelves, endcaps and staffed counter |
| [Blender source](model/Uttara-Corner-Pharmacy.blend) | Editable source with Exterior, Interior and Fixtures collections and packed palettes |
| [Interaction and collision](interaction-and-collision.json) | Authored collision boxes, opening range, pivots and detachable glazing IDs |

Open the door around its right hinge from closed to −105° in the authoring coordinate system. The layout and door sweep were checked in source. In-engine interactions, collision and detached states have not been tested. The roof is not a playable area.

The optional shop plan was developed from a separately generated interior concept, with exterior geometry taking precedence where the concepts disagree. [Rosie Pharmacy, Uttara](https://archinect.com/shahed/project/commercial-interior-project-rosie-pharmacy-uttara-dhaka) was used as a typology reference, not as an image or texture source. The reduced concept sheet above is not a render of this mesh or evidence of exact alignment.

Still open: rendered orthographic pairs, orbit and LOD transition GIFs, LOD meshes and billboard, 1,024-instance benchmark and independent reviews. Assets stay on this dated branch.
