set -e
export OUT="$PWD/Preview"
blender -b ../../../Park_15/Blocks/Market.blend --python-exit-code 1 -P Source/p15.py -- B1
blender -b ../../A_OF012/A_OF011_v01/A11_P1/A_OF011_v01.blend --python-exit-code 1 -P Source/p15.py -- TurnLook
blender -b ../C_Delivery_v02/CDL_Fit_v02.blend --python-exit-code 1 -P Source/p15.py -- Handoff
