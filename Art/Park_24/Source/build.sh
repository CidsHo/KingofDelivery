#!/usr/bin/env bash
# Start from the full checkout or the complete distribution. Rebuild writes P24 only.
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
mkdir -p Checks Graphics Parts Scenes Views
: "${KOD_CACHE:=$(mktemp -d)}"
export KOD_CACHE
build_block () {
 local src k="$1"
 case "$k" in
  Belt|Ground|Edge|Row) src=../Park_23/Scenes;;
  Details) src=../Park_20/Scenes;;
  Street) src=../Park_21/Scenes;;
  Old|Gardens|B|C) src=../Park_15/Blocks;;
  *) echo "Unknown block $k" >&2; return 2;;
 esac
 blender -b "$src/$k.blend" -t 4 --disable-autoexec --python-exit-code 1 -P Source/block.py
}
check_master () {
 blender -b Parts/Exchange.blend -t 2 --disable-autoexec --python-exit-code 1 -P Source/check_kit.py
 g++ -O3 -std=c++17 Source/sweep.cpp -o "$KOD_CACHE/sweep"
 blender -b Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/test.py -P Source/verify.py -P Source/readback.py
 python Source/sweep.py "$KOD_CACHE/sweep"
}
case "${1:-check}" in
 all|hours)
 python Source/signs.py
 python Source/events.py
 if [ "$1" = all ]; then
  for src in atlas glass grove; do blender -b -t 4 --disable-autoexec --python-exit-code 1 -P "Source/$src.py";done
  blender -b -t 4 --disable-autoexec --python-exit-code 1 -P Source/grove.py -- --mid
  for k in Gardens Edge Details Ground B C;do build_block "$k";done
 fi
 for k in Old Row Street Belt;do build_block "$k";done
 blender -b -t 4 --disable-autoexec --python-exit-code 1 -P Source/components.py
 blender -b ../Park_23/Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/master.py
 check_master;;
 check) python Source/events.py;check_master;;
 views)
 export SCALE=${SCALE:-75} SPP=${SPP:-3}
 test -x "${OIDN_DENOISE:-$(command -v oidnDenoise || true)}" || { echo 'Set OIDN_DENOISE to the oidnDenoise executable';exit 1; }
 mapfile -t shots < <(python -c 'import json;print("\n".join(dict.fromkeys(n for g in json.load(open("Data/Plates.json")) for n,c in g["shots"] if not n.startswith("old/") and n!="West_1290")))')
 blender -b Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/render.py -- "${shots[@]}"
 KOD_WEST=1 SPP=4 blender -b Scenes/Park.blend -t 4 --disable-autoexec --python-exit-code 1 -P Source/render.py -- West_1290;;
 review)
 python Source/review.py
 python Source/check_review.py
 python Source/board.py;;
 *) echo 'bash Source/build.sh [all|hours|check|views|review]';exit 2;;
esac
