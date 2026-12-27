# Buriganga west vent static collision proof

Draft-only, scoped Godot 4.8 verification. Published geometry unchanged from 1fe9eb540e2be5b91926915809a9d1482ff128e3. Exterior SHA-256 94483fee4b2ad25d0b0aa3c9ca1862970375a956b2d0845563b9a5acea808945; optional interior kit SHA-256 2ac96d6be46e65a429aa94ad39d73081d6350e927b99d7c19921b8b6fa0cb36c. Exact 524 exterior and 10 optional-kit mesh instances imported. All visible triangle meshes receive parented static colliders; the diagnostic control omits only the five named west grille colliders. No geometry changes.

Run with Godot 4.8 in a project importing the exact published GLBs as exterior.glb and kit.glb. Use `godot --headless --path . --script res://vent-native-check.gd -- full core`, repeating for full kit, omit core, omit kit. Script SHA-256 347631725658f36e2684bba24c162e919849dca305169765afe4db49374c4b04. Each configuration tests 37 fixed segments in both directions (74), from X +/-0.6m, three heights, five grille bars and six gaps plus four shell controls. Hit positions must match within 1mm and named owner must match. Actual Godot results:

- full/core: 524 meshes, 30 bar hits, 8 wall hits, 36 clear.
- full/kit: 534 meshes, 30 bar hits, 8 wall hits, 36 clear.
- omit/core: 524 meshes, exactly five colliders omitted, 0 bar hits, 8 wall hits, 66 clear.
- omit/kit: 534 meshes, exactly five colliders omitted, 0 bar hits, 8 wall hits, 66 clear.

Total 296 fixed rays (60 grille hits, 32 wall hits, 204 clear); all 60 deliberately removed bar hits become clear, with wall/gap outcomes unchanged. All four Godot runs returned PASS. The headless executor printed fontconfig/user-log directory warnings before the actual PASS lines.

Three independent scoped reviewers verified exact published-file identity, source and all four receipts; they passed this local static collision evidence. Separate CPU reconstruction produced the same expected cases. This does not validate continuous movement, grille safety or airflow, whole-building quality, reference alignment, LOD integration, or the 1,024-instance hardware timing gate. Draft remains not approved.
