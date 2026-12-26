#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
python3 Source/CDL_v01_print.py && blender -b Source/CDL_v01_Reference.blend --python-exit-code 1 -P Source/CDL_v01_build.py -- Pickup Side Parts Bounds BagOnly TrayOnly
blender -b C_Delivery_v01.blend --python-exit-code 1 -P Source/CDL_v01_library.py
blender -b C_Delivery_v01.blend --python-exit-code 1 -P Source/CDL_v01_check.py
