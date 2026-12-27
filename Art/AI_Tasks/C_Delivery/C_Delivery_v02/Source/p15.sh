set -e
blender -b ../../../Park_15/Blocks/Market.blend --python-exit-code 1 -P Source/p15.py -- B1
blender -b ../../A_OF012/A_OF011_v01/A11_P1/A_OF011_v01.blend --python-exit-code 1 -P Source/p15.py -- Turn
blender -b ../../A_OF012/A_OF011_v01/A11_P1/A_OF011_v01.blend --python-exit-code 1 -P Source/p15.py -- TurnLook
blender -b CDL_Fit_v02.blend --python-exit-code 1 -P Source/p15.py -- Handoff
python3 Source/finish.py "$OUT" 0
