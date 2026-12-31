# Ullahpara courtyard: walking up and back down

**Draft · not approved.** This is a scripted Godot 4.8 centerline test, not a shipped movement controller. Neither building model changed. Three independent reviews checked the scoped evidence; these are not whole-building review rounds.

A single long downward sweep used to stop the character at the brick lip during descent. In this fixture the same 145 mm maximum downward search now advances in steps of at most 10 mm, stopping on the first collision. The same 0.5 mm contact tolerance applies. The lip is admitted only by the local geometry test in [reach.gd](reach.gd), not by treating the whole wall as a floor.

## Results

A 1.79 m capsule with a 0.23 m radius walked up the four steps to the courtyard and back. Each positive run made 62 ascent and 138 descent checks. The original surfaces were visited in order: 1, 2, 3, 4, courtyard, 4, 3, 2, 1. The end was about 0.0073 mm from the starting supported position.

| Scene | Normal | Omit only tread 2 collision | Restore |
|---|---|---|---|
| Exterior | [200 checks](core.present.log), 252 colliders | [Blocked on tread 3](core.missing.log), 251 colliders | Same log as normal |
| With interiors | [200 checks](kit.present.log), 277 colliders | [Blocked on tread 3](kit.missing.log), 276 colliders | Same log as normal |

Both omission controls began on tread 1. On the first 10 mm approach, the normal run contacted tread 2 after about 3.44 mm. Without that collider it did not. At tick 20 the attempted 120 mm forward sweep met tread 3 after only 20.16 mm or 20.86 mm. The process reported `ERROR forward sweep Native_Arrival stair · tread 3` and exited **5** in both cases. This is an observed obstruction on ascent, not a separate negative test of descent. [Exit records](result) preserve these failures. Within each configuration, restored output matched the normal log byte for byte; identical duplicates are omitted.

## Reproduce in a fresh temporary project

Use [the exterior](../model/Ullahpara-Courtyard-Exterior.glb) and [optional interiors](../model/Ullahpara-Courtyard-Interiors.glb) from this run. From this directory, with Godot 4.8 stable on PATH:

```sh
sha256sum -c SHA256SUMS
d=$(mktemp -d)
cp project.godot reach.gd "$d/"
cp ../model/Ullahpara-Courtyard-Exterior.glb "$d/candidate.glb"
cp ../model/Ullahpara-Courtyard-Interiors.glb "$d/kit.glb"
godot --headless --path "$d" --import
for scene in core kit; do
  for mode in present missing restored; do
    rc=0
    godot --headless --path "$d" --script res://reach.gd -- candidate "$scene" "$mode" > "$d/$scene.$mode.log" 2>&1 || rc=$?
    echo "$scene $mode $rc"
  done
done
```

Recorded runs used the already imported GLBs, Godot 4.8 stable 6b1d9928d, 120 physics ticks per second. Exterior SHA-256: `a1eb1725065434df19f45537c939d36060d8b9f21c22e5163cf9bf4754014438`. Interiors: `05c17a86e3ba78eae2c04df3a91a93b829ee54bc803e4e532338bcdf622c9cb9`.

Traces cover initial, horizontal and forward contacts, with separate settlement counts. They do not record every vertical substep. Collision recovery can move the capsule farther than the requested increment. The maximum center-ray gap was about 228 mm at an edge; this is not full-foot support. These results do not establish other paths, fresh-import equivalence, general locomotion, visual quality or performance.
