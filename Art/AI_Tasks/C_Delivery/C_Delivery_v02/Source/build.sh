#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
export OUT="$(mktemp -d)"
echo "Raw Cycles files: $OUT"
python3 Source/print.py
python3 Source/derive.py
blender -b --python-exit-code 1 -P Source/assets.py
for lod in Near Lite; do
 blender -b ../../B_SH003/B_SH003_v02/B_SH003_v02.blend --python-exit-code 1 -P Source/shop.py -- "$lod"
 blender -b "CDL_S03_${lod}_v02.blend" --python-exit-code 1 -P Source/shopcheck.py
 blender -b ../../B_SH003/B_SH003_v03/B_SH003_v03.blend --python-exit-code 1 -P Source/test_b03.py -- "$lod"
done
blender -b CDL_Assets_v02.blend --python-exit-code 1 -P Source/stage.py -- Hero Near1m Lite1m Near3m Lite3m Near6m Lite6m 1206Bag 1206Tray 1207Bag 1207Tray LiteHero Blank
blender -b CDL_Fit_v02.blend --python-exit-code 1 -P Source/check.py
SAMPLES=5 SIZE=88 blender -b CDL_S03_Near_v02.blend --python-exit-code 1 -P Source/shots.py -- 36Shop 37Shop 36Day 36Night 37Day 37Night 36Floor09 37Floor09 36Eye 37Eye
python3 Source/finish.py "$OUT" 0
python3 Source/proof.py

bash Source/p15.sh
blender -b ../../A_OF012/A_OF011_v01/A11_P1/A_OF011_v01.blend --python-exit-code 1 -P Source/sweep.py
