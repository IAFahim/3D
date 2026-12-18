# Barguna Courtyard Gola Ghor

**Draft · not approved.** An original raised grain-store study grounded in coastal Bangladeshi vernacular, not a reconstruction of a real address or a residence. The storage hatch is not a human entrance; there is no furnished interior.

- [Editable Blender project](Barguna-Courtyard-Gola-Ghor.blend)
- [Textured exterior GLB](Exterior.glb)

![Front, right, and top references above matched Blender views](comparison.webp)

The draft has 18 meshes and 1,004 triangles. In clean Blender 4.3.2 processes, both the native file and imported GLB passed the same tests: four piers, nine floor-contact samples per pier, 25 clear underfloor rays, and 361 hatch positions without frame intersections. The hatch is a separate part. At closed, 45° and 90° open, 0, 12 and 24 of 24 front rays cleared the opening; none passed through the rear wall. The GLB hatch uses local +Y with a signed travel of 0° to −90°. The editable model uses local +Z.

Front, right and top silhouettes were compared in both directions at 126.95 px/m in the same camera frames. None exceeded 100 mm at either tested opacity threshold. At alpha 128, the worst distances were 97.4 mm front, 98.7 mm right and 55.7 mm top. This does not establish appearance parity: the woven wall and thatch still need richer material detail. LODs, orbit and LOD GIFs, billboard, runtime engine checks, the 1,024-instance benchmark and independent review are pending.

The materials use the repo’s [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) CC0 maps. The orthographic study artwork is original. Architectural context: [courtyard-study authors’ paper](https://banglabari.org/wp-content/uploads/2014/07/the-importance-of-courtyard.pdf) and [Payra–Kuakata traditional architecture report](https://pkcp.gov.bd/report/Other%20Reports/Examine%20the%20traditional%20architecture.pdf#page=6). No source photography is copied.
