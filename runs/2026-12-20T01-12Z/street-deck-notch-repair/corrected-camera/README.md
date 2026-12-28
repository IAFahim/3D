# Mirpur street-deck notch — corrected diagnostic camera

**Draft, not approved.** This is a corrected view of the already reviewed localized street-deck notch, not a new geometry repair. The prior model, editable source and native proof remain unchanged in [the exact draft](https://github.com/IAFahim/3D/tree/b42a58cef5ee863eef6e0e14350d1060069e3341/runs/2026-12-20T01-12Z/street-deck-notch-repair).

[Original model, corrected camera](original-corrected.png) · [Notch-repaired model, corrected camera](candidate-corrected.png)

The previously excluded right-hand black patch was caused by the original diagnostic near plane starting inside the unchanged garden-deck solid (GLB node 46, guide part 131). All 6,209 near-black pixels in the scoped right ROI were inside that box. Moving the orthographic camera backward 1.6 m along the same view direction puts all 172,800 corrected near-plane points outside it; the right ROI has zero near-black pixels in both actual corrected renders.

The corrected pair uses identical 480 × 360 Cycles CPU rendering settings (16 samples, seed 73, two threads, orthographic scale 2.10, clip start 0.01). Camera position is approximately (8.909935, −9.556952, 2.456621) in Blender coordinates. The old comparison used 32 samples and four threads, so no full old/new pixel identity is claimed. The actual corrected pair retains 3,479 previously targeted black seam pixels in the original, all of which reach minimum RGB 137 in the repaired model. Alpha is exact. The diagonal foreground now contains the visible physical garden-deck surface; it occludes some of the old seam. A separate dark top-left crop remains outside the scoped ROI.

[Near-plane diagnostic](near-plane.log) · [Pixel comparison](visual-check.log). Three independent reviewers passed this scoped camera diagnosis and comparison only.

The four model SHA-256 hashes remained unchanged before/after rendering:

- Original editable source: 4365ea4a164d36e09f57067557a8e36d859e0f65568f518da321b6727be474f8
- Original GLB: 83ed86d2875591e95f2e333fd595ba049726b9e81bbbee3f3903d9a33206d9b7
- Notch candidate editable source: 94af5e5f58c985001ecafac23a3b22832aaa969242af2368693d68e2669ae7dd
- Notch candidate GLB: 370e566458bde39474d7698cf5d21f27fa8ab92a50c2f4b78d77afcb7447a3fa

No model edits, new route tests, structural claims, whole-image cleanliness or whole-building approval are implied. The original checkpoint is retained.
