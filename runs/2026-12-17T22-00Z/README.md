# Atchala Porch House

**Draft · not approved.** An original rural Bangladeshi porch house study with a two-tier corrugated roof, timber veranda, and raised plinth. It is a modeled exterior, not a survey or replica.

| File | Use |
| --- | --- |
| [atchala.glb](model/atchala.glb) | Textured model for import into a 3D viewer or engine |
| [atchala.blend](model/atchala.blend) | Editable Blender source with packed palette textures and front/right/top cameras |

The model and Blender source both reopened in Blender 4.3.2: 26 mesh objects, 3,812 triangles and seven separate hinge pivots for the entrance and shutters. On the model, all nine entrance rays are blocked when closed and clear when open. All 390 approach support samples passed, and the 16 tested timber-to-roof seats have no gap larger than 0.61 mm at their sampled centers. The draft GLB declares `axis_gltf: [0, 1, 0]` and signed local `open_degrees` / `closed_degrees` for all seven hinges. Those are game-space values; Blender authors around local Z. Rotating with those signed angles leaves the doors and shutters upright. Moving the door pivot 15 mm inward kept the closed appearance unchanged and reduced the independently measured entrance collisions from 276/413 to 0/413 at quarter-degree spacing. A separate eighth-degree replay found no static contacts across 5,775 states for all seven parts. The model still has no built-in animation clip or game-viewer signoff. These are sampled geometry checks, not a full interaction review.

Not included yet: side-by-side reference and render sets, the three lower-detail levels including the impostor, zoom/orbit GIFs, the 1,024-building benchmark, independent full review, or an optional interior. This branch stays separate from main.

Architectural context: [Banglapedia: Housing](https://en.banglapedia.org/index.php?title=Housing). Textures: [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal), CC0.
