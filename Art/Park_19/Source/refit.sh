#!/bin/sh
# Execute from Park_19. Reads historical project files, writes fitted copies here.
set -eu
for src in ../Park_15/Blocks/Rail ../Park_16/Scenes/B1 ../Park_15/Blocks/Mall ../Park_17/Scenes/Street ../Park_17/Scenes/A; do
  test -f "$src.blend" || { echo "Missing $src.blend" >&2; exit 1; }
done
for src in ../Park_15/Blocks/Rail ../Park_16/Scenes/B1 ../Park_15/Blocks/Mall ../Park_17/Scenes/Street ../Park_17/Scenes/A; do
  blender -b "$src.blend" -t 3 --disable-autoexec --python-exit-code 1 -P Source/refit.py
done
