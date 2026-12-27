#!/usr/bin/env bash
# Run in a working copy of Art. All v03 outputs are regenerated in place.
set -eu
cd "$(dirname "$0")/.."
export OUT="$PWD/Preview"
python3 Source/maps.py
blender -b --python-exit-code 1 -P Source/build.py
blender -b CDL_Assets_v03.blend --python-exit-code 1 -P Source/studio.py
blender -b CDL_Assets_v03.blend --python-exit-code 1 -P Source/handle_check.py
blender -b CDL_Assets_v03.blend --python-exit-code 1 -P Source/topology.py
bash Source/shop.sh
blender -b --python-exit-code 1 -P Source/check.py
blender -b CDL_Studio_v03.blend --python-exit-code 1 -P Source/render.py -- Hero,100,13 OldHero,100,13 Drinks,85,11 Beads,78,10 Crown,78,9 Paper,75,9 Grip,62,7 Rest,62,7
bash Source/details.sh
bash Source/p15.sh
inkscape Source/Compare.svg -o "$OUT/CDL_v03_Compare.png"
bash Source/distance.sh
