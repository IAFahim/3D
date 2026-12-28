# Dhaka Neighborhood Ticket Shelter

Urban infrastructure · Dec 18, 2026, 02:48 UTC · **Draft · not approved**

An original Bangladesh transit shelter study: a level covered queue, a bench on the left, and a small staff booth on the right. It is not a reconstruction of a real site. The 7.2 × 4.0 m canopy has a 3.1 m overall height.

| Download | Contents |
| --- | --- |
| [Textured exterior GLB](model/Exterior.glb) | 24 meshes; 732 triangles; fixed frame with separate service panes and a hinged staff door |
| [Optional operator interior GLB](model/Interior.glb) | Separate counter and seat; 60 triangles; same origin as the shell |
| [Editable Blender source](model/Dhaka-Ticket-Shelter.blend) | Named parts, packed textures, three orthographic cameras |
| [Draft checks](draft-checks.json) | Exact hashes, registration, and sampled geometry checks |
| [Service opening test](service-opening-checks.json) | Before and after checks on freshly imported GLB meshes |

| Front | Right | Top |
| --- | --- | --- |
| <a href="references/front.png"><img src="references/front.png" width="210" alt="Front reference: bench and clear queue beside the booth"></a> | <a href="references/right.png"><img src="references/right.png" width="210" alt="Right reference: covered aisle and operator door"></a> | <a href="references/top.png"><img src="references/top.png" width="210" alt="Top reference: continuous rectangular canopy"></a> |

The three images are unrescaled crops of one generated transparent reference sheet. The staff door has a separate pivot and a 0.881 m clear jamb; authored geometry cleared 461 sampled door angles and 992 route samples, including reverse travel. The left service pane now has a 422 × 203 mm opening above the sill. In a fresh import, 0 of 373,239 rays got through the old pane; 16,968 cleared the revised opening. A 76 × 78 mm test prop cleared both ways with and without the optional counter. This is a game-facing change from the original reference, not an accessibility claim. The seat and counter can be omitted; the booth shell remains. These are geometric tests, not game collision or accessibility certification. Separate panes are provided for game integration, not a working breakage simulation. GLBs contain no animation.

Matched model renders, orbit and LOD transition GIFs, LOD meshes, the billboard, the 1,024-instance benchmark and independent approval are still pending. Files stay on this dated branch.

Typology: [JPZ Engineering, DSCC transit studies, p. 51](https://www.jpzbd.com/JPZ-Brochure_Bangladesh_Updated_16-11-2021.pdf#page=51). No original illustration or branding is distributed. Textures: [Imphenzia PixPal, CC0](https://imphenzia.com/imphenzia-pixpal).

## Native public customer circulation and service sightlines

[Fixed external-grade route, five actual logs and scoped reviews](customer-route/customer-route-results.md). Exterior and optional interior configurations complete the same bench-to-ticket-window round trip, 1,508 native movement calls and 1,510 supported observations total, actual finite service-aperture/pane rays, and bench-present, bench-collider-excluded, and missing-grade controls. Three independent scoped reviews passed. Original assets unchanged; temporary test ground only, no production ticket control/transaction, seat animation or whole-building approval.
