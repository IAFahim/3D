# Puthia Estate Service Bungalow & Grain Tally Store

**Draft · not approved · 2026-12-20 01:24 UTC**

A fictional, Puthia-inspired Bangladeshi estate service building. The raised brick plinth and three-post porch lead to a tally room and a separately modeled dry grain store. It is not a survey or a reconstruction of a real address.

- [Puthia-LOD0.glb](Puthia-LOD0.glb): textured visual prototype, meters scale. Independently reopened in Blender: 51 visual meshes, 568 triangles, 8 materials. It is a portable visual asset, not a ready-made runtime collision setup.
- [Puthia-Source.blend](Puthia-Source.blend): editable Blender 4.3 source with separate LOD and collision objects and three packed palette maps. Cold-open and mesh, UV, material and packed-image equality checks passed.
- Optional grain bins are separable in the source. The visual LOD0 GLB includes the bins; medium/far GLB, collision sidecar, and the Godot walking test are not included in this draft. The separate test passed all 14 sampled path legs with the optional stair collider, not as stock GLB behavior.

**Still open:** independently generated matching front/right/top references, full runtime interaction and LOD presentation, billboard and zoom/orbit GIFs, 1,024-building benchmark and three-critic review. This is not approved, not a game-ready release, and is not merged.

Materials: [Imphenzia PixPal palette maps (CC0)](https://imphenzia.com/imphenzia-pixpal), packed from the verified textures already in this repository. The building meshes are original to this fictional study; no survey drawings or reference images are included.
