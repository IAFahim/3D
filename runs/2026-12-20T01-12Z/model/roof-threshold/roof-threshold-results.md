# Mirpur — native level roof threshold access

**Scoped native proof; draft, not approved.** Exact original editable source and GLB are unchanged.

- Public draft: 35260258c63d9ad5fc896c2280da4b0c5717d4bf. GLB blob 77e02655dc05ce4e2b9d7f2e707b9870e079241a, 1,018,616 bytes, SHA-256 d62aa056f3fefded7b13253b33c3fc69ee938da0992aee3eb584bd4119d72a1f. 609 actual imported mesh owners.
- Original 31 optional-interior owner mapping from bedroom-candidate-optional.json, byte-identical to the public file. Core uses collision-layer exclusion of these 31 colliders; visual meshes remain instantiated. Kit includes all colliders.
- Godot 4.8, a 0.46 m diameter / 1.79 m capsule. Front landing 553 and roof deck 125 meet at x=11.52 m, y=15.48 m, path z=6.635 m; rear landing 557 and deck 256 meet at the same x, y=17.01 m, path z=10.40 m.
- Each of the four actual centerline round trips moves x=12.8→9.8→12.8 m in native ≤10 mm horizontal sweeps (no reposition after initial spawn) and settles against the actual floor after every successful horizontal movement, with center-ray and bounded body-height/lateral checks. Each completes 600 moves and 601 supported samples (257 landing + 344 deck). Total: 2,400 movements, 2,404 support samples, 24 m across four separate routes. Maximum observed vertical deviation 0.263 mm; lateral below 0.001 mm.
- Two negative controls exclude the appropriate deck collider from the active mask, while the remaining model including optional colliders is unchanged. After 128 moves on each lane, the center floor ray is absent at x≈11.519975, precisely beyond the seam. This is center-support rejection, not proof of an immediate capsule fall.
- Three independent scoped reviews passed exact source identity, owner mapping, movement and control results. No full stair ascent to the roofs, continuous volume sweep, edge protection, real game controller, optional standalone rendering, Unity, timed benchmark or whole-building approval is claimed.

Reproduce with unchanged model/Mirpur-Rail-Side-Split-Deck.glb copied as mirpur.glb, this project.godot, roof_route.gd, optional.json. Godot 4.8 headless import, then `godot --headless --path . --script roof_route.gd -- front core`. Repeat front/rear with core/kit/missing. See exact six log files and SHA256SUMS.
