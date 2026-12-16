#!/bin/sh
# Run from this dated run, pointing to the unaltered generated triptych.
set -eu
src="$1"
echo "001a0d1b81199bb9e8fb81a81e47b715a40d8facbd046460e0d7059d3486b8c9  $src" | sha256sum -c -
align() {
  magick -size 810x810 xc:none \( "$src" -crop "$2" +repage -resize "$3!" \) -geometry "$4" -composite -strip -depth 8 "PNG32:reference/$1.png"
}
align front 787x724+0+0 752x680 +34+35
align right 729x724+787+0 778x698 +13+45
align top 656x724+1516+0 760x1054 +26-158
