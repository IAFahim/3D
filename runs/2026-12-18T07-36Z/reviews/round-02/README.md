# Sonali One-Room Learning School · Review round 2 of 5

**Draft · Needs work · Not approved or released.** Three independent reviewers inspected the same immutable candidate. All three voted **Needs work**. This checkpoint preserves the public files from that candidate; it does not merge them into main or turn on the billboard.

- [LOD0](model/LOD0/Exterior.glb), [LOD1](model/LOD1/Exterior.glb), [LOD2](model/LOD2/Exterior.glb), [editable Blender LOD0](editable/LOD0/Exterior-Blender-Privacy-SDNA.blend), [collision](collision/Collision.glb)
- [Orbit GIF](media/Sonali-Repaired-Exterior-360-Orbit.gif) · [Zoom out and back GIF](media/Sonali-Repaired-Exterior-Near-Far-Near.gif)
- Reference/render pairs: [front ref](references/reference-front.png) / [render](renders/render-front.png), [right ref](references/reference-right.png) / [render](renders/render-right.png), [top ref](references/reference-top.png) / [render](renders/render-top.png). Retained in their original mismatched formats to preserve the review evidence.
- Optional, separate [classroom](optional/classroom/interior/Interior.glb) and [collision](optional/classroom/interior/InteriorCollision.glb); [site apron](optional/apron/apron/SiteApron.glb) and [collision](optional/apron/apron/SiteApronCollision.glb). These are design drafts, not required exterior files.
- [Independent verdicts](review-verdicts.md) · [exact public file hashes](manifest.json)

Historical Mesa llvmpipe after-load measurements covered 1,024 visible buildings in a 32 × 32 grid at 1920 × 1080. Automatic detail: 403.709 ms first readback, 516.225 ms maximum. Forced LOD0: 530.279 ms first and maximum. Cold automatic measured 1,519.523 ms; cold forced measured 993.719 ms. This is an archived receipt, not a fresh test, and the sealed packet cannot replay the historical benchmark on its own. Round 1's wording is corrected here: 15 samples per mode, 30 total.
