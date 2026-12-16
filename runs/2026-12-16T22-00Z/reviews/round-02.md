# Round 2 — changes required

All three independent critics reviewed the same sealed candidate. No approval. Asset and evidence remain on this dated branch; no merge.

`SHA256SUMS` digest: `941527aa01a47d04893f72ea2c74f0b30e35a97f21baaf315243dc77b21a0e91` (72 candidate files verified). LOD0 model: `2980b582d0cc154867b06c0d6ee1b30f39e5e2e718fe088f7a8360b367be99dd`.

## A
- Change: the front main roof rafter intersects the veranda roof zinc by 37.77 mm at x=.020 m, z=2.910 m, and the purlin intersects by 13.24 mm at z=2.722 m. Notch or shorten the rafter and trim or lift the purlin.
- Change: the door hinges stop at |x|=.699 m, 6 mm short of the jamb. Add fixed hinge mates and recheck swing.
- Change: the front stair appears 188–194 px wide in the reference, about 180 px in the render and 182 px overhead. Front timber and brick are underlit and flat. Reconcile the stair honestly and improve bounce and contrast.
- Verified: roof and veranda scale, 77 passage rays per measured mesh, gable and beam closure, continuous door clearance, 48-frame orbit, three projection pairs, mesh and textures, LOD/impostors and benchmark evidence.

## B
- Change: the inward-swinging leaves have exterior pulls only. The interior faces are flat except at the hinge edge and the central slit is only 9 mm. Give both leaves usable interior grips and prove clearance with the actual swept geometry. Independently confirmed the fixed hinge mate and stair concerns.
- Change: document the ImageMagick 7 dependency for registration.
- Verified: no duplicate or degenerate triangles, centered UVs, texture correspondence, 53,700 gable ray tests across visual and collision meshes, 405 clear open passage rays per mesh, orbit, LOD transitions, 33 impostor views and the complete benchmark evidence.

## C
- Change: improve front lighting and relief. Door crop mean RGB 140/85/51 reference versus 95/57/37 render. Left masonry 182/115/82 versus 133/84/63. Left shutter red-channel contrast fell from σ39.3 to σ12.6. Improve fill and local tint contrast using the supplied atlas, not a new reference. Keep the raw targets fixed.
- Change: document ImageMagick 7. The generated views were conditioned on the earlier model guides as disclosed; close silhouette agreement is not independent reconstruction evidence.
- Verified: supplied atlas, editable model, actual GLB topology, physical colliders and passage, GIF seam and alpha, LOD transitions and overhead impostor, raw timed readbacks and full cell coverage.

## Cross-check
All 42 measured 1920×1080 renders and full readbacks passed the 1.000 s limit for 1,024 visible buildings in a 32×32 overhead grid. Worst forced LOD0 581.432 ms, worst automatic 91.425 ms. Critics independently audited recorded timings; they did not rerun the benchmark. Silhouette overlap with uniform registration: front 97.88%, right 98.84%, top 99.52%.
