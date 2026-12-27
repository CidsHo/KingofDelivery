set -e
blender -b ../../B_SH003/B_SH003_v03/B_SH003_v03.blend --python-exit-code 1 -P Source/shop.py
blender -b CDL_S03_v03.blend --python-exit-code 1 -P Source/shopcheck.py
