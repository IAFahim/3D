# 3D Workshop

The sections marked **Active** are the asset briefs. An hourly runner reads the current `main` README to decide what to build; the schedule contains no asset-specific brief. Each run pins the starting commit, texture files, and UTC hour. Adding or changing an active brief changes future runs only.

## Building — Active

Build one distinct, plausible Bangladeshi building per run using the three committed Imphenzia PixPal texture maps. Vary the building type, locality, structure, and silhouette rather than recoloring the last result. Use credible local architecture references where possible and link them in the run notes. Label invented buildings as studies, not exact reconstructions of real addresses.

1. Generate **three transparent PNG references** for the same building: front, right side, and top, all orthographic. Make them agree on roof shape, footprint, openings, floors, and proportions. Use shared alignment, scale, and framing. Fix contradictions in the reference set before modeling; don't hide them or pass off model renders as the generated references.
2. Hand the reference set and exact texture inputs to a builder. Deliver an editable source model and a portable, textured GLB with meters-scale dimensions, a level origin, clean geometry, UVs, and materials that use the provided palette. Model the structure in 3D rather than using flat image planes. The roof, walls, balconies, stairs, doors, and other openings must agree across views and make physical sense.
3. Render front, right side, and top at the corresponding orthographic positions, scale, framing, and canvas size. Keep both the reference PNG and transparent model render for every view. Save camera parameters and use a side-by-side table in the run README. Also save a small looping **360° orbit GIF** rendered from the same model.

## Review and release

- Run **five review rounds**, allowing the builder to fix issues between rounds. In each round, **three independent reviewers other than the builder** inspect the same sealed revision. Use the strongest available model and highest available reasoning for the build and reviews (Astra 6.3 Ultra when available). Reviewers inspect before seeing one another's verdicts and give concrete, actionable feedback with view, location, and severity.
- Compare the real renders and model against the three references: silhouette, proportions, opening placement, roof and floor alignment, textures, camera match, and visible detail. Rotate the actual model and inspect for gaps, holes, floating or intersecting parts, missing faces, inverted normals, detached geometry, impossible transitions, material errors, and GIF jumps. Validate that the GLB opens independently and the PNGs have real alpha.
- **Unanimity is required.** One unresolved defect, missed view, or unavailable reviewer is not a pass. Three reviewers may agree early that no more revisions are needed, but a run is not eligible to merge until all five rounds are recorded and all three approve the exact final revision, with no structural or visual defects or actionable improvements identified. Any subsequent artifact change invalidates earlier approvals for that revision.
- After five rounds, a candidate that still has flaws may be pushed to its dated branch as **Needs work**, with reviewer findings. It must not merge or be listed as approved. Never call a verdict unanimous or complete if a check was skipped.

## Run branches and index

Use one Git-safe UTC branch per scheduled hour, such as `runs/2026-12-16T22-00Z`. Retries resume that hour's branch rather than making a new branch for the same hour. Keep the model and source, six PNGs, orbit GIF, sources, camera settings, and dated review results together. Do not overwrite unrelated paths or force-push. Update the index on `main` only after artifacts and links are verified, and merge only after the review gate passes.

| UTC hour | Asset | Branch | Status |
| --- | --- | --- | --- |
| — | No runs recorded yet | — | — |

## Texture pack

Use the three supplied PixPal PNGs on `main`: [BaseColor](ImphenziaPixPal_BaseColor.png), [Emission](ImphenziaPixPal_Emission.png), and [Attributes](ImphenziaPixPal_Attributes.png). Keep the files as supplied, without replacing the maps or re-uploading a ZIP. [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) documents the palette and its CC0 release.
