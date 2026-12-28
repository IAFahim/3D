# Haor Raised-Deck Home

Village homes · Dec 18, 2026, 02:00 UTC · **Draft · not approved**

An original rural Bangladeshi stilt-house study inspired by flood-prone settlements. The open underfloor has six raised supports with braces, a seven-rise stair reaches the front deck, and woven gables close the roof ends. This is not a reconstruction of a real home or a construction plan.

| Download | Contents |
| --- | --- |
| [Textured GLB](model/Exterior.glb) | 3,936 triangles, 32 mesh nodes, five separately addressable hinges |
| [Editable Blender source](model/Haor-Raised-Deck-Home.blend) | Named structure, packed PixPal textures and front, right and top cameras |
| [Draft checks](draft-checks.json) | Reopen, stair, roof bearing and hinge checks |

The exact GLB and Blender file reopened independently. The entrance and four shutters each cleared 401 sampled forward/back poses in the authored model. All 36 sampled tread and landing positions were supported. Both gables met the roof at all 116 sampled points in the exported mesh. A follow-up patch extends the stair rails to the wall on both sides of the entrance. It blocked 48 sampled lateral attempts and preserved all 308 sampled approach/return poses with the door open. Front and top geometric masks are unchanged; the right silhouette adds only the visible rails. The narrow strips beside the entrance are not modeled as walkable porch space. These are sampled model tests, not in-game collision or accessibility certification.

**Native terrain-to-deck proof:** [Results and reproducible Godot fixture](terrain-route/terrain-route-results.md). The actual configured −95° static entrance pose permits a complete centerline round trip through all seven rises with a temporary external ground slab (1,204 movement calls, 407 support observations, 7 lifts); the closed leaf and omitted-ground controls fail as expected. Three scoped reviews pass. No model geometry changed; terrain is test-only, not packaged. This does not verify authored moving-door animation, normal gameplay controller, all paths or device performance.

Reference/render comparisons, the orbit and LOD zoom GIFs, game interaction and collision, LOD meshes and billboard, the 1,024-instance benchmark and independent review rounds are still open. The asset stays on this dated branch.

Typology: [Bangladesh Housing and Building Research Institute rural housing guidance](https://www.hbrcbd.org/wp-content/uploads/2023/12/standard_guideline_for_rural_housing_in_disaster_prone_areas_bangladesh1.compressed_0.pdf#page=55). Palette: [Imphenzia PixPal, CC0](https://imphenzia.com/imphenzia-pixpal). No source illustration was reused.
