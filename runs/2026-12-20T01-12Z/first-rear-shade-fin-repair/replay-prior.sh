#!/bin/bash
set -euo pipefail
v=$1; d=$(cd "$(dirname "$0")" && pwd)/prior-$v
export GODOT_SILENCE_ROOT_WARNING=1
Godot(){ timeout 180 godot --headless --path "$d" "$@"; }
Godot --editor --import --quit > "$d/import.log" 2>&1
run(){ local name=$1; shift; Godot --script "$@" > "$d/$name.log" 2>&1; echo "$v $name exit=0"; }
for pos in front rear; do for kind in core kit missing; do run roof-$pos-$kind roof_route.gd -- "$pos" "$kind" candidate; done; done
for kind in full flat missing; do run return-$kind return-flight.gd -- "$kind" candidate; done
for kind in core kit; do run deck-route-$kind deck-crossing-direct.gd -- candidate "$kind"; run recess-route-$kind recess-route.gd -- candidate "$kind"; done
run recess recess.gd -- candidate
run notch deck-notch-direct.gd -- candidate
run fin-lower-latest fin-contact-latest.gd -- candidate
run fin-upper-prior upper-fin-contact.gd -- candidate require-contact
