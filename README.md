# 3D Workshop

The sections marked **Active** are the asset briefs. An hourly runner reads the current `main` README to decide what to build; the schedule contains no asset-specific brief. Each run pins the starting commit, texture files, and UTC hour. Adding or changing an active brief changes future runs only.

## Building — Active

Build one distinct, plausible Bangladeshi building per run using the three committed Imphenzia PixPal texture maps. Vary the building type, locality, structure, and silhouette rather than recoloring the last result. Use credible local architecture references where possible and link them in the run notes. Label invented buildings as studies, not exact reconstructions of real addresses.

1. Generate **three transparent PNG references** for the same building: front, right side, and top, all orthographic. Make them agree on roof shape, footprint, openings, floors, and proportions. Use shared alignment, scale, and framing. Fix contradictions in the reference set before modeling; don't hide them or pass off model renders as the generated references.
2. Hand the reference set and exact texture inputs to a builder. Deliver an editable source model and a portable, textured GLB with meters-scale dimensions, a level origin, clean geometry, UVs, and materials that use the provided palette. Model the structure in 3D rather than using flat image planes. The roof, walls, balconies, stairs, doors, and other openings must agree across views and make physical sense.
3. Render front, right side, and top at the corresponding orthographic positions, scale, framing, and canvas size. Keep both the reference PNG and transparent model render for every view. Save camera parameters and use a side-by-side table in the run README. Also save a small looping **360° orbit GIF** rendered from the same model.

## Review and release

- In every round, **three independent critics, none of them the builder**, review the same immutable candidate. Use Astra 6.3 Ultra when available, otherwise the strongest available model at its highest reasoning setting. Each critic runs the **entire checklist**, works independently, and records the verdict and specific evidence before seeing the other two. The builder receives the feedback and corrects it before the next round.
- **Reference and brief fidelity:** Check all three matched camera pairs for footprint, scale, silhouette, floor heights, roofs, façade alignment, window and door placement, palette, and visual identity. Check whether the building is a convincing example of the stated Bangladeshi setting, not a generic building with a new paint color.
- **Could someone actually use the building?** Inspect the approach, entrance, thresholds, stairs and landings, routes between spaces, headroom, clearances, daylight and ventilation, weather protection and roof drainage wherever visible or modeled. Flag inaccessible doors, stairs to nowhere, impossible slabs, unsupported-looking elements, unusable interiors, or critical layout details the package doesn't let you verify. This is a design plausibility check, not a building-code certification.
- **Craft and delivery:** Inspect all sides of the real model, not only the hero GIF. Reject gaps, floating parts, unwanted intersections, flipped normals, UV or material faults, and discrepancies with the orthographics. Open the textured GLB independently, check the transparent PNGs and corresponding cameras, and watch the actual orbit through its loop. Check whether the composition and modeling hold up under close inspection and flag any concrete improvement that remains.
- **Early pass:** The candidate can pass in round one or any later round if all three critics independently approve the exact same revision, all required evidence exists, and none identifies a defect or actionable improvement. That is the only early stop. A changed artifact needs a new round on the new revision; prior votes do not carry forward. Split verdicts, skipped checks, unavailable reviewers, and missing evidence are not passes.
- **No early pass:** Complete all five review rounds, revising where needed. If there is still no unanimous pass after round five, the artifacts may be pushed to the dated branch as **Needs work**, with the remaining findings and the five recorded rounds. Do not merge that branch or list it as approved. A run that lacks five completed rounds and has not unanimously passed stays private and unfinished.

## Run branches and index

Use one Git-safe UTC branch per scheduled hour, such as `runs/2026-12-16T22-00Z`. Retries resume that hour's branch rather than making a new branch for the same hour. Keep the model and source, six PNGs, orbit GIF, sources, camera settings, and dated review results together. Do not overwrite unrelated paths or force-push. Update the index on `main` only after artifacts and links are verified, and merge only after the review gate passes.

| UTC hour | Asset | Branch | Status |
| --- | --- | --- | --- |
| — | No runs recorded yet | — | — |

## Texture pack

Use the three supplied PixPal PNGs on `main`: [BaseColor](ImphenziaPixPal_BaseColor.png), [Emission](ImphenziaPixPal_Emission.png), and [Attributes](ImphenziaPixPal_Attributes.png). Keep the files as supplied, without replacing the maps or re-uploading a ZIP. [Imphenzia PixPal](https://imphenzia.com/imphenzia-pixpal) documents the palette and its CC0 release.
