# First lower flight: modeled guard-to-tread attachments

**Draft · not approved.** Exact preceding [draft](https://github.com/IAFahim/3D/tree/5b2451a96ea548f4b622b7951179527935c160ab/runs/2026-12-19T19-48Z/model).

![Before](before-detail.png) ![After](after-detail.png)

22 local modeled bridges connect the first lower flight's existing guard and tread geometry (11 west and 11 east). Previous sampled horizontal gaps were about 5 mm and 80 mm. The watertight boxes use the inherited trim material and UV, with approximately 2 mm embed on both ends. All 483 original mesh owners, original GLB data and packed palette remain unchanged. The updated editable source and static GLB are in [model](../model).

Native Godot 4.8 checks: 66 paired contact points and 66 omission controls, 33 remote supports, 1,155 identical sampled standing masks (870 blocked), and both original/corrected flat approaches of 2.28 m (228 movement calls, 229 support observations each). This is not a stair ascent or a replay of the prior 62-waypoint whole route. [Original log](base-native.log) · [Corrected log](candidate-native.log).

Matched actual 480 × 360 CPU Cycles 16-sample detail renders show the pale bridge crossing the representative former east gap. Median luminance in the registered 3,667-pixel region increased from 104.1874 to 209.6482; alpha is identical. This representative view does not certify every bridge visually. Both clean images preserve the decoded pixels and remove source-path metadata.

Three independent scoped reviewers passed source/export preservation, geometry, sampled controls, flat approach and visual evidence. No new external material or geometry: the original workshop palette is inherited.

For reproduction, use the original and corrected source/GLB at the pinned model revisions as `base.blend`, `base.glb`, `candidate.blend`, `candidate.glb` in a scratch copy with the scripts. The native fixture is a static test, not runtime collision delivered in the GLB.

No structural, guard-code, accessibility, stair-ascent, dynamic, reference, LOD, performance or whole-building approval.