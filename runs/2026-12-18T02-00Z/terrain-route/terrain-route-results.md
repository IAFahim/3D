# Haor — native external-ground stair and entry route

**Scoped native test passes; draft, not approved.** No model bytes changed.

- Model: original dated draft 327ab9ab14132ae5552e2dfb9be7616c04a87115; Exterior.glb, 297,356 bytes, SHA-256 d1df14e7be8a098e44d4a9608ad0b3e26f7bbc4385d7f2f8eaa0eb6b5191b894, 32 actual imported mesh owners.
- Godot 4.8 stable 6b1d9928d. Test capsule radius 0.23 m, height 1.79 m; external temporary ground box only (2.4 × 0.10 × 1.64 m, center 0, −0.05, 5.2), not part of the asset.
- Static configured entrance leaf opened to its declared −95° Y pose. The centerline path starts at z=4.95 m on external ground, reaches the seven 180 mm tread-contact levels, crosses the landing and deck to z=1 m, and returns to the original ground stance. One body throughout; no position resets after spawn.
- 1,204 native move_and_collide calls (horizontal, lift and settle), 407 supported observations, seven deliberate step lifts, verified ascending support heights 0.18 through 1.26 m and descending 1.08 through 0 m; endpoint (0, 0.895054, 4.95). Lift/traverse stages deliberately do not claim continuous grounded contact. Flat checks use down collision owner and height; stair stances also use ray support.
- Controls: closed original leaf blocks after 445 movement calls and 123 supported observations; external ground omitted fails actual spawn support. These controls are unchanged by the static-open-only angle correction.
- An exploratory +90° open test also passed but is outside the configured angle; it is not the published acceptance evidence.
- Three independent scoped reviewers verified exact identity, one-line corrected pose and logs. All passed the declared static-pose route. No scripted door animation, full sweep/normal game controller, packaged ground, optional-interior run, whole-building approval or timed device benchmark is claimed.

Reproduce: put the unchanged model/Exterior.glb (with the hash above) beside project.godot and haor_route_authored.gd; import with Godot 4.8, then run `godot --headless --path . --script haor_route_authored.gd -- open`. Repeat with `closed` and `noground`. The original controls used the same code except the rotation line, which has no effect on their outcomes.

Hashes of the proof files are in SHA256SUMS.
