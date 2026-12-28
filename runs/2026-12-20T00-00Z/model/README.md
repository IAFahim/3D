# Kakra Creek Drying House · Draft, not approved

Original fictional coastal Bangladeshi home study. Village-homes slot: 2026-12-20 00:00 UTC. This checkpoint is the static textured model, not a release.

| File | Purpose |
|---|---|
| [Kakra-Creek-Drying-House.glb](Kakra-Creek-Drying-House.glb) | Portable meter-scale exterior and room shells |
| [Kakra-Creek-Drying-House.blend](Kakra-Creek-Drying-House.blend) | Editable parts, separate door leaf, hidden authoring guides and packed textures |

The 10.8 × 7.2 m raised deck has two rooms, a covered drying veranda, two connected ramps and nine stair treads. The portable mesh has 284 parts and 3,408 triangles. Both files reopened in Blender 4.3.2; indexed geometry, original normal detail and the separate door pivot matched the previous geometry.

Thirteen material roles use real texels from the repository’s [Imphenzia PixPal palette](https://imphenzia.com/imphenzia-pixpal) (CC0). BaseColor and selected non-glowing Emission are embedded in the GLB, alongside original tangent-normal detail. The editable file also packs Attributes for authoring; the portable materials retain static roughness and metallic values. No external files are needed to see the GLB materials.

**Still open:** independently generated matched references, corresponding renders and GIFs, shipping collision and interaction, LODs and billboard, 1,024-instance benchmark and independent review. The GLB has no runtime controller or collision; prior private tests are not part of this delivery.


## Native switchback ramps to drying veranda

[Exact fixed route and four controls](native-switchback/switchback-results.md). The actual model passes a same-body round trip through both 1:12 ramps, turn and transfer landings, and raised veranda: 5,850 native movement calls, 5,851 support observations, two omission checks, actual lower side rail block, and omitted-grade spawn control. Three scoped reviews passed. Existing model/source unchanged; external test grade is not packaged. No production controller, stair/door/structural or whole-building approval.


### Modeled gable board closure
Each of 60 existing upper/full board tops now follows the true roof underside; the eight intentional ventilation gaps remain open. Native 180/180 original slit openings → intended board hits, all omission and lower controls passed. All five earlier switchback logs are exact. Matched east/west actual renders close the visually repeated wedges while retaining the vents. Three independent scoped reviewers passed. [Matched views, exact source and native proof](../gable-closure-repair/README.md). [Current overview](../render/current-draft.png). Draft, not approved; no weatherproofing, structural, ventilation-engineering or whole-model claim.

## Native veranda-to-both-rooms entry and return

[Exact five-arm fixture, native logs and scoped checks](native-room/README.md). On the unchanged actual GLB, the existing sampled movement controller traverses the entry and internal sleeping-room partition at the permitted static 100° door pose: 1,632 native movements and 1,633 support observations, maximum floor-ray gap 1.823 mm, nominal 16.31 m round trip. The closed 0° leaf and guide 45° leaf block the tested direct route; omitted main deck loses center support and the solid partition blocks its tested shortcut. No model or source change, no additional render, no repeat of the earlier ramp test, no continuous door animation or production controller, no general 45° blockage or whole-building approval.

Three independent scoped reviews passed.
