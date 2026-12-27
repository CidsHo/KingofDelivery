#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
python3 Source/layers.py
python3 Source/proof.py
blender -b ../../../../Park_05/Scenes/P05_Kit.blend --python-exit-code 1 -P Source/build.py
for step in pack check export corridor; do
 blender -b A_OF011_v01.blend --python-exit-code 1 -P "Source/$step.py"
done
python3 Source/plan.py
if [ "${1:-}" = render ]; then
 export OUT="$(mktemp -d)"
 SIZE=90 SAMPLES=5 blender -b A_OF011_v01.blend --python-exit-code 1 -P Source/render.py --
 python3 Source/finish.py "$OUT" 26
fi
